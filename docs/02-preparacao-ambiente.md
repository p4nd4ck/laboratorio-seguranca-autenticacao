# Preparação do ambiente

## 1. Instalar o virtualizador

Instale o VirtualBox ou o VMware no notebook/desktop e confirme que a virtualização está ativada na BIOS/UEFI.

## 2. Criar as máquinas virtuais

Crie uma máquina para o Kali Linux e outra para o Metasploitable 2.

Sugestões iniciais:

| Máquina | RAM | Disco |
| --- | --- | --- |
| Kali Linux | 4 GB | 40 GB |
| Metasploitable 2 | 1 a 2 GB | Conforme a imagem utilizada |

## 3. Configurar a rede isolada

Nas duas máquinas, selecione a mesma rede Host-Only ou Internal Network.

Exemplo de endereçamento apenas para organização do laboratório:

| Máquina | Endereço de exemplo |
| --- | --- |
| Kali Linux | 192.168.56.10 |
| Metasploitable 2 | 192.168.56.20 |

Os endereços reais podem ser diferentes. Anote os IPs obtidos durante a execução.

## 4. Fazer snapshots

Antes dos testes, crie um snapshot de cada máquina virtual. Isso permite restaurar o ambiente se alguma configuração for alterada.

## 5. Confirmar a comunicação

No Kali, teste a comunicação com o alvo usando o IP real do Metasploitable 2:

```bash
ping -c 4 <IP_DO_ALVO>
```

Depois, valide as portas principais:

```bash
python3 scripts/validar_alvo_lab.py <IP_DO_ALVO>
```

## Registro da preparação

Preencha após executar:

- Data:
- Computador utilizado:
- Virtualizador:
- Versão do Kali:
- IP do Kali:
- IP do Metasploitable 2:
- Tipo de rede virtual:
- Snapshots criados: sim/não
- Dificuldades encontradas:
