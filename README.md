# Laboratório de Segurança de Autenticação

Projeto educacional de testes de invasão em ambiente controlado, criado para estudar como serviços mal configurados e credenciais fracas podem comprometer a autenticação.

> **Status:** projeto pronto para execução. Os resultados e as evidências devem ser preenchidos somente depois que o laboratório for executado.

## Objetivo

Montar uma rede virtual isolada com Kali Linux e Metasploitable 2 para praticar, de forma autorizada e documentada:

- reconhecimento de serviços;
- teste controlado de autenticação FTP com Medusa;
- teste controlado de login web no DVWA;
- enumeração SMB e password spraying limitado;
- análise defensiva e recomendações de mitigação.

## Ambiente previsto

| Componente | Função |
| --- | --- |
| Kali Linux | Máquina de testes |
| Metasploitable 2 | Máquina-alvo intencionalmente vulnerável |
| DVWA | Aplicação web vulnerável do laboratório |
| VirtualBox ou VMware | Virtualização das máquinas |
| Rede Host-Only ou Internal Network | Isolamento do laboratório |

## Cenários

| Cenário | Serviço | Ferramentas | Status |
| --- | --- | --- | --- |
| Reconhecimento | Portas e serviços | Nmap | A executar |
| Autenticação FTP | FTP | Medusa | A executar |
| Autenticação web | DVWA | Python | A executar |
| Autenticação SMB | SMB | enum4linux, smbclient e Medusa | A executar |
| Análise defensiva | Controles e mitigação | Documentação | A preencher após os testes |

## Onde executar

O laboratório deve ser executado em um notebook ou computador desktop, usando máquinas virtuais. O GitHub serve para guardar e publicar o projeto, mas não executa as máquinas do laboratório.

Veja o guia completo em [`docs/01-onde-executar.md`](docs/01-onde-executar.md).

## Estrutura do repositório

```text
.
├── docs/
│   ├── 01-onde-executar.md
│   ├── 02-preparacao-ambiente.md
│   ├── 03-reconhecimento.md
│   ├── 04-ftp-medusa.md
│   ├── 05-dvwa-autenticacao-web.md
│   ├── 06-smb-password-spraying.md
│   └── 07-analise-defensiva.md
├── evidencias/
│   ├── README.md
│   └── modelo-registro.md
├── scripts/
│   ├── dvwa_login_lab.py
│   ├── executar_medusa_lab.sh
│   └── validar_alvo_lab.py
├── wordlists/
│   ├── senhas-lab.txt
│   └── usuarios-lab.txt
├── SECURITY.md
└── README.md
```

## Regras do laboratório

1. Executar somente nas máquinas virtuais do próprio laboratório.
2. Manter a rede virtual isolada, sem modo Bridge.
3. Usar listas pequenas e próprias para o exercício.
4. Registrar data, comandos, resultados e dificuldades.
5. Não publicar senhas reais, dados pessoais ou evidências de sistemas de terceiros.
6. Fazer snapshot das máquinas antes dos testes.

## Autor

Vitor Emanuel de Souza

## Licença

Este projeto está sob a licença MIT. Veja [`LICENSE`](LICENSE).
