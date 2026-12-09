#!/usr/bin/env python3
"""Valida se um alvo pertence ao laboratório e verifica portas comuns."""

import argparse
import ipaddress
import socket
import sys

PORTAS = {
    21: "FTP",
    80: "HTTP/DVWA",
    139: "SMB/NetBIOS",
    445: "SMB",
}


def endereco_permitido(valor: str) -> bool:
    if valor in {"localhost", "127.0.0.1", "::1"}:
        return True
    try:
        ip = ipaddress.ip_address(valor)
    except ValueError:
        return False
    return ip.is_private or ip.is_loopback


def porta_aberta(host: str, porta: int, timeout: float = 2.0) -> bool:
    try:
        with socket.create_connection((host, porta), timeout=timeout):
            return True
    except OSError:
        return False


def main() -> int:
    parser = argparse.ArgumentParser(description="Valida um alvo de laboratório isolado.")
    parser.add_argument("alvo", help="IP privado do Metasploitable 2")
    args = parser.parse_args()

    if not endereco_permitido(args.alvo):
        print("Erro: informe localhost ou um IP privado da rede isolada do laboratório.")
        return 2

    print(f"Alvo de laboratório: {args.alvo}")
    for porta, servico in PORTAS.items():
        estado = "aberta" if porta_aberta(args.alvo, porta) else "fechada ou filtrada"
        print(f"- {porta}/tcp ({servico}): {estado}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
