# Cenário de autenticação web no DVWA

## Objetivo

Testar, de forma limitada e controlada, o comportamento do formulário de login do DVWA diante de combinações de credenciais do laboratório.

## Pré-requisitos

- DVWA acessível a partir do Kali;
- arquivo CSV com combinações criadas para o exercício;
- confirmação de que o endereço pertence à rede isolada.

## Formato do arquivo de credenciais

Crie um arquivo local, por exemplo `credenciais-lab.csv`, sem publicar senhas reais:

```csv
usuario,senha
usuario_exemplo,senha_exemplo
```

O `.gitignore` do projeto ignora arquivos chamados `credenciais-lab.csv`.

## Execução

```bash
python3 scripts/dvwa_login_lab.py   --url http://<IP_DO_ALVO>/dvwa/login.php   --credenciais credenciais-lab.csv   --confirmar-lab
```

O script:

- aceita apenas localhost ou endereços privados;
- limita a quantidade de combinações;
- faz pausa entre as tentativas;
- não grava as senhas no relatório exibido.

## Registro do cenário

Preencha após executar:

- Data e horário:
- URL do DVWA no laboratório:
- Quantidade de combinações testadas:
- Resultado:
- Arquivo de evidência:
- Comportamento observado no formulário:
- Medidas defensivas relacionadas:
