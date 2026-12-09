# Onde executar o laboratório

## Opção recomendada: notebook ou desktop

Execute o projeto em um notebook ou computador desktop com VirtualBox ou VMware. Serão usadas duas máquinas virtuais:

1. **Kali Linux**, para executar as ferramentas de teste.
2. **Metasploitable 2**, como alvo vulnerável.

O GitHub apenas armazena os arquivos do projeto. Ele não roda o Kali, o Metasploitable 2 nem os testes de rede.

## Requisitos sugeridos

| Recurso | Mínimo prático | Recomendado |
| --- | --- | --- |
| Memória RAM do computador | 8 GB | 16 GB |
| Espaço livre em disco | 40 GB | 60 GB ou mais |
| Processador | 4 núcleos | 6 núcleos ou mais |
| Virtualização | VT-x ou AMD-V ativado | VT-x ou AMD-V ativado |

Distribuição sugerida:

- Kali Linux: 2 a 4 GB de RAM;
- Metasploitable 2: 1 a 2 GB de RAM;
- sistema principal: manter memória livre para não travar.

## Rede

Configure as duas máquinas na mesma rede **Host-Only** ou **Internal Network**.

Não use modo **Bridge** para a máquina vulnerável. O objetivo é impedir que ela fique exposta à rede doméstica, à rede da faculdade ou à rede do trabalho.

## Alternativas

### Computador da faculdade

Só use se houver autorização do professor ou do laboratório e se for permitido instalar máquinas virtuais.

### Plataformas online de laboratório

Plataformas de prática em navegador podem ajudar a estudar os conceitos, mas não substituem automaticamente este ambiente específico com Kali e Metasploitable 2. Para este repositório, a evidência deve vir da execução real do ambiente descrito.

### Nuvem

É possível montar máquinas virtuais próprias em nuvem, mas isso exige cuidado redobrado com isolamento, firewall, custos e desligamento das máquinas. Para começar, o ambiente local é mais simples e seguro.

### Celular

O celular não é adequado para executar este laboratório completo, porque ele depende de duas máquinas virtuais e de uma rede virtual isolada.
