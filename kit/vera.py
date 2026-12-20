"""Abre o CABEÇALHO de um volume VeraCrypt seguindo a especificação pública (só leitura, nada é montado).

Como o VeraCrypt guarda um volume comum (não de sistema), PRF SHA-512 e cifra AES:
  bytes 0–63    sal (aleatório, à vista)
  bytes 64–511  cabeçalho cifrado com AES-256 em modo XTS
  chave = PBKDF2-HMAC-SHA512(senha, sal, 500 000 rodadas, 64 bytes)
Senha certa: os 4 primeiros bytes decifrados viram "VERA". Senha errada: mais ruído.
As 500 mil rodadas existem para cada tentativa custar caro. O kit mede quanto custa no SEU computador.

Precisa do pacote `cryptography` (pip install cryptography). Só cobre SHA-512 + AES; volumes com
outro algoritmo dizem "não abriu" mesmo com a senha certa.
"""
import hashlib
import time

RODADAS = 500_000


def tentar(cabecalho, senha, rodadas=RODADAS):
    """cabecalho = os primeiros 512 bytes do volume. Devolve (abriu, segundos, 4 primeiros bytes)."""
    from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    if len(cabecalho) < 512:
        raise ValueError("preciso dos primeiros 512 bytes do volume")
    sal = cabecalho[:64]
    t = time.perf_counter()
    chave = hashlib.pbkdf2_hmac("sha512", senha.encode("utf-8"), sal, rodadas, 64)
    dec = Cipher(algorithms.AES(chave), modes.XTS(bytes(16))).decryptor().update(cabecalho[64:512])
    seg = time.perf_counter() - t
    return dec[:4] == b"VERA", seg, dec[:4]


def ler_cabecalho(caminho):
    with open(caminho, "rb") as f:
        return f.read(512)


def estimar(segundos_por_tentativa, alfabeto, tamanho):
    """Pior caso para testar TODAS as senhas de `tamanho` símbolos, num núcleo deste computador."""
    total = alfabeto ** tamanho
    return total, total * segundos_por_tentativa


def humano(seg):
    for nome, s in (("anos", 31_557_600), ("dias", 86_400), ("horas", 3600), ("minutos", 60)):
        if seg >= s:
            return f"{seg / s:,.1f} {nome}".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"{seg:.1f} segundos".replace(".", ",")


def texto(resultados, seg_medio):
    linhas = []
    for senha, (abriu, seg, inicio) in resultados:
        linhas.append(f"  senha {senha!r:22} → {'ABRIU (VERA)' if abriu else 'ruído ' + inicio.hex()}  " + f"{seg:.2f} s".replace(".", ","))
    linhas.append("")
    linhas.append(f"Cada tentativa custou {seg_medio:.2f}".replace(".", ",") + f" s num núcleo deste computador (500 mil rodadas).")
    linhas.append("Quanto levaria para testar TODAS as senhas, neste ritmo (uma placa de vídeo é bem mais rápida):")
    for nome, alf, tam in (("6 dígitos", 10, 6), ("8 letras minúsculas", 26, 8), ("frase de 5 palavras (lista de 7.776)", 7776, 5)):
        _, s = estimar(seg_medio, alf, tam)
        linhas.append(f"  {nome:38} {humano(s)}")
    linhas.append("Senha curta ou repetida cai. O cofre é tão forte quanto a senha.")
    return "\n".join(linhas)
