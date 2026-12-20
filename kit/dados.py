"""Os 7 projetos abertos, com os fatos conferidos em 20/12/2026 (fonte de cada um em FONTES.md).

Regra do kit: cada projeto tem o que protege, o LIMITE honesto e o que a empresa/projeto
consegue entregar quando a polícia pede. Nada aqui diz "seguro" ou "anônimo".
"""

SETE = [
    {
        "id": "mvt", "nome": "MVT (Mobile Verification Toolkit)", "repo": "https://github.com/mvt-project/mvt",
        "estrelas": 16443, "licenca": "MVT License 1.1 (aberta para ler; uso com consentimento)",
        "quem": "Security Lab da Anistia Internacional (julho de 2021, no Projeto Pegasus)",
        "protege": "procura sinais de programa espião (Pegasus, Predator, stalkerware) num backup do SEU celular",
        "limite": "resultado limpo só quer dizer que nada CONHECIDO apareceu; espião novo ainda não está em lista nenhuma. É linha de comando.",
        "entrega": "não há empresa no meio: roda no seu computador, com o seu backup",
        "plataformas": ["linux", "mac", "windows"], "celular": ["android", "iphone"],
        "rodamos": "sim: baixamos as 20 listas públicas que o MVT usa e contamos 11.645 indicadores (1.549 do Pegasus)",
    },
    {
        "id": "mullvad", "nome": "Mullvad VPN (app)", "repo": "https://github.com/mullvad/mullvadvpn-app",
        "estrelas": 7896, "licenca": "GPL-3.0",
        "quem": "Mullvad VPN AB (Suécia)",
        "protege": "esconde do seu provedor de internet e do Wi-Fi público para onde você navega; a conta é só um número, sem e-mail",
        "limite": "VPN NÃO deixa ninguém anônimo: a confiança passa do provedor para a empresa da VPN, e login e cookies no navegador continuam dizendo quem você é",
        "entrega": "segundo a própria Mullvad, em 18/04/2023 a polícia sueca foi ao escritório com mandado e saiu sem levar dado de cliente (não existia)",
        "plataformas": ["linux", "mac", "windows"], "celular": ["android", "iphone"],
        "rodamos": "não: lemos o código e o relato da empresa",
    },
    {
        "id": "onionshare", "nome": "OnionShare", "repo": "https://github.com/onionshare/onionshare",
        "estrelas": 7293, "licenca": "GPL-3.0",
        "quem": "projeto comunitário",
        "protege": "manda um arquivo direto do seu computador para outra pessoa, pela rede Tor, sem servidor no meio (nada de Drive, Dropbox ou WeTransfer)",
        "limite": "quem tiver o endereço abre; se você mandar o endereço por um app que alguém lê, essa pessoa também abre. O seu computador fica ligado até a outra pessoa baixar.",
        "entrega": "não há servidor de terceiro para receber ordem judicial: o arquivo nunca é enviado a ninguém",
        "plataformas": ["linux", "mac", "windows"], "celular": ["android", "iphone"],
        "rodamos": "não: lemos o código e a página de segurança",
    },
    {
        "id": "veracrypt", "nome": "VeraCrypt", "repo": "https://github.com/veracrypt/VeraCrypt",
        "estrelas": 12390, "licenca": "Apache-2.0 + licença TrueCrypt 3.0",
        "quem": "IDRIX (França), continuação do TrueCrypt desde 2013",
        "protege": "cofre cifrado para arquivos ou disco inteiro; o volume não tem assinatura e parece ruído",
        "limite": "não salva senha curta ou repetida, nem quem viu você digitar",
        "entrega": "não guarda cópia da chave em lugar nenhum (o BitLocker do Windows pode guardar na conta Microsoft)",
        "plataformas": ["linux", "mac", "windows"], "celular": [],
        "rodamos": "sim: o kit abre o cabeçalho de um volume de teste público (hashcat) pela especificação: senha errada = ruído, certa = VERA",
    },
    {
        "id": "tor", "nome": "Tor", "repo": "https://gitlab.torproject.org/tpo/core/tor",
        "estrelas": 5186, "licenca": "BSD-3-Clause",
        "quem": "Tor Project (o espelho github.com/torproject/tor parou em 05/03/2024; o código vivo está no GitLab deles)",
        "protege": "passa a conexão por 3 relés de voluntários; cada um só conhece o vizinho de antes e o de depois",
        "limite": "protege o caminho, não as pontas: no caso Playpen (2015) o FBI entrou pelo navegador. Atualize o Tor Browser e use o nível 'Mais seguro'.",
        "entrega": "relé não guarda quem é você e para onde vai ao mesmo tempo",
        "plataformas": ["linux", "mac", "windows"], "celular": ["android"],
        "rodamos": "não: lemos o código (clone do GitLab de 05/12/2026)",
    },
    {
        "id": "grapheneos", "nome": "GrapheneOS", "repo": "https://github.com/GrapheneOS",
        "estrelas": 617, "licenca": "várias abertas (sistema inteiro em ~190 repositórios)",
        "quem": "GrapheneOS Foundation",
        "protege": "Android reforçado: reinicia sozinho depois de 18 h travado, USB-C só carrega com a tela travada, senha de coação apaga tudo (até o eSIM)",
        "limite": "celular já desbloqueado na mão de outra pessoa não tem defesa; e hoje só roda em Pixel do Google",
        "entrega": "matrizes vazadas da Cellebrite (2024 e 2025, 404 Media) mostram Pixel com GrapheneOS atualizado fora do alcance",
        "plataformas": [], "celular": ["pixel"],
        "rodamos": "não: precisa de um Pixel; lemos a documentação",
    },
    {
        "id": "signal", "nome": "Signal", "repo": "https://github.com/signalapp",
        "estrelas": 29831, "licenca": "AGPL-3.0",
        "quem": "Signal Foundation",
        "protege": "mensagens, contatos e grupos cifrados de ponta a ponta; o Signal não tem as chaves",
        "limite": "não protege celular já infectado (é para isso que existe o MVT) e quem recebe pode tirar print. Ligue mensagens temporárias e o PIN de bloqueio de cadastro.",
        "entrega": "intimado em 2016 (Virgínia, EUA) sobre 2 usuários, entregou só a data do cadastro e a da última conexão",
        "plataformas": ["linux", "mac", "windows"], "celular": ["android", "iphone"],
        "rodamos": "não: lemos o código e a página signal.org/bigbrother",
    },
]

# Caso que fecha o vídeo: o "oitavo", ao contrário, com código fechado.
ANOM = ("ANOM: celular 'cifrado' que o FBI controlava em segredo. Mais de 12 mil aparelhos, mais de 300 grupos "
        "criminosos, mais de 100 países (Departamento de Justiça dos EUA); 27 milhões de mensagens (Europol). "
        "Ninguém de fora lia o código. Os 7 deste kit têm o código aberto para quem quiser ler.")


def por_id(i):
    for p in SETE:
        if p["id"] == i:
            return p
    raise KeyError(f"projeto desconhecido: {i} (use: {', '.join(p['id'] for p in SETE)})")
