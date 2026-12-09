# Cenário FTP com Medusa

## Objetivo

Avaliar, em ambiente isolado, como um serviço FTP com credenciais fracas pode ser comprometido por tentativas automatizadas de autenticação.

## Pré-requisitos

- FTP identificado no reconhecimento;
- listas pequenas de usuários e senhas criadas para o laboratório;
- confirmação de que o alvo é o Metasploitable 2 da rede isolada.

## Arquivos utilizados

- `wordlists/usuarios-lab.txt`
- `wordlists/senhas-lab.txt`

Substitua os exemplos por contas e senhas criadas apenas para o exercício.

## Execução assistida

Use o script do projeto, que valida se o endereço pertence a uma rede privada e pede confirmação antes de chamar o Medusa:

```bash
./scripts/executar_medusa_lab.sh ftp <IP_DO_ALVO> wordlists/usuarios-lab.txt wordlists/senhas-lab.txt
```

## Execução direta equivalente

```bash
medusa -h <IP_DO_ALVO> -U wordlists/usuarios-lab.txt -P wordlists/senhas-lab.txt -M ftp -t 2
```

## Registro do cenário

Preencha após executar:

- Data e horário:
- IP do alvo:
- Quantidade de usuários testados:
- Quantidade de senhas testadas:
- Resultado:
- Arquivo de evidência:
- Dificuldades encontradas:
- Medidas defensivas relacionadas:
