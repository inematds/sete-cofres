"""Kit sete-cofres (INEMA) — os 7 projetos abertos de privacidade, conferidos no seu computador.

  python3 -m kit lista                               os 7: o que protege, o limite, o que entregam à polícia
  python3 -m kit escolher <situacao>                 qual usar no seu caso (notebook, espiao, conversa, arquivo, wifi, celular, fonte)
  python3 -m kit ruido <arquivo> [...]               o arquivo se denuncia ou parece ruído?
  python3 -m kit vera <volume> --senha S [--senha S2 ...]   abre o cabeçalho de um volume VeraCrypt (só leitura)
  python3 -m kit espiao baixar <pasta>               baixa as listas públicas que o MVT usa
  python3 -m kit espiao contar <pasta>               quantos indicadores, por campanha e por tipo
  python3 -m kit espiao conferir <pasta> <arquivo.txt>   procura domínios/apps das listas no seu arquivo
  python3 -m kit conferivel <pasta-do-repositorio>   nota de 0 a 10: dá para conferir o código?
O kit não instala, não monta e não manda nada para lugar nenhum (só `espiao baixar` usa a internet).
"""
import argparse
import sys

from . import conferivel, escolher, espiao, ruido, vera
from .dados import ANOM, SETE


def _lista(_a):
    for n, p in enumerate(SETE, 1):
        print(f"{n}. {p['nome']} — {p['repo']} ({p['licenca']})")
        print(f"   protege:  {p['protege']}")
        print(f"   limite:   {p['limite']}")
        print(f"   à polícia: {p['entrega']}")
        print(f"   no kit:   {p['rodamos']}")
    print(f"\nE o contrário: {ANOM}")
    return 0


def _escolher(a):
    try:
        print(escolher.texto(escolher.escolher(a.situacao)))
    except ValueError as err:
        print(err, file=sys.stderr)
        return 2
    return 0


def _ruido(a):
    for c in a.arquivos:
        print(ruido.texto(ruido.olhar_arquivo(c), c))
    return 0


def _vera(a):
    try:
        cab = vera.ler_cabecalho(a.volume)
        res = [(s, vera.tentar(cab, s, a.rodadas)) for s in a.senha]
    except ImportError:
        print("falta o pacote cryptography: pip install cryptography", file=sys.stderr)
        return 2
    except ValueError as err:
        print(err, file=sys.stderr)
        return 2
    print(vera.texto(res, sum(r[1] for _, r in res) / len(res)))
    return 0 if any(r[0] for _, r in res) else 1


def _espiao(a):
    if a.op == "baixar":
        feitos = espiao.baixar(a.pasta)
        print(f"{len(feitos)} listas baixadas em {a.pasta}")
        return 0
    camp = espiao.carregar(a.pasta)
    if not camp:
        print(f"nenhum .stix2 em {a.pasta} (rode antes: python3 -m kit espiao baixar {a.pasta})", file=sys.stderr)
        return 2
    if a.op == "contar":
        print(espiao.texto_contagem(espiao.contar(camp)))
        return 0
    if not a.arquivo:
        print("conferir precisa do arquivo de texto", file=sys.stderr)
        return 2
    with open(a.arquivo, errors="ignore") as f:
        achados = espiao.conferir(camp, f.read())
    if not achados:
        print("nada das listas apareceu no arquivo. Isso NÃO prova que o celular está limpo: espião novo não está em lista.")
        return 0
    for camp_nome, tipo, valor in achados:
        print(f"ACHEI {tipo} {valor!r} — lista: {camp_nome}")
    print("Achado aqui = motivo para passar o MVT no backup completo e procurar ajuda especializada.")
    return 3


def _conferivel(a):
    print(conferivel.texto(conferivel.analisar(a.pasta)))
    return 0


def main(argv=None):
    p = argparse.ArgumentParser(prog="python3 -m kit", description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("lista").set_defaults(f=_lista)
    s = sub.add_parser("escolher")
    s.add_argument("situacao")
    s.set_defaults(f=_escolher)
    s = sub.add_parser("ruido")
    s.add_argument("arquivos", nargs="+")
    s.set_defaults(f=_ruido)
    s = sub.add_parser("vera")
    s.add_argument("volume")
    s.add_argument("--senha", action="append", required=True)
    s.add_argument("--rodadas", type=int, default=vera.RODADAS, help=argparse.SUPPRESS)
    s.set_defaults(f=_vera)
    s = sub.add_parser("espiao")
    s.add_argument("op", choices=["baixar", "contar", "conferir"])
    s.add_argument("pasta")
    s.add_argument("arquivo", nargs="?")
    s.set_defaults(f=_espiao)
    s = sub.add_parser("conferivel")
    s.add_argument("pasta")
    s.set_defaults(f=_conferivel)
    a = p.parse_args(argv)
    return a.f(a)


if __name__ == "__main__":
    sys.exit(main())
