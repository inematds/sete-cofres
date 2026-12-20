"""As listas públicas de programa espião que o MVT usa: baixar, contar e conferir uma lista sua.

`baixar` lê o índice oficial (indicators.yaml do repositório mvt-project/mvt-indicators) e baixa cada
arquivo STIX2. `contar` soma os indicadores por campanha e por tipo (domínio, arquivo, app, IP...).
`conferir` procura, num arquivo de texto seu (ex.: lista de domínios ou de apps instalados exportada
do celular), qualquer domínio, app ou arquivo que esteja nas listas.

Isto NÃO substitui o MVT: o MVT lê o backup do celular inteiro (bancos, logs, processos). O kit
mostra o que está nas listas e faz a conferência simples de texto.
"""
import json
import re
import urllib.request
from collections import Counter
from pathlib import Path

INDICE = "https://raw.githubusercontent.com/mvt-project/mvt-indicators/main/indicators.yaml"
TIPOS = {"domain-name": "domínio", "file": "arquivo", "ipv4-addr": "endereço IP", "app": "app",
         "email-addr": "e-mail", "process": "processo", "configuration-profile": "perfil de configuração",
         "url": "endereço web"}


def ler_indice(yaml_texto):
    """Lê o indicators.yaml sem precisar de biblioteca YAML. Devolve [(nome, url)]."""
    itens = []
    for bloco in yaml_texto.split("\n  -\n"):
        bloco = "\n" + bloco

        def campo(k):
            m = re.search(r"\n\s+" + k + r":\s*(.+)", bloco)
            return m.group(1).strip() if m else None
        nome, tipo = campo("name"), campo("type")
        if not nome:
            continue
        if tipo == "github":
            url = f"https://raw.githubusercontent.com/{campo('owner')}/{campo('repo')}/{campo('branch')}/{campo('path')}"
        else:
            url = campo("download_url")
        if url:
            itens.append((nome, url))
    return itens


def baixar(pasta):
    pasta = Path(pasta)
    pasta.mkdir(parents=True, exist_ok=True)
    with urllib.request.urlopen(INDICE, timeout=60) as r:
        itens = ler_indice(r.read().decode())
    feitos = []
    for nome, url in itens:
        destino = pasta / (re.sub(r"\W+", "_", nome)[:60] + ".stix2")
        urllib.request.urlretrieve(url, destino)
        feitos.append(destino)
    return feitos


def _valor(padrao):
    # [domain-name:value = 'x.com'] → ('domain-name', 'x.com')
    m = re.match(r"\[\s*([\w-]+):[\w.\-\[\]' ]*?=\s*'(.*)'\s*\]", padrao)
    return (m.group(1), m.group(2)) if m else (padrao.split(":")[0].strip("[ "), "")


def carregar(pasta):
    """{campanha: [(tipo, valor), ...]} a partir dos .stix2 da pasta."""
    campanhas = {}
    for f in sorted(Path(pasta).glob("*.stix2")):
        objs = json.loads(f.read_text()).get("objects", [])
        chave = f.stem.replace("_", " ").strip()  # nome do índice do MVT (o `baixar` grava assim)
        ind = [_valor(o.get("pattern", "")) for o in objs if o.get("type") == "indicator"]
        campanhas.setdefault(chave, []).extend(ind)
    return campanhas


def contar(campanhas):
    por_tipo = Counter(t for ind in campanhas.values() for t, _ in ind)
    por_campanha = sorted(((k, len(v)) for k, v in campanhas.items()), key=lambda x: -x[1])
    return {"listas": len(campanhas), "total": sum(n for _, n in por_campanha),
            "por_campanha": por_campanha, "por_tipo": por_tipo.most_common()}


def conferir(campanhas, texto_usuario):
    """Procura cada indicador de domínio/app/arquivo/e-mail no texto do usuário (palavra inteira)."""
    alvo = texto_usuario.lower()
    achados = []
    for camp, ind in campanhas.items():
        for tipo, valor in ind:
            if tipo in ("domain-name", "app", "file", "email-addr", "process") and len(valor) >= 4:
                if re.search(r"(?<![\w.-])" + re.escape(valor.lower()) + r"(?![\w-])", alvo):
                    achados.append((camp, TIPOS.get(tipo, tipo), valor))
    return achados


def texto_contagem(c, maximo=10):
    linhas = [f"{c['listas']} listas, {c['total']:,} indicadores".replace(",", "."), "", "Por campanha:"]
    linhas += [f"  {n:>6}  {k}" for k, n in c["por_campanha"][:maximo]]
    linhas += ["", "Por tipo:"] + [f"  {n:>6}  {TIPOS.get(t, t)}" for t, n in c["por_tipo"]]
    return "\n".join(linhas)
