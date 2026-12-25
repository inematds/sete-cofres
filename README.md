# sete-cofres — os 7 repositórios do GitHub que o FBI gostaria de poder banir

[![Sete cofres — 7 repositórios do GitHub que o FBI gostaria de poder banir](guia/assets/banner.jpg)](https://inematds.github.io/sete-cofres/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

Você quer que, se o notebook sumir, o celular for roubado ou alguém próximo instalar um espião, os seus
dados continuem fechados. Este guia gratuito junta os 7 projetos abertos do GitHub que mais trabalho dão a
quem tenta entrar, cada um com o que protege, o limite honesto e o que a empresa entrega quando a polícia
pede; diz qual usar na sua situação e o primeiro passo; e traz um kit em Python que confere parte disso no
seu computador, sem instalar nada. Para ler, não precisa de nada; para o kit, Python 3.

## 📖 Guia de uso

Guia completo (landing + passo a passo): **https://inematds.github.io/sete-cofres/guia/**

---

O próprio FBI tem uma tabela do que consegue tirar de cada app de mensagem. Na coluna do Signal estão
só duas linhas: a data do cadastro e a da última conexão. O Departamento de Justiça dos EUA chama esse
tipo de proteção de "criptografia à prova de mandado". Este projeto junta os **7 projetos abertos do
GitHub** que mais trabalho dão a quem quer entrar nos seus arquivos, nas suas mensagens ou no seu
celular. Explica como cada um funciona, o limite honesto de cada um e o que a empresa consegue
entregar quando a polícia pede. Traz também um kit para você conferir parte disso no seu computador.

> Não encontramos registro de pedido do FBI ao GitHub para tirar nenhum destes projetos do ar. "Gostaria
> de banir" é a nossa leitura. Em dezembro de 2024, o próprio FBI e a CISA recomendaram aos americanos
> apps de mensagem cifrada, depois da invasão Salt Typhoon nas operadoras.

Este material é para educação e para proteger os **seus** dados: notebook perdido, celular roubado,
espião instalado por alguém próximo, fonte de jornalista, sigilo de advogado. Use só em aparelhos
seus ou com permissão.

## Os 7

| # | Projeto | O que protege | O limite honesto | Quando a polícia pede |
|---|---|---|---|---|
| 7 | [MVT](https://github.com/mvt-project/mvt) (Anistia Internacional) | procura sinais de espião (Pegasus, Predator, stalkerware) num backup do seu celular | resultado limpo só quer dizer que nada **conhecido** apareceu | não há empresa no meio: roda no seu computador |
| 6 | [Mullvad VPN](https://github.com/mullvad/mullvadvpn-app) | esconde do provedor e do Wi-Fi público para onde você navega; a conta é só um número, sem e-mail | VPN **não** deixa ninguém anônimo: a confiança passa para a empresa da VPN | 18/04/2023: a polícia sueca foi com mandado e saiu sem dado de cliente (relato da Mullvad) |
| 5 | [OnionShare](https://github.com/onionshare/onionshare) | manda arquivo direto do seu computador pela rede Tor, sem servidor no meio | quem tem o endereço abre; o computador fica ligado até a outra pessoa baixar | não há servidor de terceiro para receber a ordem |
| 4 | [VeraCrypt](https://github.com/veracrypt/VeraCrypt) | cofre cifrado para arquivos ou disco; o volume não tem assinatura e parece ruído | não salva senha curta ou repetida | não guarda cópia da chave (o BitLocker pode guardar na conta Microsoft) |
| 3 | [Tor](https://gitlab.torproject.org/tpo/core/tor) | 3 relés de voluntários; cada um só conhece o vizinho | protege o caminho, não as pontas (caso Playpen, 2015: o FBI entrou pelo navegador) | relé não sabe ao mesmo tempo quem é você e aonde vai |
| 2 | [GrapheneOS](https://github.com/GrapheneOS) | Android reforçado: reinicia sozinho após 18 h travado, USB só carrega com tela travada, senha de coação apaga tudo | celular já desbloqueado não tem defesa; suporte oficial hoje é Pixel | matrizes vazadas da Cellebrite (2024–2025) mostram Pixel com GrapheneOS atualizado fora do alcance |
| 1 | [Signal](https://github.com/signalapp) | mensagens, contatos e grupos cifrados de ponta a ponta | não protege celular já infectado; quem recebe pode tirar print | 2016, Virgínia: entregou só a data do cadastro e a da última conexão |

**O código por trás de um deles resistiu ao FBI por 12 meses.** Em julho de 2008, a Polícia Federal
apreendeu 5 HDs do banqueiro Daniel Dantas (Operação Satiagraha), cifrados com o **TrueCrypt**, o
programa que deu origem ao VeraCrypt. O Instituto Nacional de Criminalística tentou por cerca de 5
meses, o FBI por cerca de 12, e os discos voltaram em abril de 2010 sem abrir. A força veio da senha.

**E o contrário:** o FBI já operou um celular "cifrado" em segredo, o ANOM. Mais de 12 mil aparelhos,
mais de 300 grupos criminosos, mais de 100 países (Departamento de Justiça); 27 milhões de mensagens
(Europol). Ninguém de fora lia o código. Os 7 daqui têm o código aberto para quem quiser ler.

Fontes de cada fato: [FONTES.md](FONTES.md). Como cada um funciona, com o arquivo do código onde
conferimos: [ANALISE.md](ANALISE.md).

## Os 7 juntos: quatro camadas

Nenhum cobre tudo. Cada projeto fecha uma porta de uma camada:

| Camada | Projetos | O que cobre |
|---|---|---|
| Dados | VeraCrypt · OnionShare | o arquivo parado (o cofre) e o arquivo em trânsito (entrega direta, sem nuvem) |
| Comunicação | Signal | a conversa e a chamada, cifradas de ponta a ponta |
| Internet | Mullvad · Tor | quem enxerga por onde você navega |
| Dispositivos | GrapheneOS · MVT | o celular que abre tudo isso; se ele for invadido, as outras camadas ficam expostas |

**Se você roda servidores e agentes de IA, por onde começar:**

| Prioridade | Projeto | Para quê |
|---|---|---|
| Alta | VeraCrypt | backups, código e propriedade intelectual cifrados, com a chave só com você |
| Alta | MVT | procurar sinais de espionagem conhecida nos celulares que aprovam e controlam os seus sistemas |
| Média | Signal | passar informação sensível (acessos, decisões) fora do e-mail e do chat comum |
| Média | OnionShare | mandar arquivo confidencial sem passar por serviço de nuvem |
| Média | GrapheneOS | um celular só para administrar a infraestrutura (exige Pixel compatível) |
| Baixa | Mullvad | privacidade da conexão (serviço pago; não é anonimato) |
| Baixa | Tor | navegação com mais privacidade (mais lenta; alguns sites recusam) |

**Um zelador de segurança.** Quem dá autonomia a agentes de IA ganha uma tarefa nova: vigiar o que
cada agente pode tocar. Um zelador de segurança digital faz essa ronda em cinco pontos (credenciais e
segredos, permissões dos agentes, integridade dos arquivos, backups cifrados, dispositivos
conectados), corrige sozinho só o que tem baixo risco, pede a validação de uma pessoa para o resto
e deixa relatório para auditoria.

**Dois avisos que o cofre não resolve:**

- Regras escritas para os agentes (`CLAUDE.md`, `AGENTS.md`) orientam o comportamento, mas não isolam
  tecnicamente um projeto do outro.
- Cofre aberto é cofre aberto: com o volume VeraCrypt montado (aberto com a senha), um agente autorizado lê os arquivos
  como você lê.

Quanto mais autonomia você dá aos agentes, mais importa controlar na técnica, e não só na regra,
quais recursos, informações e credenciais cada um acessa.

## O que rodamos e o que lemos

- **Rodamos:** o kit abriu o cabeçalho de um volume VeraCrypt de teste público (do projeto hashcat,
  senha `hashcat`). Com a senha errada saiu ruído, com a certa saiu `VERA`, e cada tentativa custou
  0,16 s num núcleo. Baixamos as **20 listas públicas** que o MVT usa e contamos **11.645
  indicadores** (1.549 do Pegasus, 6.086 de stalkerware). E passamos o raio-x de conferência nos
  códigos (clones de 20/12/2026).
- **Lemos o código e a documentação:** Mullvad, OnionShare, Tor e Signal. O GrapheneOS precisa de um
  Pixel: lemos a documentação.
- **Não dizemos** que algum deles é "seguro" ou "anônimo". Cada um fecha uma porta; a porta que fica
  aberta está na coluna do limite.

## Uma coisa para fazer esta semana

Se o seu notebook Windows usa BitLocker, entre em **aka.ms/myrecoverykey**, faça login e veja se a
Microsoft guarda a sua chave de recuperação. Em janeiro de 2026, a imprensa (Forbes, TechCrunch)
noticiou que a Microsoft entregou ao FBI as chaves de 3 notebooks num caso em Guam.

## O kit (só Python; não instala nem monta nada)

```bash
git clone https://github.com/inematds/sete-cofres && cd sete-cofres
pip install cryptography            # só para o comando vera
python3 -m kit lista                # os 7: protege, limite, o que entregam
python3 -m kit escolher notebook    # ou: espiao, conversa, arquivo, wifi, celular, fonte
python3 -m kit ruido exemplos/volume-teste.vc exemplos/notas.zip
python3 -m kit vera exemplos/volume-teste.vc --senha 123456 --senha hashcat
python3 -m kit espiao baixar listas && python3 -m kit espiao contar listas
python3 -m kit espiao conferir listas meus-apps.txt
python3 -m kit conferivel <pasta-de-um-repositorio>
python3 -m unittest                 # 30 testes
```

| Comando | O que faz |
|---|---|
| `lista` | os 7 com o que protege, o limite e o que entregam quando a polícia pede |
| `escolher <situação>` | qual usar no seu caso e o primeiro passo |
| `ruido` | o arquivo se denuncia (ZIP, PDF, BitLocker…) ou parece ruído? (entropia de 0 a 8) |
| `vera` | abre o cabeçalho de um volume VeraCrypt pela especificação (SHA-512 + AES) e mede quanto custa cada tentativa de senha |
| `espiao` | baixa, conta e confere as listas públicas de espião que o MVT usa (não substitui o MVT) |
| `conferivel` | nota de 0 a 10: dá para **conferir** o código (licença, testes, CI, auditoria, versão assinada, build reproduzível, telemetria)? |

Raio-x de 20/12/2026 ([exemplos/raiox-7.txt](exemplos/raiox-7.txt)): VeraCrypt 10, Mullvad 10,
OnionShare 9, Signal 8, Tor 8, MVT 7. O GrapheneOS não entra: são cerca de 190 repositórios.
A nota mede se dá para conferir, não se é seguro.

## Quanto custa

O guia e o kit são gratuitos, e o kit não cobra por uso. A IA é opcional: ela usa o limite do plano que você já tem. Dos 7 projetos, o Mullvad VPN é um serviço pago e o GrapheneOS pede um celular Pixel compatível. Confira o preço no site oficial.

- **🧠 IA:** Opcional. Se você colar o pedido do guia na sua IA, ela explica um projeto pelo código ou roda o kit por você. Isso gasta o limite do seu plano.
- **⚙️ Programa, sem IA:** Os 6 comandos do kit rodam no seu computador com Python 3, sem gastar IA: lista, escolher, ruido, vera, espiao e conferivel.
- **🔌 Serviço externo:** O kit não usa API paga nem chave. Só o comando que baixa as listas públicas de espião acessa a internet, e é grátis.

## O que vem no kit

Este kit serve para você escolher, entre 7 projetos abertos, por onde começar a fechar os seus dados, e conferir parte do que eles prometem no seu computador. Para isso, você recebe:

**O que o programa faz**

- **[Lista dos 7 projetos](kit/dados.py)**: mostra o que cada projeto protege, o limite dele e o que dá para entregar quando a polícia pede.
- **[Escolha pela sua situação](kit/escolher.py)**: indica quais dos 7 servem para o seu caso, entre 7 situações prontas, e diz o primeiro passo.
- **[Teste do ruído](kit/ruido.py)**: olha o começo de um arquivo e diz se ele revela o próprio tipo ou parece ruído, como um cofre cifrado.
- **[Teste de senha do cofre](kit/vera.py)**: testa senhas num cofre VeraCrypt do tipo SHA-512 com AES e estima o tempo para testar todas as senhas.
- **[Listas públicas de espião](kit/espiao.py)**: baixa e conta as listas que o MVT usa e procura esses nomes num texto seu. Não atesta celular limpo.
- **[Raio-x do código](kit/conferivel.py)**: dá nota de 0 a 10 para o quanto dá para conferir um projeto já baixado. Não diz se ele é seguro.

**O que vem junto**

- **[Arquivos para treinar](exemplos)**: traz um cofre de teste público, notas fictícias e uma lista de apps para você experimentar o kit.
- **[Resultados já rodados](exemplos/raiox-7.txt)**: mostra o raio-x de 6 dos 7 projetos, a contagem das listas de espião e um teste de senha.
- **[Análise dos 7](ANALISE.md)**: explica como cada projeto funciona, com o limite dele e o que foi conferido no código.
- **[Fontes dos fatos](FONTES.md)**: reúne os links de onde saíram os fatos e marca o que foi confirmado e o que não foi.
- **[Playbook para montar o seu](PLAYBOOK.md)**: ensina a construir o kit do zero, passo a passo, com um pedido pronto para copiar na sua IA.
- **[30 testes automáticos](tests/test_kit.py)**: confere se as funções do kit respondem como deveriam no seu computador.

## O processo, do início ao fim

| # | Passo | Comando | Quem |
|---|---|---|---|
| 1 | Escolher pela sua situação | `python3 -m kit escolher <situação>` | 🧠 você |
| 2 | Conferir o código antes de instalar | `git clone --depth 1 <repo> && python3 -m kit conferivel <pasta>` | ⚙️ kit |
| 3 | Baixar só do site oficial e conferir a assinatura da versão | página de download de cada projeto | 🧠 você |
| 4 | Ver por que a senha manda no VeraCrypt | `python3 -m kit vera exemplos/volume-teste.vc --senha …` | ⚙️ kit |
| 5 | Conferir as listas de espião (e o MVT, se houver suspeita) | `python3 -m kit espiao baixar listas && … conferir listas arquivo.txt` | ⚙️ kit |
| 6 | Fazer a tarefa da semana (BitLocker) | aka.ms/myrecoverykey | 🧠 você |
| 7 | Pedir à sua IA para explicar um projeto pelo código | cole o pedido da seção "Pergunte à sua IA" do guia | 🤖 sua IA |

Manual de construção (da pasta vazia ao kit): [PLAYBOOK.md](PLAYBOOK.md).

## Licença

Kit: MIT. O arquivo `exemplos/volume-teste.vc` é o volume de teste público do hashcat (senha
`hashcat`), usado só para conferir a especificação. Os 7 projetos têm as licenças deles.
