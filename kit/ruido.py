"""Parece ruído? Olha os primeiros bytes de um arquivo e diz se ele se denuncia.

Todo formato comum começa com uma assinatura (ZIP = "PK", PDF = "%PDF", PNG = "\\x89PNG"...): qualquer
programa sabe o que é. Um volume VeraCrypt não tem assinatura nenhuma e parece dado aleatório
(especificação do VeraCrypt). O kit mede a entropia (0 a 8 bits por byte): perto de 8 = ruído.
Entropia alta sozinha não prova cofre: arquivo comprimido também é quase aleatório, mas tem assinatura.
"""
import math
from collections import Counter

ASSINATURAS = [
    (b"PK\x03\x04", "ZIP (também DOCX, XLSX, APK)"),
    (b"%PDF", "PDF"),
    (b"\x89PNG", "PNG"),
    (b"\xff\xd8\xff", "JPEG"),
    (b"GIF8", "GIF"),
    (b"\x1f\x8b", "GZIP"),
    (b"7z\xbc\xaf", "7-Zip"),
    (b"Rar!", "RAR"),
    (b"\x7fELF", "programa Linux (ELF)"),
    (b"MZ", "programa Windows (EXE)"),
    (b"SQLite format 3", "banco SQLite"),
    (b"-FVE-FS-", "BitLocker"),
    (b"LUKS\xba\xbe", "LUKS (cofre do Linux, com cabeçalho visível)"),
    (b"ftyp", "vídeo MP4/MOV"),
]


def entropia(dados):
    if not dados:
        return 0.0
    n = len(dados)
    return -sum(c / n * math.log2(c / n) for c in Counter(dados).values())


def olhar(dados):
    """dados = bytes do começo do arquivo (64 KB bastam)."""
    tipo = None
    for assin, nome in ASSINATURAS:
        if dados.startswith(assin) or (assin == b"ftyp" and dados[4:8] == b"ftyp") or \
                (assin == b"-FVE-FS-" and dados[3:11] == b"-FVE-FS-"):
            tipo = nome
            break
    e = round(entropia(dados), 3)
    # amostra pequena nunca chega a 8 (512 bytes aleatórios dão ~7,55); o limite acompanha o tamanho
    limite = 7.9 if len(dados) >= 16384 else (7.4 if len(dados) >= 512 else 6.5)
    if tipo:
        veredito = f"se denuncia: começa com a assinatura de {tipo}"
    elif e >= limite:
        veredito = "parece ruído: sem assinatura e quase aleatório (é assim que um volume VeraCrypt aparece)"
    else:
        veredito = "sem assinatura conhecida, mas não é aleatório (texto ou formato próprio)"
    return {"assinatura": tipo, "entropia": e, "veredito": veredito}


def olhar_arquivo(caminho, tamanho=65536):
    with open(caminho, "rb") as f:
        return olhar(f.read(tamanho))


def texto(r, caminho=""):
    return (f"{caminho}\n  assinatura: {r['assinatura'] or 'nenhuma'}\n"
            f"  entropia:   {str(r['entropia']).replace('.', ',')} de 8 bits por byte\n  veredito:   {r['veredito']}")
