"""Qual dos 7 serve para o SEU caso. Você diz a situação; o kit diz por onde começar e o limite.

Situações (use os nomes curtos na linha de comando):
  notebook   perdi ou roubaram o notebook: quem pegar lê os meus arquivos?
  espiao     acho que tem programa espião no meu celular
  conversa   quero conversar sem a empresa do app ler
  arquivo    preciso mandar um arquivo sensível sem passar por Drive/WeTransfer
  wifi       uso Wi-Fi de hotel, aeroporto, café
  celular    meu celular pode ser apreendido ou roubado travado
  fonte      sou jornalista/advogado e protejo quem fala comigo
"""
from .dados import por_id

SITUACOES = {
    "notebook": {"pergunta": "Perdi ou roubaram o notebook: quem pegar lê os meus arquivos?",
                 "ordem": ["veracrypt"],
                 "passo": "Crie um volume VeraCrypt para a pasta que importa, com senha longa (frase de 5+ palavras). "
                          "No Windows com BitLocker, entre em aka.ms/myrecoverykey e veja se a Microsoft guarda a sua chave."},
    "espiao": {"pergunta": "Acho que tem programa espião no meu celular",
               "ordem": ["mvt", "signal"],
               "passo": "Faça um backup do celular e passe o MVT com as listas públicas. Resultado limpo não prova nada "
                        "contra espião novo; se o risco é alto, procure uma organização de direitos digitais."},
    "conversa": {"pergunta": "Quero conversar sem a empresa do app ler",
                 "ordem": ["signal"],
                 "passo": "Signal com mensagens temporárias e PIN de bloqueio de cadastro (Configurações > Conta)."},
    "arquivo": {"pergunta": "Preciso mandar um arquivo sensível sem passar por Drive/WeTransfer",
                "ordem": ["onionshare", "signal"],
                "passo": "OnionShare com a chave privada LIGADA; mande o endereço e a chave por um canal cifrado (Signal)."},
    "wifi": {"pergunta": "Uso Wi-Fi de hotel, aeroporto, café",
             "ordem": ["mullvad", "tor"],
             "passo": "VPN tira o dono do Wi-Fi do caminho; não esconde quem você é se você entra logado nos sites."},
    "celular": {"pergunta": "Meu celular pode ser apreendido ou roubado travado",
                "ordem": ["grapheneos", "signal"],
                "passo": "Em Pixel, GrapheneOS com reinício automático e USB só carga. Em qualquer celular: senha longa "
                         "em vez de padrão de desenho, e desligue o aparelho quando ele sair da sua mão."},
    "fonte": {"pergunta": "Sou jornalista/advogado e protejo quem fala comigo",
              "ordem": ["signal", "onionshare", "veracrypt", "tor", "mvt"],
              "passo": "Signal para conversar, OnionShare para receber documentos, VeraCrypt para guardar, "
                       "Tor para pesquisar, MVT se suspeitar de espião. O ponto fraco costuma ser a ponta: o aparelho."},
}


def escolher(situacao):
    if situacao not in SITUACOES:
        raise ValueError(f"situação desconhecida: {situacao}. Use: {', '.join(SITUACOES)}")
    s = SITUACOES[situacao]
    return {"situacao": situacao, "pergunta": s["pergunta"], "passo": s["passo"],
            "projetos": [por_id(i) for i in s["ordem"]]}


def texto(r):
    linhas = [f"Situação: {r['pergunta']}", ""]
    for n, p in enumerate(r["projetos"], 1):
        linhas += [f"{n}. {p['nome']} — {p['repo']}",
                   f"   protege: {p['protege']}",
                   f"   limite:  {p['limite']}"]
    linhas += ["", f"Primeiro passo: {r['passo']}",
                "O kit não instala nada. Baixe sempre do site oficial de cada projeto."]
    return "\n".join(linhas)
