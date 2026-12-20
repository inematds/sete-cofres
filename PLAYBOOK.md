# PLAYBOOK — da pasta vazia ao kit sete-cofres

Manual para montar o seu kit de conferência de ferramentas de privacidade. Só Python 3.10+ e o
pacote `cryptography`. Tempo: cerca de 1 hora com a sua IA (Claude Code ou Codex).

## Árvore final

```
sete-cofres/
├── kit/
│   ├── __main__.py     linha de comando (lista, escolher, ruido, vera, espiao, conferivel)
│   ├── dados.py        os 7: protege, limite, o que entregam, o que o kit rodou
│   ├── escolher.py     situação → projetos + primeiro passo
│   ├── ruido.py        assinatura dos primeiros bytes + entropia
│   ├── vera.py         cabeçalho VeraCrypt pela especificação (PBKDF2-SHA512 + AES-XTS)
│   ├── espiao.py       listas STIX2 que o MVT usa: baixar, contar, conferir
│   └── conferivel.py   raio-x 0–10 de conferência de um repositório
├── exemplos/           volume de teste do hashcat, ZIP e TXT fictícios, saídas reais
├── tests/test_kit.py   30 testes
└── README.md, ANALISE.md, FONTES.md
```

## Passo a passo

```mermaid
flowchart LR
  A[dados.py: os 7 com limite] --> B[escolher.py]
  A --> C[lista]
  D[ruido.py] --> E[vera.py]
  F[espiao.py: índice do MVT] --> G[contar / conferir]
  H[conferivel.py] --> I[raio-x dos clones]
```

1. **Os fatos primeiro.** Para cada projeto: o que protege, o limite e o que entregou quando a polícia
   pediu, cada um com fonte primária. Peça à IA: *"Para cada um destes 7 projetos, me dê o fato, a data
   e o link da fonte primária. Marque o que não conseguir confirmar."* Fato sem fonte não entra.
2. **`dados.py` + `escolher.py`.** Uma lista de dicionários e um mapa situação → ids. Teste: toda
   situação devolve pelo menos um projeto, e nenhum texto promete "seguro".
3. **`ruido.py`.** Tabela de assinaturas (ZIP `PK\x03\x04`, PDF `%PDF`, BitLocker `-FVE-FS-` no byte 3…)
   e entropia de Shannon. Atenção: 512 bytes aleatórios dão só ~7,55 de entropia, então o limite muda
   com o tamanho da amostra.
4. **`vera.py`.** Baixe o volume de teste `hashcat_sha512_aes_13721.vc` (senha `hashcat`). Chave =
   `hashlib.pbkdf2_hmac("sha512", senha, cab[:64], 500000, 64)`. Decifre `cab[64:512]` com AES-XTS de
   tweak zero. Senha certa: começa com `VERA`. Teste também a senha errada e um número de rodadas errado.
5. **`espiao.py`.** Leia `indicators.yaml` do `mvt-project/mvt-indicators` (blocos `-` com `type: github`
   ou `download_url`), baixe os `.stix2` e conte `objects` com `type == "indicator"`. A conferência
   procura a palavra inteira, para `urlpush.net` não casar com `naourlpush.network`.
6. **`conferivel.py`.** Percorra a pasta sem rodar nada e some 10 pontos (código, licença, testes, CI,
   SECURITY, auditoria, versão assinada, build reproduzível, telemetria). Licença: vale a marca que
   aparece **primeiro**, porque o texto da GPLv3 cita a AGPL no meio.
7. **Testes e rodada real.** `python3 -m unittest`; depois clone raso dos 7 e rode `conferivel` em cada
   um. Grave as saídas em `exemplos/` com a data.

## Pedido para a sua IA (copie)

> Monte em Python (só biblioteca padrão + cryptography) um kit de linha de comando com 6 comandos:
> lista, escolher, ruido, vera, espiao e conferivel, seguindo este PLAYBOOK. Escreva os testes antes de
> cada módulo e rode-os. Não instale nem execute nenhum dos 7 projetos. Nunca escreva que algo é
> "seguro" ou "anônimo"; todo projeto leva o limite dele.

## Agendamento

Nada roda sozinho. Para manter a contagem do MVT atual, rode `espiao baixar` e `espiao contar` uma vez
por mês (cron: `0 9 1 * * cd ~/sete-cofres && python3 -m kit espiao baixar listas`).
