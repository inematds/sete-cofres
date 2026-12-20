"""Raio-x de conferência: dá para CONFERIR este projeto de privacidade antes de confiar nele?

Lê a pasta do repositório (já baixada, clone raso serve) sem rodar nada e soma 10 pontos:
  2  código de verdade (50+ arquivos de programa)
  1  licença aberta reconhecida
  1  testes (10+ arquivos)
  1  testes automáticos a cada mudança (GitHub Actions ou GitLab CI)
  1  canal para relatar falha de segurança (SECURITY.md ou página de segurança)
  1  auditoria externa citada no repositório
  1  versão assinada (assinatura GPG, minisign, sigstore ou chave publicada)
  1  build reproduzível citado (qualquer um pode recompilar e comparar)
  1  sem SDK de telemetria no código
A nota NÃO diz que o programa é seguro: diz quanto dá para conferir. O instalador baixado pode ser
diferente do código; por isso os pontos de assinatura e build reproduzível pesam.
"""
import os
import re
from pathlib import Path

FONTE = {".py", ".rs", ".c", ".cc", ".cpp", ".h", ".hpp", ".kt", ".java", ".swift", ".m", ".ts", ".tsx",
         ".js", ".go", ".cs", ".sh"}
PULAR = {".git", "node_modules", "vendor", "dist", "build", "target", ".venv", "venv", "__pycache__", "Pods"}
LICENCAS = [("MVT License", "MVT License"), ("TrueCrypt License", "Apache-2.0 + TrueCrypt"),
            ("GNU AFFERO", "AGPL"), ("GNU LESSER", "LGPL"), ("GNU GENERAL PUBLIC LICENSE", "GPL"),
            ("Apache License", "Apache-2.0"), ("Mozilla Public License", "MPL-2.0"), ("MIT License", "MIT"),
            ("Permission is hereby granted", "MIT"), ("Redistribution and use in source and binary forms", "BSD")]
TELEMETRIA = re.compile(r"(sentry_sdk|@sentry/|io\.sentry|posthog|mixpanel|api\.segment\.io|amplitude\.com|"
                        r"firebase[-/.]analytics|FirebaseAnalytics|google-analytics\.com|googletagmanager|"
                        r"app-measurement\.com|appcenter\.ms|bugsnag|crashlytics)", re.I)
AUDITORIA = re.compile(r"(security audit|audited by|independent audit|auditoria|pentest report|audit report|"
                       r"cure53|quarkslab|radically open security|include security|x41 d-sec|assured ab|"
                       r"trail of bits|ncc group)", re.I)
ASSINADA = re.compile(r"(gpg --verify|\.asc\b|signing key|pgp key|minisign|sigstore|cosign|signature verification|"
                      r"verify the signature|release signing|signed releases?)", re.I)
REPRODUZIVEL = re.compile(r"reproducible[- ]build|reproducibl[ey]|builds? reproduc", re.I)


def _arquivos(raiz):
    for pasta, dirs, nomes in os.walk(raiz):
        dirs[:] = [d for d in dirs if d not in PULAR]
        for n in nomes:
            yield Path(pasta) / n


def _ler(p, limite=400_000):
    try:
        if p.stat().st_size > limite:
            return ""
        return p.read_text(errors="ignore")
    except OSError:
        return ""


def analisar(pasta):
    raiz = Path(pasta)
    fonte = testes = 0
    licenca = None
    candidatas = []
    tem_security = tem_auditoria = tem_assinada = tem_reproduzivel = False
    telemetria = set()
    ci = 0
    for p in _arquivos(raiz):
        rel = p.relative_to(raiz).as_posix()
        baixo = rel.lower()
        if p.suffix in FONTE:
            fonte += 1
            if re.search(r"(^|/)(tests?|androidTest|unittest|spec)(/|$)|(_test|Test|\.test|_spec)\.\w+$|(^|/)test_", rel):
                testes += 1
            if not baixo.startswith(("test", "tests/")):
                achou = TELEMETRIA.search(_ler(p))
                if achou:
                    telemetria.add(achou.group(1).lower())
        if baixo.startswith(".github/workflows/") and baixo.endswith((".yml", ".yaml")):
            ci += 1
        if baixo in (".gitlab-ci.yml",) or baixo.startswith(".gitlab-ci"):
            ci += 1
        nome = p.name.lower()
        if nome.startswith(("license", "copying", "licence")) and rel.count("/") <= 1:
            candidatas.append((rel.count("/"), rel, p))
        if nome.startswith("security") and nome.endswith((".md", ".txt", ".rst", "")):
            tem_security = True
        if p.suffix.lower() in (".md", ".txt", ".rst", ".html") or nome in ("readme", "install"):
            txt = _ler(p, 200_000)
            tem_auditoria = tem_auditoria or bool(AUDITORIA.search(txt))
            tem_assinada = tem_assinada or bool(ASSINADA.search(txt))
            tem_reproduzivel = tem_reproduzivel or bool(REPRODUZIVEL.search(txt))
            if "security" in nome and ("report" in txt.lower() or "vulnerab" in txt.lower()):
                tem_security = True
    for _, _, p in sorted(candidatas):  # a da raiz manda; depois a de uma pasta abaixo (ex.: src/License.txt)
        txt = _ler(p).lower()
        # vale a marca que aparece PRIMEIRO (o título); a GPLv3 cita a AGPL no meio do texto
        achadas = sorted((txt.find(m.lower()), i, r) for i, (m, r) in enumerate(LICENCAS) if m.lower() in txt)
        licenca = achadas[0][2] if achadas else None
        if licenca:
            break
    pontos = [
        (2 if fonte >= 50 else (1 if fonte >= 5 else 0), f"código de verdade: {fonte} arquivos de programa"),
        (1 if licenca else 0, f"licença aberta: {licenca or 'não achei'}"),
        (1 if testes >= 10 else 0, f"testes: {testes} arquivos"),
        (1 if ci else 0, f"testes automáticos a cada mudança (CI): {ci} fluxos"),
        (1 if tem_security else 0, f"canal para relatar falha de segurança: {'sim' if tem_security else 'não achei no repositório'}"),
        (1 if tem_auditoria else 0, f"auditoria externa citada: {'sim' if tem_auditoria else 'não achei no repositório'}"),
        (1 if tem_assinada else 0, f"versão assinada citada: {'sim' if tem_assinada else 'não achei no repositório'}"),
        (1 if tem_reproduzivel else 0, f"build reproduzível citado: {'sim' if tem_reproduzivel else 'não achei no repositório'}"),
        (0 if telemetria else 1, "sem SDK de telemetria" if not telemetria else f"telemetria no código: {', '.join(sorted(telemetria))}"),
    ]
    nota = sum(v for v, _ in pontos)
    return {"pasta": str(raiz), "nota": nota, "pontos": pontos}


def texto(r, nome=None):
    linhas = [f"{nome or r['pasta']}: {r['nota']} de 10 (mede se dá para conferir, não se é seguro)"]
    linhas += [f"  [{'+' if v else ' '}{v}] {t}" for v, t in r["pontos"]]
    return "\n".join(linhas)
