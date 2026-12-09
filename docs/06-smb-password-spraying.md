# Cenário SMB e password spraying

## Objetivo

Enumerar informações expostas pelo serviço SMB e avaliar o risco de reutilização de uma senha fraca em contas do laboratório.

## Enumeração inicial

No Kali Linux:

```bash
enum4linux -a <IP_DO_ALVO>
```

Para guardar a saída:

```bash
enum4linux -a <IP_DO_ALVO> | tee evidencias/enumeracao-smb.txt
```

Também é possível listar compartilhamentos de forma anônima, quando o laboratório permitir:

```bash
smbclient -L //<IP_DO_ALVO> -N
```

## Password spraying controlado

Neste cenário, a ideia é testar **uma única senha fraca do laboratório** contra poucas contas criadas ou identificadas no ambiente de estudo, reduzindo o risco de bloqueio e facilitando a análise.

Use o script assistido:

```bash
./scripts/executar_medusa_lab.sh smbnt <IP_DO_ALVO> wordlists/usuarios-lab.txt wordlists/senha-unica-lab.txt
```

Crie `wordlists/senha-unica-lab.txt` localmente com apenas a senha fraca definida para o exercício. Esse arquivo está no `.gitignore`.

## Registro do cenário

Preencha após executar:

- Data e horário:
- IP do alvo:
- Informações enumeradas:
- Compartilhamentos encontrados:
- Contas testadas:
- Resultado:
- Arquivo de evidência:
- Dificuldades encontradas:
- Medidas defensivas relacionadas:
