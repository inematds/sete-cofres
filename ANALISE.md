# Como os 7 funcionam (lido em 20/12/2026)

Clones rasos do ramo principal em 20/12/2026. Onde está escrito "no código", o trecho foi conferido
no arquivo indicado. O resto vem da documentação oficial de cada projeto (links em FONTES.md).

## 7. MVT — Mobile Verification Toolkit
- **O que é:** ferramenta de linha de comando da Anistia Internacional (julho de 2021, Projeto Pegasus).
  Lê um backup do iPhone ou dados de um Android e compara cada registro com listas de indicadores.
- **As listas:** o índice oficial `mvt-indicators/indicators.yaml` aponta 20 arquivos STIX2. Contamos
  11.645 indicadores no dia 20/12/2026 (kit `espiao contar`), entre eles 1.549 do Pegasus e 6.086 de
  stalkerware. São domínios (1.182 só nas campanhas de espião mercenário), arquivos, apps, IPs, e-mails.
- **Licença:** MVT License 1.1 (aberta para ler; uso com consentimento de quem é analisado).
- **Limite:** espião novo não está em lista. Resultado limpo não é atestado.
- **Raio-x:** 7 de 10 (sem auditoria, versão assinada ou build reproduzível citados no repositório).

## 6. Mullvad VPN
- **O que é:** app de VPN (Rust no núcleo: `mullvad-daemon/`, `talpid-*`), desktop e celular, GPL-3.0.
- **Conta:** um número aleatório, sem usuário, senha nem e-mail; aceita dinheiro em envelope com um código
  de pagamento (páginas de ajuda da Mullvad).
- **Auditorias no repositório:** pasta `audits/` com relatórios de Cure53 (2018, 2020), Atredis (2022),
  X41 D-Sec (2024), NCC Group (2025) e Assured (2025).
- **Batida de 18/04/2023:** pelo relato da Mullvad, policiais suecos com mandado (cooperação com a
  Alemanha) saíram sem dado de cliente, porque ele não existia.
- **Limite:** a confiança sai do provedor e vai para a empresa da VPN; login e cookies continuam dizendo
  quem você é.
- **Raio-x:** 10 de 10.

## 5. OnionShare
- **O que é:** transforma o seu computador num serviço onion do Tor. O arquivo sai direto da sua
  máquina; nada é enviado a servidor de terceiro.
- **No código:** `cli/onionshare_cli/mode_settings.py` traz `"public": False` no padrão, ou seja, além do
  endereço `.onion` existe uma chave privada (client auth, em `onion.py`). Desligar a chave é escolha sua.
- **Limite:** quem tem endereço e chave abre; mande os dois por um canal cifrado. O computador fica
  ligado até a outra pessoa terminar.
- **Raio-x:** 9 de 10.

## 4. VeraCrypt
- **O que é:** continuação do TrueCrypt (IDRIX, 2013). Cria volume ou disco cifrado.
- **No código:** `src/Common/Pkcs5.c` usa 500.000 rodadas de PBKDF2 para volume comum (`bBoot ? 200000 :
  500000`). Cada tentativa de senha custa caro de propósito.
- **No kit:** `kit vera` segue a especificação (sal nos bytes 0–63, cabeçalho em AES-256-XTS nos bytes
  64–511, chave PBKDF2-HMAC-SHA512). No volume de teste do hashcat, a senha certa revela `VERA` e a
  errada, ruído: 0,16 s por tentativa num núcleo. O comando `file` diz só "data"; a entropia é 7,997 de 8.
- **Limite:** senha de 6 dígitos cai em cerca de 2 dias neste ritmo, num núcleo só (uma placa de vídeo é
  muito mais rápida). Frase longa é o que segura.
- **Raio-x:** 10 de 10.

## 3. Tor
- **O que é:** roteamento em camadas por 3 relés (guarda, meio, saída). A guarda sabe quem você é e não
  sabe aonde você vai; a saída sabe aonde vai e não sabe quem é.
- **Onde está o código:** GitLab do Tor Project (`gitlab.torproject.org/tpo/core/tor`, último commit
  em 05/12/2026). O espelho `github.com/torproject/tor` parou em 05/03/2024. Também existe o Arti, em Rust.
- **Playpen (2015):** o FBI operou o site por cerca de 13 dias e usou uma falha do Firefox, o navegador
  por trás do Tor Browser. A EFF fala em "mais de mil" computadores; uma transcrição de 2016 fala em
  cerca de 8.000, em 120 países.
- **Limite:** protege o caminho; a ponta (navegador, sistema) é o ponto fraco. Atualize e use o nível
  "Mais seguro", que desliga o JavaScript.
- **Raio-x:** 8 de 10 (o canal de segurança e as auditorias ficam fora deste repositório).

## 2. GrapheneOS
- **O que é:** Android reforçado, aberto, em cerca de 190 repositórios. Suporte oficial: Pixel (a
  Motorola anunciou parceria em 2026).
- **Três ajustes que fazem muito:** reinício automático depois de 18 h travado (os dados voltam ao
  estado "em repouso"); porta USB-C só carrega com a tela travada; senha de coação que apaga o aparelho,
  inclusive eSIM.
- **Cellebrite:** matrizes vazadas (abril de 2024, fevereiro e outubro de 2025, 404 Media) mostram Pixel
  com GrapheneOS atualizado fora do alcance da ferramenta.
- **Limite:** celular desbloqueado na mão de outra pessoa não tem defesa. Não testamos (exige um Pixel).

## 1. Signal
- **O que é:** mensagens, contatos e grupos cifrados de ponta a ponta. App Android, iPhone, desktop e
  servidor abertos (AGPL-3.0).
- **Quando intimado:** em 2016 (Virgínia, EUA, 2 números de telefone) entregou só a hora de criação da
  conta e a data da última conexão. Há outras respostas publicadas em signal.org/bigbrother (2021 e 2026).
- **Limite:** celular já infectado lê tudo antes de cifrar (por isso existe o MVT); quem recebe pode
  tirar print. Ligue mensagens temporárias e o PIN de bloqueio de cadastro.
- **Raio-x:** 8 de 10.

## O contrário: ANOM
O FBI operou em segredo um celular "cifrado", o ANOM: mais de 12 mil aparelhos, mais de 300 grupos
criminosos, mais de 100 países (Departamento de Justiça); 27 milhões de mensagens (Europol). Código
fechado: ninguém de fora conseguia conferir. A diferença dos 7 é essa: o código está aberto.
