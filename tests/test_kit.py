import io
import json
import os
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from kit import conferivel, escolher, espiao, ruido, vera
from kit.__main__ import main
from kit.dados import SETE, por_id

RAIZ = Path(__file__).resolve().parent.parent
VOLUME = RAIZ / "exemplos" / "volume-teste.vc"


def rodar(*args):
    buf = io.StringIO()
    with redirect_stdout(buf):
        cod = main(list(args))
    return cod, buf.getvalue()


class TestDados(unittest.TestCase):
    def test_sete_projetos_com_limite(self):
        self.assertEqual(len(SETE), 7)
        for p in SETE:
            for k in ("nome", "repo", "protege", "limite", "entrega", "rodamos"):
                self.assertTrue(p[k], f"{p['id']} sem {k}")

    def test_nada_promete_seguro_ou_anonimo(self):
        for p in SETE:
            for k in ("protege", "entrega"):
                t = p[k].lower()
                self.assertNotIn("seguro", t)
                self.assertNotIn("anônimo", t.replace("não deixa ninguém anônimo", ""))

    def test_por_id(self):
        self.assertEqual(por_id("tor")["id"], "tor")
        with self.assertRaises(KeyError):
            por_id("whatsapp")

    def test_lista_mostra_anom(self):
        cod, out = rodar("lista")
        self.assertEqual(cod, 0)
        self.assertIn("ANOM", out)
        self.assertEqual(out.count("   limite:"), 7)


class TestEscolher(unittest.TestCase):
    def test_todas_as_situacoes(self):
        for s in escolher.SITUACOES:
            r = escolher.escolher(s)
            self.assertTrue(r["projetos"])
            self.assertIn("Primeiro passo", escolher.texto(r))

    def test_notebook_cita_bitlocker(self):
        self.assertIn("aka.ms/myrecoverykey", escolher.escolher("notebook")["passo"])

    def test_fonte_usa_cinco(self):
        self.assertEqual(len(escolher.escolher("fonte")["projetos"]), 5)

    def test_situacao_desconhecida(self):
        cod = main(["escolher", "foguete"]) if False else None
        with self.assertRaises(ValueError):
            escolher.escolher("foguete")


class TestRuido(unittest.TestCase):
    def test_zip_se_denuncia(self):
        r = ruido.olhar(b"PK\x03\x04" + os.urandom(4000))
        self.assertTrue(r["assinatura"].startswith("ZIP"))
        self.assertIn("se denuncia", r["veredito"])

    def test_pdf_png(self):
        self.assertEqual(ruido.olhar(b"%PDF-1.7 ...")["assinatura"], "PDF")
        self.assertEqual(ruido.olhar(b"\x89PNG\r\n")["assinatura"], "PNG")

    def test_aleatorio_parece_ruido(self):
        r = ruido.olhar(os.urandom(65536))
        self.assertIsNone(r["assinatura"])
        self.assertGreater(r["entropia"], 7.9)
        self.assertIn("parece ruído", r["veredito"])

    def test_texto_nao_e_ruido(self):
        r = ruido.olhar(("Notas da entrevista. " * 400).encode())
        self.assertIn("não é aleatório", r["veredito"])

    def test_volume_veracrypt_de_teste_parece_ruido(self):
        r = ruido.olhar_arquivo(VOLUME)
        self.assertIsNone(r["assinatura"])
        self.assertIn("parece ruído", r["veredito"])

    def test_amostra_pequena_aleatoria(self):
        self.assertIn("parece ruído", ruido.olhar(VOLUME.read_bytes()[:512])["veredito"])

    def test_entropia_limites(self):
        self.assertEqual(ruido.entropia(b""), 0.0)
        self.assertEqual(ruido.entropia(b"aaaa"), 0.0)
        self.assertAlmostEqual(ruido.entropia(bytes(range(256))), 8.0)


class TestVera(unittest.TestCase):
    """Volume de teste público do hashcat (SHA-512 + AES, senha 'hashcat')."""

    @classmethod
    def setUpClass(cls):
        cls.cab = vera.ler_cabecalho(VOLUME)

    def test_senha_certa_vira_VERA(self):
        abriu, seg, inicio = vera.tentar(self.cab, "hashcat")
        self.assertTrue(abriu)
        self.assertEqual(inicio, b"VERA")

    def test_senha_errada_e_ruido(self):
        abriu, _, inicio = vera.tentar(self.cab, "hashcaT")
        self.assertFalse(abriu)
        self.assertNotEqual(inicio, b"VERA")

    def test_rodadas_importam(self):
        # com outra contagem de rodadas a chave muda e nem a senha certa abre
        self.assertFalse(vera.tentar(self.cab, "hashcat", rodadas=1000)[0])

    def test_cabecalho_curto(self):
        with self.assertRaises(ValueError):
            vera.tentar(b"x" * 100, "a")

    def test_estimativa(self):
        total, seg = vera.estimar(0.2, 10, 6)
        self.assertEqual(total, 1_000_000)
        self.assertAlmostEqual(seg, 200_000)
        self.assertIn("dias", vera.humano(seg))
        self.assertEqual(vera.humano(30), "30,0 segundos")

    def test_comando(self):
        cod, out = rodar("vera", str(VOLUME), "--senha", "123456", "--senha", "hashcat")
        self.assertEqual(cod, 0)
        self.assertIn("ABRIU (VERA)", out)
        self.assertIn("6 dígitos", out)
        cod, _ = rodar("vera", str(VOLUME), "--senha", "errada")
        self.assertEqual(cod, 1)


STIX = {"type": "bundle", "objects": [
    {"type": "malware", "name": "Pegasus"},
    {"type": "indicator", "pattern": "[domain-name:value = 'free247downloads.com']"},
    {"type": "indicator", "pattern": "[domain-name:value = 'urlpush.net']"},
    {"type": "indicator", "pattern": "[app:id = 'com.espiao.teste']"},
    {"type": "indicator", "pattern": "[ipv4-addr:value = '10.0.0.1']"},
]}


class TestEspiao(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        Path(self.tmp.name, "NSO_Group_Pegasus.stix2").write_text(json.dumps(STIX))

    def tearDown(self):
        self.tmp.cleanup()

    def test_contar(self):
        c = espiao.contar(espiao.carregar(self.tmp.name))
        self.assertEqual(c["total"], 4)
        self.assertEqual(c["listas"], 1)
        self.assertEqual(dict(c["por_tipo"])["domain-name"], 2)

    def test_conferir_acha_dominio_e_app(self):
        achados = espiao.conferir(espiao.carregar(self.tmp.name),
                                  "visitou https://free247downloads.com/x\ncom.espiao.teste\n")
        valores = {v for _, _, v in achados}
        self.assertEqual(valores, {"free247downloads.com", "com.espiao.teste"})

    def test_conferir_sem_falso_positivo_em_subdominio_parecido(self):
        self.assertEqual(espiao.conferir(espiao.carregar(self.tmp.name), "naourlpush.network"), [])

    def test_comando_conferir(self):
        arq = Path(self.tmp.name, "meus.txt")
        arq.write_text("urlpush.net\n")
        cod, out = rodar("espiao", "conferir", self.tmp.name, str(arq))
        self.assertEqual(cod, 3)
        self.assertIn("ACHEI", out)
        arq.write_text("com.whatsapp\n")
        cod, out = rodar("espiao", "conferir", self.tmp.name, str(arq))
        self.assertEqual(cod, 0)
        self.assertIn("NÃO prova", out)

    def test_ler_indice(self):
        y = ("indicators:\n  -\n    type: github\n    name: Teste\n    github:\n      owner: o\n      repo: r\n"
             "      branch: main\n      path: a/b.stix2\n\n  -\n    type: download\n    name: Outro\n"
             "    download_url: https://x.org/c.stix2\n")
        self.assertEqual(espiao.ler_indice(y), [("Teste", "https://raw.githubusercontent.com/o/r/main/a/b.stix2"),
                                               ("Outro", "https://x.org/c.stix2")])

    def test_pasta_vazia(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(rodar("espiao", "contar", d)[0], 2)


class TestConferivel(unittest.TestCase):
    def test_repo_completo_tira_10(self):
        with tempfile.TemporaryDirectory() as d:
            r = Path(d)
            (r / "src").mkdir()
            (r / "tests").mkdir()
            for i in range(60):
                (r / "src" / f"m{i}.py").write_text("x = 1\n")
            for i in range(12):
                (r / "tests" / f"test_{i}.py").write_text("pass\n")
            (r / ".github" / "workflows").mkdir(parents=True)
            (r / ".github" / "workflows" / "ci.yml").write_text("on: push\n")
            (r / "LICENSE").write_text("GNU GENERAL PUBLIC LICENSE Version 3 ... GNU Affero General Public License")
            (r / "SECURITY.md").write_text("Report a vulnerability to ...")
            (r / "README.md").write_text("Independent audit by Cure53. Verify the signature with gpg --verify. "
                                         "Reproducible builds.")
            res = conferivel.analisar(d)
            self.assertEqual(res["nota"], 10, conferivel.texto(res))
            self.assertIn("GPL", res["pontos"][1][1])
            self.assertNotIn("AGPL", res["pontos"][1][1])

    def test_vitrine_e_telemetria(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d, "README.md").write_text("O melhor app de privacidade!")
            Path(d, "app.js").write_text("import posthog from 'posthog-js'\n")
            res = conferivel.analisar(d)
            self.assertLessEqual(res["nota"], 2)
            self.assertIn("telemetria no código", res["pontos"][-1][1])

    def test_texto_avisa_que_nao_e_seguro(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertIn("não se é seguro", conferivel.texto(conferivel.analisar(d)))


if __name__ == "__main__":
    unittest.main()
