# Reconhecimento de serviços

## Objetivo

Identificar quais serviços estão acessíveis na máquina-alvo antes de iniciar os cenários de autenticação.

## Comando principal

No Kali Linux, substitua `<IP_DO_ALVO>` pelo endereço do Metasploitable 2 na rede isolada:

```bash
nmap -sV -Pn <IP_DO_ALVO>
```

Para guardar a saída em arquivo:

```bash
mkdir -p evidencias
nmap -sV -Pn <IP_DO_ALVO> -oN evidencias/reconhecimento-nmap.txt
```

## O que observar

- portas abertas;
- nome e versão dos serviços;
- presença de FTP, HTTP e SMB;
- serviços antigos ou sem necessidade;
- diferenças entre o esperado e o encontrado.

## Registro do cenário

Preencha após executar:

- Data e horário:
- IP do alvo:
- Comando executado:
- Portas encontradas:
- Serviços identificados:
- Arquivo de evidência:
- Observações:
