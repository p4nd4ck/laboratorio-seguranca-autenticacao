#!/usr/bin/env python3
"""Testa poucas credenciais no DVWA de um laboratório isolado.

O script aceita somente localhost ou IPs privados, exige confirmação explícita
e limita o número de combinações para manter o exercício controlado.
"""

import argparse
import csv
import http.cookiejar
import ipaddress
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

LIMITE_COMBINACOES = 10


def host_permitido(host: str) -> bool:
    if host in {"localhost", "127.0.0.1", "::1"}:
        return True
    try:
        ip = ipaddress.ip_address(host)
    except ValueError:
        return False
    return ip.is_private or ip.is_loopback


def extrair_token(html: str) -> str:
    padrao = r"name=['\"]user_token['\"][^>]*value=['\"]([^'\"]+)['\"]"
    encontrado = re.search(padrao, html, flags=re.IGNORECASE)
    if encontrado:
        return encontrado.group(1)
    padrao_invertido = r"value=['\"]([^'\"]+)['\"][^>]*name=['\"]user_token['\"]"
    encontrado = re.search(padrao_invertido, html, flags=re.IGNORECASE)
    return encontrado.group(1) if encontrado else ""


def ler_credenciais(caminho: Path) -> list[tuple[str, str]]:
    with caminho.open(newline="", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)
        if leitor.fieldnames is None or not {"usuario", "senha"}.issubset(leitor.fieldnames):
            raise ValueError("O CSV precisa ter as colunas usuario,senha.")
        credenciais = [
            (linha["usuario"].strip(), linha["senha"])
            for linha in leitor
            if linha.get("usuario") and linha.get("senha") is not None
        ]
    if not credenciais:
        raise ValueError("Nenhuma credencial foi encontrada no CSV.")
    if len(credenciais) > LIMITE_COMBINACOES:
        raise ValueError(f"Use no máximo {LIMITE_COMBINACOES} combinações neste laboratório.")
    return credenciais


def testar_login(url: str, usuario: str, senha: str) -> bool:
    cookies = http.cookiejar.CookieJar()
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cookies))

    with opener.open(url, timeout=5) as resposta:
        html_inicial = resposta.read().decode("utf-8", errors="ignore")

    dados = {
        "username": usuario,
        "password": senha,
        "Login": "Login",
    }
    token = extrair_token(html_inicial)
    if token:
        dados["user_token"] = token

    requisicao = urllib.request.Request(
        url,
        data=urllib.parse.urlencode(dados).encode("utf-8"),
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        method="POST",
    )
    with opener.open(requisicao, timeout=5) as resposta:
        html_final = resposta.read().decode("utf-8", errors="ignore")
        url_final = resposta.geturl().lower()

    texto = html_final.lower()
    return "logout.php" in texto or "logout" in url_final or "welcome to damn vulnerable web application" in texto


def main() -> int:
    parser = argparse.ArgumentParser(description="Teste controlado de login no DVWA do laboratório.")
    parser.add_argument("--url", required=True, help="URL do login.php no laboratório")
    parser.add_argument("--credenciais", required=True, type=Path, help="CSV com usuario,senha")
    parser.add_argument("--confirmar-lab", action="store_true", help="Confirma que o alvo é o laboratório isolado")
    args = parser.parse_args()

    if not args.confirmar_lab:
        print("Erro: use --confirmar-lab somente no ambiente isolado do projeto.")
        return 2

    partes = urllib.parse.urlparse(args.url)
    if partes.scheme not in {"http", "https"} or not partes.hostname or not host_permitido(partes.hostname):
        print("Erro: a URL deve apontar para localhost ou um IP privado do laboratório.")
        return 2

    try:
        credenciais = ler_credenciais(args.credenciais)
    except (OSError, ValueError) as erro:
        print(f"Erro ao ler credenciais: {erro}")
        return 2

    for indice, (usuario, senha) in enumerate(credenciais, start=1):
        try:
            sucesso = testar_login(args.url, usuario, senha)
        except OSError as erro:
            print(f"Tentativa {indice}: erro de conexão ({erro}).")
            return 1
        resultado = "autenticação aceita" if sucesso else "autenticação recusada"
        print(f"Tentativa {indice}: usuário '{usuario}' -> {resultado}.")
        if sucesso:
            break
        time.sleep(1)

    return 0


if __name__ == "__main__":
    sys.exit(main())
