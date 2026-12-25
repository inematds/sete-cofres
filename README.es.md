# sete-cofres — los 7 repositorios de GitHub que el FBI quisiera poder prohibir

[![Siete bóvedas — 7 repositorios de GitHub que el FBI quisiera poder prohibir](guia/assets/banner-es.jpg)](https://inematds.github.io/sete-cofres/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Si tu laptop se pierde, te roban el celular o alguien cercano a ti instala un programa espía, quieres
que tus datos sigan bajo llave. Esta guía gratuita reúne los 7 proyectos de código abierto de GitHub
que más le dificultan el acceso a quien intenta entrar. De cada uno, explica qué protege, hasta dónde
llega su protección y qué entrega la empresa cuando la policía se lo pide. También te dice cuál usar
en tu situación y cómo dar el primer paso, e incluye un kit en Python que comprueba algunas de estas
protecciones en tu computadora sin instalar nada. Para leer la guía no necesitas nada. Para usar el
kit, necesitas Python 3.

## 📖 Guía de uso

Guía completa (página de inicio + instrucciones paso a paso): **https://inematds.github.io/sete-cofres/guia/es/**

---

El propio FBI tiene una tabla de lo que puede obtener de cada aplicación de mensajería. En la columna
de Signal solo aparecen dos datos: la fecha de registro y la de la última conexión. El Departamento
de Justicia de EE. UU. llama a este tipo de protección «cifrado a prueba de órdenes judiciales».
Este proyecto reúne los **7 proyectos de código abierto de GitHub** que más le complican el trabajo
a quien quiere acceder a tus archivos, tus mensajes o tu celular. Explica cómo funciona cada uno,
cuáles son sus límites reales y qué puede entregar la empresa cuando la policía se lo pide.
También incluye un kit para que puedas comprobar parte de esto en tu computadora.

> No encontramos ningún registro de que el FBI le haya pedido a GitHub que retire alguno de estos
> proyectos. «Quisiera poder prohibir» es nuestra interpretación. En diciembre de 2024, el propio FBI
> y la CISA recomendaron a los estadounidenses usar aplicaciones de mensajería cifrada tras la
> intrusión de Salt Typhoon en las operadoras.

Este material es educativo y sirve para proteger **tus** datos en situaciones como la pérdida de
una laptop, el robo de un celular, la instalación de software espía por alguien cercano, la protección
de una fuente periodística o el secreto profesional de un abogado. Úsalo solo en dispositivos
propios o con autorización.

## Los 7

| # | Proyecto | Qué protege | El límite real | Cuando la policía lo pide |
|---|---|---|---|---|
| 7 | [MVT](https://github.com/mvt-project/mvt) (Amnistía Internacional) | busca indicios de software espía (Pegasus, Predator, stalkerware) en una copia de seguridad de tu celular | un resultado limpio solo quiere decir que no apareció nada **conocido** | no hay ninguna empresa de por medio, se ejecuta en tu computadora |
| 6 | [Mullvad VPN](https://github.com/mullvad/mullvadvpn-app) | oculta al proveedor de Internet y a la red Wi-Fi pública los sitios que visitas. La cuenta es solo un número, sin correo electrónico | una VPN **no** te da anonimato. Pasas a confiar en el proveedor de la VPN | 18/04/2023: la policía sueca llegó con una orden judicial y se fue sin datos de clientes (según Mullvad) |
| 5 | [OnionShare](https://github.com/onionshare/onionshare) | envía archivos directamente desde tu computadora por la red Tor, sin un servidor intermediario | cualquiera que tenga la dirección puede abrir el enlace. La computadora debe seguir encendida hasta que la otra persona descargue el archivo | no hay un servidor de terceros que pueda recibir la orden |
| 4 | [VeraCrypt](https://github.com/veracrypt/VeraCrypt) | bóveda cifrada para archivos o discos. El volumen no tiene firma y parece ruido | no compensa una contraseña corta o reutilizada | no guarda una copia de la clave (BitLocker puede guardarla en la cuenta de Microsoft) |
| 3 | [Tor](https://gitlab.torproject.org/tpo/core/tor) | usa 3 nodos de retransmisión operados por voluntarios. Cada uno solo conoce los nodos adyacentes | protege la ruta, pero los extremos quedan expuestos (caso Playpen, 2015: el FBI entró por el navegador) | ningún nodo sabe al mismo tiempo quién eres y adónde vas |
| 2 | [GrapheneOS](https://github.com/GrapheneOS) | Android reforzado: se reinicia automáticamente tras 18 h de bloqueo, el USB solo permite cargar con la pantalla bloqueada y la contraseña de coacción borra todo | si el celular ya está desbloqueado, queda expuesto. Actualmente, solo los Pixel tienen soporte oficial | las matrices filtradas de Cellebrite (2024–2025) muestran que un Pixel con GrapheneOS actualizado queda fuera de su alcance |
| 1 | [Signal](https://github.com/signalapp) | mensajes, contactos y grupos cifrados de extremo a extremo | un celular ya infectado queda expuesto y quien recibe el mensaje puede tomar una captura de pantalla | 2016, Virginia: solo entregó la fecha de registro y la de la última conexión |

**El código detrás de uno de ellos resistió al FBI durante 12 meses.** En julio de 2008, la Policía
Federal de Brasil incautó 5 discos duros del banquero Daniel Dantas (Operación Satiagraha), cifrados
con **TrueCrypt**, el programa que dio origen a VeraCrypt. El Instituto Nacional de Criminalística
intentó abrirlos durante unos 5 meses y el FBI durante unos 12. Los discos fueron devueltos en abril
de 2010 sin que pudieran abrirlos. La resistencia se debió a la contraseña.

**Y al revés:** el FBI operó en secreto un celular «cifrado», ANOM. Más de 12 mil dispositivos,
más de 300 grupos delictivos y más de 100 países (Departamento de Justicia). 27 millones de mensajes
(Europol). Nadie de fuera podía leer el código. Los 7 proyectos de esta lista tienen el código
abierto para quien quiera leerlo.

Las fuentes de cada dato están en [FONTES.md](FONTES.md). En [ANALISE.md](ANALISE.md) explicamos
cómo funciona cada proyecto e indicamos qué archivo del código consultamos para comprobarlo.

## Los 7 juntos: cuatro capas

Ningún proyecto lo cubre todo. Cada uno cierra una puerta en una de las capas:

| Capa | Proyectos | Qué cubre |
|---|---|---|
| Datos | VeraCrypt · OnionShare | el archivo en reposo (la bóveda) y el archivo en tránsito (envío directo, sin pasar por la nube) |
| Comunicación | Signal | los chats y las llamadas, con cifrado de extremo a extremo |
| Internet | Mullvad · Tor | quién puede ver por dónde navegas |
| Dispositivos | GrapheneOS · MVT | el celular desde el que accedes a todo esto; si queda comprometido, las demás capas también quedan expuestas |

**Si gestionas servidores y agentes de IA, por dónde empezar:**

| Prioridad | Proyecto | Para qué |
|---|---|---|
| Alta | VeraCrypt | cifrar tus copias de seguridad, tu código y tu propiedad intelectual con una clave que solo tú tienes |
| Alta | MVT | buscar señales de espionaje conocido en los celulares que usas para autorizar accesos y controlar tus sistemas |
| Media | Signal | compartir información sensible (accesos, decisiones) fuera del correo electrónico y del chat habitual |
| Media | OnionShare | enviar archivos confidenciales sin pasar por un servicio en la nube |
| Media | GrapheneOS | usar un celular dedicado a administrar la infraestructura (requiere un Pixel compatible) |
| Baja | Mullvad | proteger la privacidad de tu conexión (servicio de pago; no te da anonimato) |
| Baja | Tor | navegar con más privacidad (la navegación es más lenta y algunos sitios bloquean el acceso) |

**Un guardián de seguridad.** Si das autonomía a tus agentes de IA, tienes una tarea nueva: vigilar a qué
puede acceder cada agente. Un guardián de seguridad digital revisa cinco puntos (credenciales y
secretos, permisos de los agentes, integridad de los archivos, copias de seguridad cifradas y dispositivos
conectados), corrige por su cuenta solo lo que tiene bajo riesgo, pide la aprobación de una persona para el resto
y deja un informe para la auditoría.

**Dos advertencias sobre lo que la bóveda no resuelve:**

- Las reglas escritas para los agentes (`CLAUDE.md`, `AGENTS.md`) orientan su comportamiento, pero no aíslan
  técnicamente un proyecto de otro.
- Una bóveda abierta sigue abierta: con el volumen de VeraCrypt montado (abierto con la contraseña), un agente autorizado puede leer los archivos
  igual que tú.

Cuanta más autonomía das a tus agentes, más importa aplicar controles técnicos, además de las reglas,
para limitar los recursos, la información y las credenciales a los que accede cada uno.

## Lo que ejecutamos y lo que leímos

- **Ejecutamos el kit.** El kit abrió el encabezado de un volumen público de prueba de VeraCrypt
  (del proyecto hashcat, con la contraseña `hashcat`). Con la contraseña incorrecta obtuvimos ruido.
  Con la correcta obtuvimos `VERA`. Cada intento tomó 0,16 s en un núcleo. Descargamos las
  **20 listas públicas** que usa MVT y contamos **11.645 indicadores** (1.549 de Pegasus y 6.086 de
  stalkerware). También revisamos el código de los repositorios clonados el 20/12/2026.
- **Leímos el código y la documentación** de Mullvad, OnionShare, Tor y Signal. Para GrapheneOS,
  que requiere un Pixel, leímos la documentación.
- **No afirmamos** que alguno de ellos sea «seguro» o «anónimo». Cada uno cubre riesgos concretos.
  La columna de límites indica qué queda expuesto.

## Una cosa para hacer esta semana

Si tu laptop con Windows usa BitLocker, entra en **aka.ms/myrecoverykey**, inicia sesión y comprueba
si Microsoft guarda tu clave de recuperación. En enero de 2026, la prensa (Forbes, TechCrunch)
informó que Microsoft le entregó al FBI las claves de 3 laptops en un caso en Guam.

## El kit (solo Python, sin instalaciones ni montajes)

```bash
git clone https://github.com/inematds/sete-cofres && cd sete-cofres
pip install cryptography            # solo para el comando vera
python3 -m kit lista                # los 7: qué protegen, sus límites y qué entregan
python3 -m kit escolher notebook    # o: espiao, conversa, arquivo, wifi, celular, fonte
python3 -m kit ruido exemplos/volume-teste.vc exemplos/notas.zip
python3 -m kit vera exemplos/volume-teste.vc --senha 123456 --senha hashcat
python3 -m kit espiao baixar listas && python3 -m kit espiao contar listas
python3 -m kit espiao conferir listas meus-apps.txt
python3 -m kit conferivel <pasta-de-um-repositorio>
python3 -m unittest                 # 30 pruebas
```

| Comando | Qué hace |
|---|---|
| `lista` | muestra los 7, qué protege cada uno, sus límites y qué entregan cuando la policía lo pide |
| `escolher <situação>` | indica cuál usar en tu caso y cómo empezar |
| `ruido` | ¿el archivo delata su formato (ZIP, PDF, BitLocker…) o parece ruido? (entropía de 0 a 8) |
| `vera` | abre el encabezado de un volumen VeraCrypt según la especificación (SHA-512 + AES) y mide cuánto tarda cada intento con una contraseña |
| `espiao` | descarga, cuenta y comprueba las listas públicas de software espía que usa MVT (no reemplaza a MVT) |
| `conferivel` | califica de 0 a 10 qué tan fácil es **verificar** el código (licencia, pruebas, CI, auditoría, versión firmada, build reproducible, telemetría) |

La revisión del 20/12/2026 ([exemplos/raiox-7.txt](exemplos/raiox-7.txt)) dio estos resultados:
VeraCrypt 10, Mullvad 10, OnionShare 9, Signal 8, Tor 8 y MVT 7. GrapheneOS quedó fuera porque
abarca unos 190 repositorios. La puntuación mide qué tan fácil es verificar el código.

## Cuánto cuesta

La guía y el kit son gratuitos, y el kit no cobra por uso. La IA es opcional: usa el límite del plan que ya tienes. De los 7 proyectos, Mullvad VPN es un servicio de pago y GrapheneOS requiere un celular Pixel compatible. Revisa el precio en el sitio oficial.

- **🧠 IA:** Opcional. Si pegas la solicitud de la guía en tu IA, te explica un proyecto a partir del código o ejecuta el kit por ti. Eso consume el límite de tu plan.
- **⚙️ Programa, sin IA:** Los 6 comandos del kit se ejecutan en tu computadora con Python 3, sin gastar IA: lista, escolher, ruido, vera, espiao y conferivel.
- **🔌 Servicio externo:** El kit no usa API de pago ni clave. Solo el comando que descarga las listas públicas de programas espía accede a internet, y es gratis.

## Qué incluye el kit

Este kit te ayuda a elegir, entre 7 proyectos de código abierto, por dónde empezar a proteger tus datos, y a comprobar en tu computadora parte de lo que prometen. Para eso, recibes lo siguiente:

**Qué hace el programa**

- **[Lista de los 7 proyectos](kit/dados.py)**: muestra qué protege cada proyecto, hasta dónde llega esa protección y qué se puede entregar cuando la policía lo pide.
- **[Elección según tu situación](kit/escolher.py)**: indica cuáles de los 7 te sirven en tu caso, entre 7 situaciones ya preparadas, y te dice el primer paso.
- **[Prueba del ruido](kit/ruido.py)**: revisa el comienzo de un archivo y te dice si revela su propio tipo o si parece ruido, como una bóveda cifrada.
- **[Prueba de contraseña de la bóveda](kit/vera.py)**: prueba contraseñas en una bóveda de VeraCrypt del tipo SHA-512 con AES y estima el tiempo necesario para probar todas las contraseñas.
- **[Listas públicas de software espía](kit/espiao.py)**: descarga y cuenta las listas que usa MVT y busca esos nombres en un texto tuyo. No garantiza que el celular esté limpio.
- **[Radiografía del código](kit/conferivel.py)**: le da un puntaje de 0 a 10 a qué tanto se puede verificar un proyecto ya descargado. No dice si es seguro.

**Qué viene incluido**

- **[Archivos para practicar](exemplos)**: trae una bóveda de prueba pública, notas ficticias y una lista de aplicaciones para que pruebes el kit.
- **[Resultados ya ejecutados](exemplos/raiox-7.txt)**: muestra la radiografía de 6 de los 7 proyectos, el conteo de las listas de software espía y una prueba de contraseña.
- **[Análisis de los 7 (en portugués)](ANALISE.md)**: explica cómo funciona cada proyecto, con su límite y lo que se comprobó en el código.
- **[Fuentes de los hechos (en portugués)](FONTES.md)**: reúne los enlaces de donde salieron los hechos y marca qué se confirmó y qué no.
- **[Playbook para armar el tuyo (en portugués)](PLAYBOOK.md)**: enseña a construir el kit desde cero, paso a paso, con una solicitud lista para copiar en tu IA.
- **[30 pruebas automáticas](tests/test_kit.py)**: comprueban si las funciones del kit responden como deberían en tu computadora.

## El proceso, de principio a fin

| # | Paso | Comando | Quién |
|---|---|---|---|
| 1 | Elegir según tu situación | `python3 -m kit escolher <situação>` | 🧠 tú |
| 2 | Revisar el código antes de instalar | `git clone --depth 1 <repo> && python3 -m kit conferivel <pasta>` | ⚙️ kit |
| 3 | Descargar solo del sitio oficial y verificar la firma de la versión | página de descarga de cada proyecto | 🧠 tú |
| 4 | Ver por qué la contraseña es decisiva en VeraCrypt | `python3 -m kit vera exemplos/volume-teste.vc --senha …` | ⚙️ kit |
| 5 | Revisar las listas de software espía (y usar MVT si hay sospechas) | `python3 -m kit espiao baixar listas && … conferir listas arquivo.txt` | ⚙️ kit |
| 6 | Hacer la tarea de la semana (BitLocker) | aka.ms/myrecoverykey | 🧠 tú |
| 7 | Pedirle a tu IA que explique un proyecto a partir del código | pega la solicitud de la sección «Pregúntale a tu IA» de la guía | 🤖 tu IA |

El manual de construcción (de la carpeta vacía al kit) está en [PLAYBOOK.md](PLAYBOOK.md).

## Licencia

El kit tiene licencia MIT. El archivo `exemplos/volume-teste.vc` es el volumen público de prueba
de hashcat (contraseña `hashcat`) y se usa únicamente para verificar la especificación.
Los 7 proyectos tienen sus propias licencias.