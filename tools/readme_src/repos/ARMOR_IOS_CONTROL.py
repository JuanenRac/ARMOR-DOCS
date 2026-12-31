# The facts that do not depend on the language, and the words of every language, of ARMOR-IOS-CONTROL, in the universal README layout.
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.

from readme_src._kit import structure

FACTS = {
  "emoji": "📱",
  "layout": "universal",
  "license_badge": "License-GPL%203.0--or--later-blue",
  "status": [
    [
      "software",
      "yellow",
    ],
    [
      "tests",
      "yellow",
    ],
    [
      "ui",
      "orange",
    ],
    [
      "hardware",
      "orange",
    ],
    [
      "security",
      "orange",
    ],
    [
      "integration",
      "orange",
    ],
    [
      "docs",
      "yellow",
    ],
  ],
  "badges": [
    [
      "Language",
      "Swift",
      "f05138",
    ],
    [
      "UI",
      "SwiftUI",
      "0a84ff",
    ],
    [
      "Languages",
      "8",
      "00E5FF",
    ],
    [
      "Tests",
      "{{fact:swift_tests:ARMOR-IOS-CONTROL}}%20passing",
      "2ea44f",
    ],
  ],
}

TEXT = {
  "en": {
    "tagline": "iPhone operator client for ARMOR-SERVER: status, arming, alarms, alarm panels, cameras and the assistant, in eight languages",
    "honest": "the rules of the app (server link, parsing, choice of address, lock of the phone, vault of the session, trust in the certificate, alarm policy, use cases, MJPEG cutting) are the Swift package `ArmorCore`, covered by {{fact:swift_tests:ARMOR-IOS-CONTROL}} unit tests that run with `swift test` on macOS or Linux, and `tools/ios_lint.py` checks the structure, the eight language tables and the contract without a Mac. What is **not** proven yet: the SwiftUI screens and the parts that need an iPhone (Face ID, Keychain, certificate rules, live camera, push through Firebase) have not been built in Xcode or run on a device. The app also runs from end to end against a simulated server and a simulated watch, cuts and failures included (evidence: simulator).",
    "glance": [
      [
        "Role",
        "iPhone operator client for ARMOR-SERVER (family: Clients, parent: ARMOR-SERVER)",
      ],
      [
        "Stack",
        "Swift 5.9+ / SwiftUI, iOS 16+",
      ],
      [
        "Tests",
        "{{fact:swift_tests:ARMOR-IOS-CONTROL}} (`swift test`)",
      ],
      [
        "Languages",
        "8 (1793 phrases per language, checked by `ios_lint.py`)",
      ],
      [
        "Runs on",
        "An iPhone with iOS 16+; the tests run on macOS or Linux",
      ],
      [
        "On real hardware",
        "Not run on an iPhone or an Apple Watch yet; the rules are tested on Linux and the app runs against a simulated server and watch",
      ],
      [
        "Simulation",
        "A simulated server (`SimulatedServer`) and a simulated watch (`SimulatedWatch`) let the app run end to end without hardware; scenario tests drive the real controller through them",
      ],
      [
        "License",
        "GPL-3.0-or-later",
      ],
    ],
    "status": {
      "software": "The rules of the app are a Swift package (`ArmorCore`) and the SwiftUI app is built for the simulator by the CI on macOS; it has not run on an iPhone.",
      "tests": "{{fact:swift_tests:ARMOR-IOS-CONTROL}} unit tests pass with `swift test` on macOS or Linux, and `tools/ios_lint.py` checks the structure, the eight language tables and the contract without a Mac; no test runs on a device.",
      "ui": "The SwiftUI screens are built for the simulator by the CI on macOS but have not been run on an iPhone.",
      "hardware": "It has not run on an iPhone or an Apple Watch; the app runs end to end against a simulated server and a simulated watch, cuts and failures included (evidence: simulator), and the test on a real iPhone and watch is still pending.",
      "security": "The lock of the phone, the session vault and the trust in the certificate are rules tested on Linux; Face ID, the Keychain and the certificate rules have not run on a device.",
      "integration": "Live camera and push through Firebase have not been tried; the server link and the parsing are tested against the shared contract.",
      "docs": "Eight languages and the changelog are up to date.",
    },
    "docs": [
      "[Client boundary](docs/CLIENT_BOUNDARY.md): what the client does and never does, and how to build it",
    ],
    "contributing_first": "Before a pull request run `swift test` and `python tools/ios_lint.py` and `python -I tools/armor_ci_validate.py`: it must pass. See [CONTRIBUTING.md](CONTRIBUTING.md) and the [code of conduct](CODE_OF_CONDUCT.md).",
    "languages_extra": "",
    "body": {
      "overview": r"""* **Sign in with the server's own login:** the addresses of the house (at home and away), user and password; the password creates an HttpOnly session and is never kept on the phone; with **Remember me** the user name alone is kept (in the Keychain of this phone, never backed up). A **viewer** role only looks: every button that changes something is off.
* **Two addresses:** the private one on the home Wi-Fi, the one for away (a dynamic DNS name or the VPN) on mobile data; if one does not answer the other is tried, and the message says what failed.
* **Lock with the phone:** Face ID, Touch ID or the passcode before arming, disarming, silencing a siren, unlocking and the other critical orders (on by default only with Face ID or Touch ID), and, if you turn it on, to open the app. Your administrator can require it, never lower what you chose; a phone with no passcode is never shut out and the locked screen always offers signing in with the password. Optionally (off by default, with a warning) the saved session is readable only while the phone is unlocked.
* **Arm and disarm** after a check of what would be left blind or noisy, with the PIN to disarm; **alarms** to confirm, with a badge; the **alarm panels** (arm away or at home, disarm, silence the siren) and the **history**; **devices** with On / Off and a confirmation for circuits and critical ones.
* **The detail of an alarm:** the same as the Android app: the button Details of an alarm opens a sheet with its severity, source, time and state and every fact it carries with its label in the language of the app (the table is the one of the contract, read in the core library); a fact the table does not know is shown as it comes.
* **Cameras** through the server (the app never has a camera password): a grid where only the pictures on screen run, a full view with a pad to move the camera and a snapshot, and a stream asked for again with growing waits when it drops.
* **Notices you choose:** silence everything or show it without sound; switch severities and kinds off (a critical alarm is never hidden, except by the switch that silences all); a sound file of your own for each severity and each kind, with a play button; and the voice that says the alarms (woman, man, age, style, speed, low-severity notices), with a test button. A camera with two lenses in one picture is shown as two windows. The notices show while the app is open too (a banner and the sound of the notice); what you chose about hiding or silencing a notice still comes first.
* **The assistant:** written commands (the keyboard's microphone dictates) and, only if you switch it on in the settings (off by default), a spoken order with its own button, with a confirmation bound to you for arming and disarming, behind the lock.
* **Trust in the certificate:** the key of the installation's certificate is remembered the first time or paired with the QR of Studio; if it changes the connection is refused and you are told.
* **Eight languages** (English, Spanish, German, French, Italian, Japanese, Chinese and Portuguese of Portugal), chosen in *More > Language* or following the phone, with a help for every screen.
* **Set up a field node over Bluetooth, and its pairing code:** More > Set up a node finds the nodes that advertise, signs in with a user of the node or creates its administrator with the set-up code, and sets its name, Wi-Fi, address, broker and Bluetooth mode; afterwards it looks for the node again and says whether it joined the network or why it did not. It shows the QR code of a node (its name and the address of the server, no secret) and scans one with the camera. It follows the Android app; the rules are tested, the radio and the camera were not tried on an iPhone.
* **The health of the nodes:** More > Node health (operators and administrators) shows what every node reports (uptime, why it restarted, memory, link, last error) and the warnings the server raised, the nodes that need a look first.
* **Control of the nodes (administrators):** More > Node control restarts, pauses, resumes, puts on standby, identifies, asks a diagnostic from or switches maintenance on and off for one node or for all of them; the risky ones ask for the name of the node typed again, and each node's line shows how far it went. Nothing erases settings or credentials or turns a node off.
* **The configurator of a node, inside the app:** More > Set up nodes opens the node's own web page (by its address on the home network, or through the server from anywhere), restricted to that node. Saving a file from the page (the export of the settings) is not ported yet. When the server serves node panels from an origin of their own, the app asks it for a one-use ticket and opens the panel there, confirming your identity if the server asks for it.
* **The devices that connect, and the radar plan:** *Alarms > Connections* lists the devices and apps the server has seen; *More > Radar* draws the site as Studio designed it, in 2D, with the people the radars follow (the 3D view of the Android app is not ported yet).
* **Presence and a picture in the notice (both off until you choose):** a switch lets the phone tell the server only the word *home* or *away* when it crosses the circle of the reminder on leaving (the place never leaves the phone; the server needs its option "Presence by person" on); another adds the still picture of a camera that stopped answering to its notice, asked of your own server and never through a push service.
* **Hiding the text of the notices (off until you choose):** a notice then only says there is a new one, also with the phone unlocked; the text and the picture are seen on opening the app. The voice of the alarms then says only that there is a new notice. For the pushes that arrive with the app closed a notification service extension does it, and it needs a signature with the app group. Not tried on an iPhone.
* **Update the machine from the phone (administrators):** More > Update the machine shows whether the server and the helper allow it (off by default: nothing is offered while the switch is off), lists the programs that can be updated, previews the installed and the published versions with a single-use plan and a countdown, and applies it after you type the project name, with your proof of identity and the administrator's one-time code; the steps and the log of the job are followed live and every refusal of the server is said in plain words.""",
      "role": r"""ARMOR-IOS-CONTROL is the iPhone's window on the same [ARMOR-SERVER](https://github.com/JuanenRac/ARMOR-SERVER) that [ARMOR-STUDIO](https://github.com/JuanenRac/ARMOR-STUDIO) and [ARMOR-ANDROID-CONTROL](https://github.com/JuanenRac/ARMOR-ANDROID-CONTROL) use: it reads and orders through it and nothing else, and it speaks the same contract as the Android app.

| Name | How | What for |
|---|---|---|
| ARMOR-SERVER | HTTP `/api/v1`, MJPEG | Everything the app reads and orders; the app talks to nothing else |
| ARMOR-ANDROID-CONTROL | same contract | `ios_lint.py` checks that the app calls only paths the Android client calls |
| ARMOR-STUDIO | QR | Pairs the key of the certificate of the installation |""",
      "architecture": r"""<p align="center">
  <img src="images/architecture.svg" alt="ARMOR-IOS-CONTROL architecture: who calls it, what it holds and what it depends on" width="100%">
</p>""",
      "security": r"""| Threat | Defence |
|---|---|
| The password on the phone | Never kept: *Remember me* keeps the user name only, in the Keychain of this phone, never backed up; the session is an HttpOnly cookie of the server |
| A critical order with the phone in other hands | Face ID, Touch ID or the passcode before arming, disarming, silencing a siren, unlocking and the other critical orders; the administrator can require it, never lower what you chose; a phone with no passcode is never shut out |
| A changed or forged certificate | The key of the installation's certificate is remembered the first time or paired with the QR of Studio; if it changes the connection is refused and you are told |
| The password sent in clear | Plain HTTP only for a private-network or loopback address (`NSAllowsLocalNetworking`); anything else needs https and the app refuses to send the password otherwise |
| A camera password on the phone | The cameras pass through the server: the app has no camera password and no RTSP address |
| A viewer changes something | The *viewer* role only looks: every button that changes something is off; the server checks it again |
| The assistant arms or disarms by mistake | Written commands (the keyboard's microphone dictates), or a spoken order only if you switch it on (off by default); arming and disarming need a confirmation bound to you, behind the lock of the phone |

Permission texts (Face ID, local network, Bluetooth, camera, microphone and location, "always" included) exist in all eight languages. Location is asked only for the reminder on leaving home; it does not leave the phone, except the word home or away when you turn on sharing your presence. Nothing here has run on an iPhone: Face ID, the Keychain and the certificate rules are untested on a device. Read [docs/CLIENT_BOUNDARY.md](docs/CLIENT_BOUNDARY.md) and [SECURITY.md](SECURITY.md).""",
      "interfaces": r"""It is a client: it calls 86 paths of ARMOR-SERVER (`tools/ios_lint.py` counts them and checks that the Android client calls them too), and cuts the MJPEG stream of the cameras with its own parser (`MjpegParser.swift`).

| Part | What it sets |
|---|---|
| Two addresses | The private one on the home Wi-Fi and the one for away (a dynamic DNS name or the VPN) on mobile data; if one does not answer the other is tried, and the message says what failed (`Reach.swift`, `Connector.swift`) |
| Cameras | A grid where only the pictures on screen run, a full view with a pad to move the camera and a snapshot, and a stream asked for again with growing waits when it drops |
| Push | Alarms reach a closed app only through push (`Push.swift`, Firebase), and only when the server has push on and the installation brings its own `GoogleService-Info.plist`; not tried |""",
      "configuration": r"""| Name | Value | What it sets |
|---|---|---|
| iOS | 16.0+ | Minimum version, set in `project.yml` |
| Xcode / Swift | 15+ / 5.9+ | To build the app / to run the tests |
| `MARKETING_VERSION`, `CURRENT_PROJECT_VERSION` | {{fact:version:ARMOR-IOS-CONTROL}}, 13 | The version of the app, from `project.yml` |
| `GoogleService-Info.plist` | for push | The installation's own file, never kept in the repository |
| `pins_strict_chain` | on | Also require that the chain of the server leads to the very certificate kept when it was paired (signed link by link); a pairing made before it was kept still works, with a notice. A switch in the certificate pairing panel turns it off |
| `scheme_memory` | on | Nothing is sent over plain http to a host that has answered over https; forgotten when the address is changed in the settings or the kept certificates are forgotten |

In the app: the two addresses, *Remember me*, the lock of the phone and the language (the eight languages or following the phone) in *More > Language*.""",
      "quickstart": r"""**Requirements:** a Mac with Xcode 15+ and iOS 16+ to build the app; Swift 5.9+ (macOS or Linux) for the tests; Python 3.11 for the checks.

```sh
swift test                  # {{fact:swift_tests:ARMOR-IOS-CONTROL}} tests of ArmorCore (macOS or Linux)
python tools/ios_lint.py    # structure, eight languages, contract (any system)
xcodegen generate           # then open ARMOR-IOS-CONTROL.xcodeproj in Xcode (on a Mac)
```

The Xcode project is made from `project.yml` with XcodeGen. Choose a signing team, add the app icon and, for push, the installation's `GoogleService-Info.plist` (never kept in the repository). See the [client boundary](docs/CLIENT_BOUNDARY.md).""",
      "testing": r"""```sh
swift test                  # macOS or Linux
python tools/ios_lint.py    # any system, no Mac needed
python -I tools/armor_ci_validate.py
```

| Test file | Tests | What it covers |
|---|---|---|
| `ControllerTests.swift` | 15 | The use cases of the controller |
| `ClientTests.swift` | 15 | The link to the server and its parsing |
| `LockTests.swift` | 12 | The lock of the phone |
| `ModelsTests.swift` | 12 | The models read from the server |
| `ReachTests.swift` | 11 | The choice between the two addresses |
| `SecurityTests.swift` | 8 | The session vault and the trust in the certificate |
| `EndpointTests.swift`, `MjpegTests.swift`, `TranslatorTests.swift` | 7 + 10 + 7 | The address parsing, the MJPEG cutting and the translator |
| `ResponseLimitTests.swift` | 2 | The longest answer the app takes from a server |
| `SimulationScenarioTests.swift` | 18 | The app run end to end against a simulated server and a simulated watch: sign-in, arming, alarms, an alarm confirmed on the watch, cuts and refusals |
| `OpenCameraTests.swift`, `TrustedPhoneTests.swift`, `AlarmBannerTests.swift` | 8 + 18 + 10 | The camera action of a notice, the trusted phone (its rules, with a fake server and a fake key) and the alarm window |
| `ElevationFormTests.swift`, `QrImageTests.swift` | 3 + 5 | The sheet of the new proof of identity and the pairing QR code drawn and read back as a picture (the 5 of the QR need a Mac) |
| `NodeBleTests.swift`, `NodeHealthTests.swift` | 17 + 5 | The Bluetooth channel of a node (framing, requests, set-up code, settings, SHA-256) and the health of the nodes |
| `SessionAndScreensTests.swift` | 14 | The screens claim nothing unread: status and permissions read one by one, late alarms still going on, move between the two addresses, watch queue, push buttons |
| `NodeControlTests.swift`, `ConnectionsTests.swift`, `NodePanelTests.swift`, `SiteDesignTests.swift` | 8 + 2 + 6 + 11 | The control of the nodes, the connections, the address of a node's panel and the radar plan |
| `PolicyTests.swift`, `AlarmCodesTests.swift`, `AlarmFactsTests.swift` | 6 + 4 + 7 | The alarm policy and the alarm codes |
| `SolarTests.swift`, `BatteryTests.swift`, `ElectricalTests.swift`, `ScreenPollingTests.swift`, `EquipmentClientTests.swift`, `AlarmRouteTests.swift`, `NetworkTests.swift`, `WeatherTests.swift`, `ServicesSecurityTests.swift` | 14 + 10 + 5 + 3 + 10 + 2 + 9 + 11 + 8 | Solar, batteries, electrical network and the client calls |

The {{fact:swift_tests:ARMOR-IOS-CONTROL}} tests run with fixtures of a real server. `tools/ios_lint.py` passes without a Mac: 133 Swift files, 1793 phrases in 8 languages, 86 server paths. No test runs on a device.""",
      "build": "The Xcode project is generated from `project.yml` with XcodeGen: choose a signing team, add the app icon to `App/Resources/Assets.xcassets/AppIcon.appiconset` and, for push, the installation's `GoogleService-Info.plist`. It has never been built in Xcode.",
      "troubleshooting": r"""| You see | Because | Do |
|---|---|---|
| The connection is refused and you are told | The key of the installation's certificate changed | Pair again with the QR of Studio if you changed it on purpose |
| Neither address answers | Wrong address, no network, or http to a place outside the home (refused: the password is not sent in clear) | Check both addresses; use https away from home |
| `wrong_pin`, `pin_locked`, `pin_not_set` | The server refuses the disarm PIN; the app shows the code in your language | Type the PIN again or wait for the lock to end; set it in Studio |""",
      "structure": structure("en", "ARMOR-IOS-CONTROL"),
      "roadmap": r"""**Known limits today**

* Nothing has run on an iPhone: the SwiftUI screens have not been built in Xcode; Face ID, the Keychain, the certificate rules, the live camera, the sounds of the notices, the voice and push through Firebase are untested.
* Only the rules (`ArmorCore`) are tested, and only on Linux.
* The app does not watch in the background: iOS does not let a closed app query the server.

**Next**

* Build the screens in Xcode and run the app on an iPhone against the CM5 test bench.
* Try Face ID, the Keychain, the certificate rules, the live camera and push.""",
    },
  },
  "es": {
    "tagline": "Cliente de operador para iPhone de ARMOR-SERVER: estado, armado, alarmas, centrales de alarma, cámaras y el asistente, en ocho idiomas",
    "honest": "las reglas de la app (enlace con el servidor, lectura de las respuestas, elección de dirección, bloqueo del teléfono, caja de la sesión, confianza en el certificado, política de alarmas, casos de uso, corte del MJPEG) son el paquete Swift `ArmorCore`, cubierto por {{fact:swift_tests:ARMOR-IOS-CONTROL}} pruebas unitarias que se ejecutan con `swift test` en macOS o Linux, y `tools/ios_lint.py` comprueba la estructura, las ocho tablas de idiomas y el contrato sin Mac. Lo que **no** está demostrado todavía: las pantallas SwiftUI y las partes que necesitan un iPhone (Face ID, llavero, reglas de certificado, cámara en vivo, push con Firebase) no se han compilado en Xcode ni ejecutado en un dispositivo. La app también funciona de punta a punta contra un servidor simulado y un reloj simulado, con cortes y fallos incluidos (evidencia: simulador).",
    "glance": [
      [
        "Función",
        "Cliente de operador para iPhone de ARMOR-SERVER (familia: Clients, padre: ARMOR-SERVER)",
      ],
      [
        "Tecnología",
        "Swift 5.9+ / SwiftUI, iOS 16+",
      ],
      [
        "Pruebas",
        "{{fact:swift_tests:ARMOR-IOS-CONTROL}} (`swift test`)",
      ],
      [
        "Idiomas",
        "8 (1793 frases por idioma, comprobadas por `ios_lint.py`)",
      ],
      [
        "Funciona en",
        "Un iPhone con iOS 16+; las pruebas corren en macOS o Linux",
      ],
      [
        "En hardware real",
        "Aún no se ha ejecutado en un iPhone ni en un Apple Watch; las reglas se prueban en Linux y la app funciona contra un servidor y un reloj simulados",
      ],
      [
        "Simulación",
        "Un servidor simulado (`SimulatedServer`) y un reloj simulado (`SimulatedWatch`) permiten ejecutar la app de punta a punta sin hardware; los tests de escenarios usan el controlador real",
      ],
      [
        "Licencia",
        "GPL-3.0-or-later",
      ],
    ],
    "status": {
      "software": "Las reglas de la app son un paquete Swift (`ArmorCore`) y la app SwiftUI se compila para el simulador en la CI de macOS; no ha funcionado en un iPhone.",
      "tests": "Pasan {{fact:swift_tests:ARMOR-IOS-CONTROL}} pruebas unitarias con `swift test` en macOS o Linux, y `tools/ios_lint.py` comprueba la estructura, las tablas de los ocho idiomas y el contrato sin un Mac; ninguna prueba se ejecuta en un dispositivo.",
      "ui": "Las pantallas SwiftUI se compilan para el simulador en la CI de macOS pero no se han ejecutado en un iPhone.",
      "hardware": "No ha funcionado en un iPhone ni en un Apple Watch; la app funciona de punta a punta contra un servidor simulado y un reloj simulado, con cortes y fallos incluidos (evidencia: simulador), y la prueba en un iPhone y un reloj reales sigue pendiente.",
      "security": "El bloqueo del teléfono, la caja de la sesión y la confianza en el certificado son reglas probadas en Linux; Face ID, el llavero y las reglas del certificado no se han ejecutado en un dispositivo.",
      "integration": "La cámara en vivo y el push mediante Firebase no se han probado; el enlace con el servidor y el análisis se prueban contra el contrato compartido.",
      "docs": "Ocho idiomas y el historial de cambios están al día.",
    },
    "docs": [
      "[Límites del cliente](docs/CLIENT_BOUNDARY.md): qué hace y qué nunca hace el cliente, y cómo compilarlo",
    ],
    "contributing_first": "Antes de un pull request ejecuta `swift test` and `python tools/ios_lint.py` and `python -I tools/armor_ci_validate.py`: debe pasar. Consulta [CONTRIBUTING.md](CONTRIBUTING.md) y el [código de conducta](CODE_OF_CONDUCT.md).",
    "languages_extra": "",
    "body": {
      "overview": r"""* **Inicia sesión con el acceso del propio servidor:** las direcciones de la casa (en casa y fuera), usuario y contraseña; la contraseña crea una sesión HttpOnly y el teléfono nunca la guarda; con **Recordarme** solo se guarda el nombre de usuario (en el llavero de este teléfono, sin copia de seguridad). El rol **viewer** solo mira: todo botón que cambia algo queda apagado.
* **Dos direcciones:** la privada en la wifi de casa y la de fuera (un nombre DNS dinámico o la VPN) con datos móviles; si una no responde se prueba la otra y el mensaje dice qué falla.
* **Bloqueo con el teléfono:** Face ID, Touch ID o el código antes de armar, desarmar, silenciar una sirena, desbloquear y las demás órdenes críticas (activado por defecto solo con Face ID o Touch ID) y, si lo activas, para abrir la app. Tu administrador puede exigirlo, nunca bajar lo que elegiste; un teléfono sin código nunca se queda fuera y la pantalla de bloqueo siempre ofrece entrar con la contraseña. Opcionalmente (desactivado, con aviso) la sesión guardada solo se lee con el teléfono desbloqueado.
* **Armar y desarmar** tras comprobar lo que quedaría ciego o ruidoso, con el PIN para desarmar; **alarmas** que confirmar, con contador; las **centrales de alarma** (armar fuera o en casa, desarmar, silenciar la sirena) y el **historial**; **dispositivos** con Encender / Apagar y confirmación para circuitos y críticos.
* **El detalle de una alarma:** igual que la app de Android: el botón Detalles de una alarma abre una hoja con su gravedad, origen, hora y estado y todos los hechos que trae con su etiqueta en el idioma de la app (la tabla es la del contrato, leída en la biblioteca del núcleo); un hecho que la tabla no conoce se muestra tal como llega.
* **Cámaras** a través del servidor (la app nunca tiene la contraseña de la cámara): una cuadrícula donde solo corren las imágenes visibles, una vista completa con cruceta para mover la cámara y foto, y un flujo que se pide de nuevo con esperas crecientes si se corta.
* **Avisos a tu medida:** silenciar todo o mostrarlo sin sonido; apagar gravedades y tipos (una alarma crítica nunca se oculta, salvo con el interruptor que silencia todo); un archivo de sonido propio para cada gravedad y cada tipo, con botón de reproducir; y la voz que dice las alarmas (mujer, hombre, edad, estilo, velocidad, avisos de gravedad baja), con botón de prueba. Una cámara con dos objetivos en una imagen se muestra como dos ventanas. Los avisos también se muestran con la app abierta (un banner y el sonido del aviso); lo que elegiste sobre ocultar o silenciar un aviso sigue mandando.
* **El asistente:** órdenes escritas (el micrófono del teclado dicta) y, solo si lo activas en los ajustes (apagada por defecto), una orden hablada con su propio botón, con una confirmación ligada a ti para armar y desarmar, detrás del bloqueo.
* **Confianza en el certificado:** la clave del certificado de la instalación se recuerda la primera vez o se empareja con el QR de Studio; si cambia, la conexión se rechaza y se te avisa.
* **Ocho idiomas** (inglés, español, alemán, francés, italiano, japonés, chino y portugués de Portugal), a elegir en *Más > Idioma* o siguiendo al teléfono, con ayuda para cada pantalla.
* **Configurar un nodo por Bluetooth y su código de emparejamiento:** Más > Configurar un nodo busca los nodos que se anuncian, entra con un usuario del nodo o crea su administrador con el código de configuración, y ajusta su nombre, Wi-Fi, dirección, broker y modo de Bluetooth; después vuelve a buscar el nodo y dice si se unió a la red o por qué no. Muestra el código QR de un nodo (su nombre y la dirección del servidor, sin secretos) y lee uno con la cámara. Sigue a la app de Android; las reglas están probadas, la radio y la cámara no se han probado en un iPhone.
* **La salud de los nodos:** Más > Salud de los nodos (operadores y administradores) muestra lo que informa cada nodo (tiempo encendido, por qué se reinició, memoria, enlace, último error) y los avisos que levantó el servidor, con los nodos que conviene mirar primero.
* **Control de nodos (administradores):** Más > Control de nodos reinicia, pausa, reanuda, pone en espera, identifica, pide un diagnóstico o activa y termina el mantenimiento de un nodo o de todos; las órdenes delicadas piden escribir otra vez el nombre del nodo, y la línea de cada nodo muestra hasta dónde llegó. Nada borra ajustes ni credenciales ni apaga un nodo.
* **El configurador de un nodo, dentro de la app:** Más > Configurar nodos abre la página propia del nodo (por su dirección en la red de casa, o a través del servidor desde cualquier sitio), limitada a ese nodo. Guardar un archivo desde la página (la exportación de los ajustes) aún no está portado. Cuando el servidor sirve los paneles de los nodos desde un origen propio, la app le pide un billete de un solo uso y abre el panel allí, confirmando tu identidad si el servidor lo pide.
* **Los dispositivos que se conectan y el plano del radar:** *Alarmas > Conexiones* lista los dispositivos y apps que el servidor ha visto; *Más > Radar* dibuja el sitio como lo diseñó Studio, en 2D, con las personas que siguen los radares (la vista 3D de la app de Android aún no está portada).
* **Presencia y foto en el aviso (ambos apagados hasta que los actives):** un interruptor deja que el móvil diga al servidor solo la palabra *en casa* o *fuera* al cruzar el círculo del recordatorio al salir (el lugar nunca sale del móvil; el servidor necesita activar su opción «Presencia por persona»); otro añade al aviso de una cámara que dejó de responder su foto, pedida a tu propio servidor y nunca a través de un servicio de push.
* **Ocultar el texto de los avisos (apagado hasta que lo actives):** el aviso solo dice que hay uno nuevo, también con el móvil desbloqueado; el texto y la foto se ven al abrir la app. La voz de las alarmas dice entonces solo que hay un aviso nuevo. Para los push que llegan con la app cerrada lo hace una extensión de servicio de notificaciones, que necesita una firma con el grupo de apps. Sin probar en un iPhone.
* **Actualizar el equipo desde el móvil (administradores):** Más > Actualizar el equipo muestra si el servidor y el ayudante lo permiten (apagado por defecto: con el interruptor apagado no ofrece nada), lista los programas que se pueden actualizar, enseña una vista previa con la versión instalada y la publicada y un plan de un solo uso con cuenta atrás, y lo aplica tras teclear el nombre del proyecto, con tu prueba de identidad y el código de un solo uso del administrador; los pasos y el registro del trabajo se siguen en vivo y cada rechazo del servidor se dice con palabras claras.""",
      "role": r"""ARMOR-IOS-CONTROL es la ventana del iPhone al mismo [ARMOR-SERVER](https://github.com/JuanenRac/ARMOR-SERVER) que usan [ARMOR-STUDIO](https://github.com/JuanenRac/ARMOR-STUDIO) y [ARMOR-ANDROID-CONTROL](https://github.com/JuanenRac/ARMOR-ANDROID-CONTROL): lee y ordena a través de él y nada más, y habla el mismo contrato que la app de Android.

| Nombre | Cómo | Para qué |
|---|---|---|
| ARMOR-SERVER | HTTP `/api/v1`, MJPEG | Todo lo que la app lee y ordena; no habla con nada más |
| ARMOR-ANDROID-CONTROL | mismo contrato | `ios_lint.py` comprueba que la app solo llama a rutas que llama el cliente Android |
| ARMOR-STUDIO | QR | Empareja la clave del certificado de la instalación |""",
      "architecture": r"""<p align="center">
  <img src="images/architecture.svg" alt="Arquitectura de ARMOR-IOS-CONTROL: quién lo llama, qué contiene y de qué depende" width="100%">
</p>""",
      "security": r"""| Amenaza | Defensa |
|---|---|
| La contraseña en el teléfono | Nunca se guarda: *Recordarme* guarda solo el nombre de usuario, en el Keychain de este teléfono, sin copias de seguridad; la sesión es una cookie HttpOnly del servidor |
| Una orden crítica con el teléfono en otras manos | Face ID, Touch ID o el código antes de armar, desarmar, silenciar una sirena, desbloquear y otras órdenes críticas; el administrador puede exigirlo, nunca bajar lo que elegiste; un teléfono sin código nunca se queda fuera |
| Un certificado cambiado o falsificado | Se recuerda la clave del certificado de la instalación la primera vez o se empareja con el QR de Studio; si cambia se rechaza la conexión y se te avisa |
| La contraseña enviada en claro | HTTP plano solo para una dirección de red privada o loopback (`NSAllowsLocalNetworking`); lo demás exige https y la app se niega a enviar la contraseña de otro modo |
| Una contraseña de cámara en el teléfono | Las cámaras pasan por el servidor: la app no tiene contraseña de cámara ni dirección RTSP |
| Un visor cambia algo | El rol *visor* solo mira: todos los botones que cambian algo están apagados; el servidor lo vuelve a comprobar |
| El asistente arma o desarma por error | Órdenes escritas (el micrófono del teclado dicta) u orden hablada solo si la activas (apagada por defecto); armar y desarmar exigen una confirmación atada a ti, tras el bloqueo del teléfono |

Los textos de permisos (Face ID, red local, Bluetooth, cámara, micrófono y ubicación, también «siempre») existen en los ocho idiomas. La ubicación solo se pide para el recordatorio al salir de casa; no sale del teléfono, salvo la palabra en casa o fuera si activas compartir tu presencia. Nada de esto ha corrido en un iPhone: Face ID, el Keychain y las reglas de certificado no se han probado en un dispositivo. Lee [docs/CLIENT_BOUNDARY.md](docs/CLIENT_BOUNDARY.md) y [SECURITY.md](SECURITY.md).""",
      "interfaces": r"""Es un cliente: llama a 86 rutas de ARMOR-SERVER (`tools/ios_lint.py` las cuenta y comprueba que el cliente Android también las llama) y corta el flujo MJPEG de las cámaras con su propio intérprete (`MjpegParser.swift`).

| Parte | Qué define |
|---|---|
| Dos direcciones | La privada en el Wi-Fi de casa y la de fuera (un nombre DNS dinámico o la VPN) con datos móviles; si una no responde se prueba la otra y el mensaje dice qué falló (`Reach.swift`, `Connector.swift`) |
| Cámaras | Una rejilla donde solo corren las imágenes visibles, una vista completa con mando para mover la cámara y una instantánea, y un flujo que se pide de nuevo con esperas crecientes si se corta |
| Push | Las alarmas llegan a una app cerrada solo por push (`Push.swift`, Firebase) y solo si el servidor tiene push activado y la instalación aporta su propio `GoogleService-Info.plist`; sin probar |""",
      "configuration": r"""| Nombre | Valor | Qué define |
|---|---|---|
| iOS | 16.0+ | Versión mínima, definida en `project.yml` |
| Xcode / Swift | 15+ / 5.9+ | Para compilar la app / para ejecutar las pruebas |
| `MARKETING_VERSION`, `CURRENT_PROJECT_VERSION` | {{fact:version:ARMOR-IOS-CONTROL}}, 13 | La versión de la app, de `project.yml` |
| `GoogleService-Info.plist` | para push | El fichero propio de la instalación, nunca guardado en el repositorio |
| `pins_strict_chain` | on | Exigir además que la cadena del servidor lleve al mismo certificado guardado al emparejar (firmado eslabón a eslabón); un emparejamiento anterior a guardarlo sigue valiendo, con un aviso. Un interruptor del panel de emparejamiento de certificados lo apaga |
| `scheme_memory` | activado | A un equipo que ya respondió por https no se le envía nada por http sin cifrar; se olvida al cambiar la dirección en los ajustes u olvidar los certificados guardados |

En la app: las dos direcciones, *Recordarme*, el bloqueo del teléfono y el idioma (los ocho o seguir al teléfono) en *Más > Idioma*.""",
      "quickstart": r"""**Requisitos:** un Mac con Xcode 15+ e iOS 16+ para compilar la app; Swift 5.9+ (macOS o Linux) para las pruebas; Python 3.11 para las comprobaciones.

```sh
swift test                  # {{fact:swift_tests:ARMOR-IOS-CONTROL}} tests of ArmorCore (macOS or Linux)
python tools/ios_lint.py    # structure, eight languages, contract (any system)
xcodegen generate           # then open ARMOR-IOS-CONTROL.xcodeproj in Xcode (on a Mac)
```

El proyecto de Xcode se genera desde `project.yml` con XcodeGen. Elige un equipo de firma, añade el icono de la app y, para el push, el `GoogleService-Info.plist` de la instalación (nunca se guarda en el repositorio). Consulta el [límite del cliente](docs/CLIENT_BOUNDARY.md).""",
      "testing": r"""```sh
swift test                  # macOS or Linux
python tools/ios_lint.py    # any system, no Mac needed
python -I tools/armor_ci_validate.py
```

| Fichero de pruebas | Pruebas | Qué cubre |
|---|---|---|
| `ControllerTests.swift` | 15 | Los casos de uso del controlador |
| `ClientTests.swift` | 15 | El enlace con el servidor y su interpretación |
| `LockTests.swift` | 12 | El bloqueo del teléfono |
| `ModelsTests.swift` | 12 | Los modelos leídos del servidor |
| `ReachTests.swift` | 11 | La elección entre las dos direcciones |
| `SecurityTests.swift` | 8 | El almacén de sesión y la confianza en el certificado |
| `EndpointTests.swift`, `MjpegTests.swift`, `TranslatorTests.swift` | 7 + 10 + 7 | La lectura de direcciones, el corte MJPEG y el traductor |
| `ResponseLimitTests.swift` | 2 | La respuesta más larga que la app acepta de un servidor |
| `SimulationScenarioTests.swift` | 18 | La app de punta a punta contra un servidor simulado y un reloj simulado: acceso, armado, alarmas, una alarma confirmada en el reloj, cortes y rechazos |
| `OpenCameraTests.swift`, `TrustedPhoneTests.swift`, `AlarmBannerTests.swift` | 8 + 18 + 10 | La acción de cámara de un aviso, el teléfono de confianza (sus reglas, con un servidor y una clave falsos) y la ventana de alarma |
| `ElevationFormTests.swift`, `QrImageTests.swift` | 3 + 5 | La hoja de la nueva prueba de identidad y el código QR de emparejamiento dibujado y leído como imagen (los 5 del QR necesitan un Mac) |
| `NodeBleTests.swift`, `NodeHealthTests.swift` | 17 + 5 | El canal Bluetooth de un nodo (tramas, peticiones, código de configuración, ajustes, SHA-256) y la salud de los nodos |
| `SessionAndScreensTests.swift` | 14 | Las pantallas no afirman nada sin leer: estado y permisos leídos uno a uno, alarmas tardías que siguen activas, cambio entre las dos direcciones, cola del reloj, botones de las notificaciones |
| `NodeControlTests.swift`, `ConnectionsTests.swift`, `NodePanelTests.swift`, `SiteDesignTests.swift` | 8 + 2 + 6 + 11 | El control de los nodos, las conexiones, la dirección del panel de un nodo y el plano del radar |
| `PolicyTests.swift`, `AlarmCodesTests.swift`, `AlarmFactsTests.swift` | 6 + 4 + 7 | La política de alarmas y los códigos de alarma |
| `SolarTests.swift`, `BatteryTests.swift`, `ElectricalTests.swift`, `ScreenPollingTests.swift`, `EquipmentClientTests.swift`, `AlarmRouteTests.swift`, `NetworkTests.swift`, `WeatherTests.swift`, `ServicesSecurityTests.swift` | 14 + 10 + 5 + 3 + 10 + 2 + 9 + 11 + 8 | Solar, baterías, red eléctrica y las llamadas del cliente |

Las {{fact:swift_tests:ARMOR-IOS-CONTROL}} pruebas usan datos de un servidor real. `tools/ios_lint.py` pasa sin Mac: 133 ficheros Swift, 1793 frases en 8 idiomas, 86 rutas del servidor. Ninguna prueba corre en un dispositivo.""",
      "build": "El proyecto de Xcode se genera desde `project.yml` con XcodeGen: elige un equipo de firma, añade el icono de la app a `App/Resources/Assets.xcassets/AppIcon.appiconset` y, para push, el `GoogleService-Info.plist` de la instalación. Nunca se ha compilado en Xcode.",
      "troubleshooting": r"""| Ves | Porque | Haz |
|---|---|---|
| Se rechaza la conexión y se te avisa | Cambió la clave del certificado de la instalación | Vuelve a emparejar con el QR de Studio si lo cambiaste a propósito |
| Ninguna de las dos direcciones responde | Dirección errónea, sin red, o http a un lugar fuera de casa (rechazado: la contraseña no se envía en claro) | Revisa las dos direcciones; usa https fuera de casa |
| `wrong_pin`, `pin_locked`, `pin_not_set` | El servidor rechaza el PIN de desarmado; la app muestra el código en tu idioma | Escribe el PIN de nuevo o espera a que acabe el bloqueo; defínelo en Studio |""",
      "structure": structure("es", "ARMOR-IOS-CONTROL"),
      "roadmap": r"""**Límites conocidos hoy**

* Nada ha corrido en un iPhone: las pantallas SwiftUI no se han compilado en Xcode; Face ID, el Keychain, las reglas de certificado, la cámara en vivo, los sonidos de los avisos, la voz y el push de Firebase están sin probar.
* Solo las reglas (`ArmorCore`) están probadas, y solo en Linux.
* La app no vigila en segundo plano: iOS no deja que una app cerrada consulte al servidor.

**Lo siguiente**

* Compilar las pantallas en Xcode y ejecutar la app en un iPhone contra el banco de pruebas CM5.
* Probar Face ID, el Keychain, las reglas de certificado, la cámara en vivo y el push.""",
    },
  },
  "de": {
    "tagline": "iPhone-Bedienclient für ARMOR-SERVER: Status, Scharfschaltung, Alarme, Alarmzentralen, Kameras und der Assistent, in acht Sprachen",
    "honest": "Die Regeln der App (Serververbindung, Auswertung der Antworten, Adressauswahl, Telefonsperre, Tresor der Sitzung, Vertrauen in das Zertifikat, Alarmrichtlinie, Anwendungsfälle, MJPEG-Zerlegung) sind das Swift-Paket `ArmorCore`, abgedeckt durch {{fact:swift_tests:ARMOR-IOS-CONTROL}} Unit-Tests, die mit `swift test` unter macOS oder Linux laufen; `tools/ios_lint.py` prüft Struktur, die acht Sprachtabellen und den Vertrag ohne Mac. **Noch nicht** belegt: Die SwiftUI-Bildschirme und die Teile, die ein iPhone brauchen (Face ID, Schlüsselbund, Zertifikatsregeln, Live-Kamera, Push über Firebase), wurden weder in Xcode gebaut noch auf einem Gerät ausgeführt. Die App läuft außerdem von Anfang bis Ende gegen einen simulierten Server und eine simulierte Uhr, einschließlich Unterbrechungen und Fehlern (Nachweis: Simulator).",
    "glance": [
      [
        "Rolle",
        "iPhone-Bedienclient für ARMOR-SERVER (Familie: Clients, übergeordnet: ARMOR-SERVER)",
      ],
      [
        "Technik",
        "Swift 5.9+ / SwiftUI, iOS 16+",
      ],
      [
        "Tests",
        "{{fact:swift_tests:ARMOR-IOS-CONTROL}} (`swift test`)",
      ],
      [
        "Sprachen",
        "8 (1793 Sätze je Sprache, von `ios_lint.py` geprüft)",
      ],
      [
        "Läuft auf",
        "Ein iPhone mit iOS 16+; die Tests laufen auf macOS oder Linux",
      ],
      [
        "Auf echter Hardware",
        "Noch nicht auf einem iPhone oder einer Apple Watch ausgeführt; die Regeln werden unter Linux getestet und die App läuft gegen einen simulierten Server und eine simulierte Uhr",
      ],
      [
        "Simulation",
        "Ein simulierter Server (`SimulatedServer`) und eine simulierte Uhr (`SimulatedWatch`) lassen die App ohne Hardware von Anfang bis Ende laufen; Szenariotests steuern den echten Controller",
      ],
      [
        "Lizenz",
        "GPL-3.0-or-later",
      ],
    ],
    "status": {
      "software": "Die Regeln der App sind ein Swift-Paket (`ArmorCore`), und die SwiftUI-App wird von der CI unter macOS für den Simulator gebaut; sie lief nicht auf einem iPhone.",
      "tests": "{{fact:swift_tests:ARMOR-IOS-CONTROL}} Unit-Tests bestehen mit `swift test` unter macOS oder Linux, und `tools/ios_lint.py` prüft Struktur, die Tabellen der acht Sprachen und den Vertrag ohne Mac; auf einem Gerät läuft kein Test.",
      "ui": "Die SwiftUI-Bildschirme werden von der CI unter macOS für den Simulator gebaut, wurden aber nicht auf einem iPhone ausgeführt.",
      "hardware": "Sie lief nicht auf einem iPhone oder einer Apple Watch; die App läuft von Anfang bis Ende gegen einen simulierten Server und eine simulierte Uhr, einschließlich Unterbrechungen und Fehlern (Nachweis: Simulator), die Prüfung auf einem echten iPhone und einer echten Uhr steht noch aus.",
      "security": "Die Sperre des Telefons, der Tresor der Sitzung und das Vertrauen ins Zertifikat sind unter Linux getestete Regeln; Face ID, der Schlüsselbund und die Zertifikatsregeln liefen nicht auf einem Gerät.",
      "integration": "Live-Kamera und Push über Firebase wurden nicht erprobt; die Serververbindung und das Parsen sind gegen den gemeinsamen Vertrag getestet.",
      "docs": "Acht Sprachen und das Änderungsprotokoll sind aktuell.",
    },
    "docs": [
      "[Client-Grenze](docs/CLIENT_BOUNDARY.md): was der Client tut und nie tut, und wie man ihn baut",
    ],
    "contributing_first": "Führe vor einem Pull Request `swift test` and `python tools/ios_lint.py` and `python -I tools/armor_ci_validate.py` aus: Es muss bestehen. Siehe [CONTRIBUTING.md](CONTRIBUTING.md) und den [Verhaltenskodex](CODE_OF_CONDUCT.md).",
    "languages_extra": "",
    "body": {
      "overview": r"""* **Anmeldung mit dem Login des Servers:** die Adressen des Hauses (zu Hause und unterwegs), Benutzer und Passwort; das Passwort erzeugt eine HttpOnly-Sitzung und wird nie auf dem Telefon gespeichert; mit **Angemeldet bleiben** wird nur der Benutzername gespeichert (im Schlüsselbund dieses Telefons, nie im Backup). Die Rolle **viewer** schaut nur: jede Schaltfläche, die etwas ändert, ist aus.
* **Zwei Adressen:** die private im Heim-WLAN, die für unterwegs (ein dynamischer DNS-Name oder das VPN) mit Mobilfunkdaten; antwortet eine nicht, wird die andere versucht, und die Meldung sagt, was fehlschlägt.
* **Sperre mit dem Telefon:** Face ID, Touch ID oder der Code vor Scharf- und Unscharfschalten, Sirene stummschalten, Entriegeln und den anderen kritischen Befehlen (standardmäßig nur mit Face ID oder Touch ID an) und, wenn du es einschaltest, zum Öffnen der App. Dein Administrator kann es verlangen, aber nie unter deine Wahl senken; ein Telefon ohne Code wird nie ausgesperrt, und der Sperrbildschirm bietet immer die Anmeldung mit dem Passwort an. Optional (aus, mit Warnung) ist die gespeicherte Sitzung nur bei entsperrtem Telefon lesbar.
* **Scharf- und Unscharfschalten** nach einer Prüfung dessen, was blind oder laut bliebe, mit der PIN zum Unscharfschalten; **Alarme** zum Bestätigen, mit Zähler; die **Alarmzentralen** (scharf abwesend oder zu Hause, unscharf, Sirene stumm) und der **Verlauf**; **Geräte** mit Ein / Aus und Bestätigung für Stromkreise und kritische Geräte.
* **Das Detail eines Alarms:** wie in der Android-App: die Schaltfläche Details eines Alarms öffnet ein Blatt mit Schweregrad, Quelle, Uhrzeit und Zustand sowie allen Fakten mit ihrer Bezeichnung in der Sprache der App (die Tabelle ist die des Vertrags, gelesen in der Kernbibliothek); ein Fakt, den die Tabelle nicht kennt, wird so angezeigt, wie er kommt.
* **Kameras** über den Server (die App hat nie das Kamerapasswort): ein Raster, in dem nur die sichtbaren Bilder laufen, eine Vollansicht mit Steuerkreuz zum Bewegen der Kamera und Foto, und ein Stream, der bei Abbruch mit wachsenden Wartezeiten neu angefordert wird.
* **Meldungen nach Wahl:** alles stummschalten oder ohne Ton anzeigen; Dringlichkeiten und Arten abschalten (ein kritischer Alarm wird nie ausgeblendet, außer mit dem Schalter, der alles stumm schaltet); eine eigene Tondatei für jede Dringlichkeit und jede Art mit Wiedergabetaste; und die Stimme, die die Alarme spricht (Frau, Mann, Alter, Stil, Tempo, Meldungen niedriger Dringlichkeit) mit Testtaste. Eine Kamera mit zwei Objektiven in einem Bild erscheint als zwei Fenster. Die Meldungen erscheinen auch bei geöffneter App (ein Banner und der Ton der Meldung); was du zum Ausblenden oder Stummschalten einer Meldung gewählt hast, gilt weiterhin zuerst.
* **Der Assistent:** geschriebene Befehle (das Mikrofon der Tastatur diktiert) und, nur wenn du es in den Einstellungen einschaltest (standardmäßig aus), ein gesprochener Befehl mit eigener Taste, mit einer an dich gebundenen Bestätigung für Scharf- und Unscharfschalten, hinter der Sperre.
* **Vertrauen in das Zertifikat:** Der Schlüssel des Zertifikats der Installation wird beim ersten Mal gemerkt oder mit dem QR-Code von Studio gekoppelt; ändert er sich, wird die Verbindung abgelehnt und du wirst informiert.
* **Acht Sprachen** (Englisch, Spanisch, Deutsch, Französisch, Italienisch, Japanisch, Chinesisch und Portugiesisch aus Portugal), wählbar unter *Mehr > Sprache* oder dem Telefon folgend, mit einer Hilfe zu jedem Bildschirm.
* **Einen Feldknoten über Bluetooth einrichten, und sein Kopplungscode:** Mehr > Einen Knoten einrichten findet die Knoten, die sich melden, meldet sich mit einem Benutzer des Knotens an oder legt seinen Administrator mit dem Einrichtungscode an und stellt Name, WLAN, Adresse, Broker und Bluetooth-Modus ein; danach sucht die App den Knoten erneut und sagt, ob er dem Netz beigetreten ist oder warum nicht. Sie zeigt den QR-Code eines Knotens (sein Name und die Serveradresse, kein Geheimnis) und liest einen mit der Kamera. Sie folgt der Android-App; die Regeln sind getestet, Funk und Kamera wurden nicht auf einem iPhone ausprobiert.
* **Der Zustand der Knoten:** Mehr > Zustand der Knoten (Bediener und Administratoren) zeigt, was jeder Knoten meldet (Laufzeit, Grund des Neustarts, Speicher, Verbindung, letzter Fehler), und die Warnungen des Servers, die Knoten mit Handlungsbedarf zuerst.
* **Steuerung der Knoten (Administratoren):** Mehr > Knotensteuerung startet neu, pausiert, setzt fort, schaltet in Bereitschaft, identifiziert, fordert eine Diagnose an oder schaltet die Wartung ein und aus, für einen Knoten oder alle; heikle Befehle verlangen, den Namen des Knotens erneut einzutippen, und die Zeile jedes Knotens zeigt, wie weit er gekommen ist. Nichts löscht Einstellungen oder Zugangsdaten oder schaltet einen Knoten aus.
* **Der Konfigurator eines Knotens in der App:** Mehr > Knoten einrichten öffnet die eigene Webseite des Knotens (über seine Adresse im Heimnetz oder über den Server von überall), beschränkt auf diesen Knoten. Das Speichern einer Datei von der Seite (der Export der Einstellungen) ist noch nicht übernommen. Liefert der Server die Knotenpanels von einem eigenen Ursprung aus, holt die App bei ihm ein Einmalticket und öffnet das Panel dort; verlangt der Server es, bestätigst du deine Identität.
* **Die verbundenen Geräte und der Radarplan:** *Alarme > Verbindungen* listet die Geräte und Apps, die der Server gesehen hat; *Mehr > Radar* zeichnet den Standort, wie Studio ihn entworfen hat, in 2D mit den Personen, denen die Radare folgen (die 3D-Ansicht der Android-App ist noch nicht übernommen).
* **Anwesenheit und ein Bild in der Meldung (beides aus, bis du es einschaltest):** Ein Schalter lässt das Telefon dem Server nur das Wort *zu Hause* oder *unterwegs* mitteilen, wenn es den Kreis der Erinnerung beim Verlassen überquert (der Ort verlässt das Telefon nie; der Server braucht seine Option „Anwesenheit pro Person“); ein weiterer fügt der Meldung einer Kamera, die nicht mehr antwortet, ihr Standbild hinzu, bei deinem eigenen Server angefragt und nie über einen Push-Dienst.
* **Text der Meldungen verbergen (aus, bis du es einschaltest):** Die Meldung sagt dann nur, dass es eine neue gibt, auch bei entsperrtem Telefon; Text und Bild sieht man beim Öffnen der App. Die Alarmstimme sagt dann nur, dass es eine neue Meldung gibt. Für Pushes bei geschlossener App übernimmt das eine Notification Service Extension, die eine Signatur mit der App-Gruppe braucht. Nicht auf einem iPhone erprobt.
* **Das Gerät vom Handy aus aktualisieren (Administratoren):** Mehr > Gerät aktualisieren zeigt, ob Server und Helfer es erlauben (standardmäßig aus: solange der Schalter aus ist, wird nichts angeboten), listet die aktualisierbaren Programme, zeigt eine Vorschau mit installierter und veröffentlichter Version samt einmaligem Plan mit Countdown und wendet ihn an, nachdem du den Projektnamen getippt hast, mit deinem Identitätsnachweis und dem Einmalcode des Administrators; die Schritte und das Protokoll des Auftrags werden live verfolgt, und jede Ablehnung des Servers wird in einfachen Worten gesagt.""",
      "role": r"""ARMOR-IOS-CONTROL ist das Fenster des iPhones zum selben [ARMOR-SERVER](https://github.com/JuanenRac/ARMOR-SERVER), den auch [ARMOR-STUDIO](https://github.com/JuanenRac/ARMOR-STUDIO) und [ARMOR-ANDROID-CONTROL](https://github.com/JuanenRac/ARMOR-ANDROID-CONTROL) nutzen: Es liest und befiehlt nur über ihn und spricht denselben Vertrag wie die Android-App.

| Name | Wie | Wozu |
|---|---|---|
| ARMOR-SERVER | HTTP `/api/v1`, MJPEG | Alles, was die App liest und anordnet; sie spricht mit nichts anderem |
| ARMOR-ANDROID-CONTROL | gleicher Vertrag | `ios_lint.py` prüft, dass die App nur Pfade aufruft, die auch der Android-Client aufruft |
| ARMOR-STUDIO | QR | Koppelt den Schlüssel des Zertifikats der Installation |""",
      "architecture": r"""<p align="center">
  <img src="images/architecture.svg" alt="Architektur von ARMOR-IOS-CONTROL: wer es aufruft, was es enthält und wovon es abhängt" width="100%">
</p>""",
      "security": r"""| Bedrohung | Abwehr |
|---|---|
| Das Passwort auf dem Telefon | Wird nie gespeichert: *Angemeldet bleiben* behält nur den Benutzernamen, im Keychain dieses Telefons und nie in Backups; die Sitzung ist ein HttpOnly-Cookie des Servers |
| Ein kritischer Befehl mit dem Telefon in fremden Händen | Face ID, Touch ID oder der Code vor Scharfschalten, Unscharfschalten, Sirene stummschalten, Entriegeln und den anderen kritischen Befehlen; der Administrator kann es verlangen, nie senken, was du gewählt hast; ein Telefon ohne Code wird nie ausgesperrt |
| Ein geändertes oder gefälschtes Zertifikat | Der Schlüssel des Installationszertifikats wird beim ersten Mal gemerkt oder mit dem QR von Studio gekoppelt; ändert er sich, wird die Verbindung verweigert und du wirst benachrichtigt |
| Das Passwort im Klartext gesendet | Klartext-HTTP nur für eine Adresse im privaten Netz oder Loopback (`NSAllowsLocalNetworking`); alles andere braucht https, sonst weigert sich die App, das Passwort zu senden |
| Ein Kamerapasswort auf dem Telefon | Die Kameras laufen über den Server: Die App hat kein Kamerapasswort und keine RTSP-Adresse |
| Ein Betrachter ändert etwas | Die Rolle *Betrachter* schaut nur: Jede Schaltfläche, die etwas ändert, ist aus; der Server prüft es erneut |
| Der Assistent schaltet versehentlich scharf oder unscharf | Geschriebene Befehle (das Mikrofon der Tastatur diktiert) oder ein gesprochener Befehl nur, wenn du ihn einschaltest (standardmäßig aus); Scharf- und Unscharfschalten brauchen eine an dich gebundene Bestätigung, hinter der Telefonsperre |

Die Berechtigungstexte (Face ID, lokales Netzwerk, Bluetooth, Kamera, Mikrofon und Standort, auch „immer") gibt es in allen acht Sprachen. Der Standort wird nur für die Erinnerung beim Verlassen des Hauses verlangt; er verlässt das Telefon nicht, außer dem Wort zu Hause oder unterwegs, wenn du das Teilen deiner Anwesenheit einschaltest. Nichts davon lief auf einem iPhone: Face ID, der Keychain und die Zertifikatsregeln sind nicht auf einem Gerät getestet. Lies [docs/CLIENT_BOUNDARY.md](docs/CLIENT_BOUNDARY.md) und [SECURITY.md](SECURITY.md).""",
      "interfaces": r"""Er ist ein Client: Er ruft 86 Pfade von ARMOR-SERVER auf (`tools/ios_lint.py` zählt sie und prüft, dass auch der Android-Client sie aufruft) und zerlegt den MJPEG-Strom der Kameras mit eigenem Parser (`MjpegParser.swift`).

| Teil | Was sie festlegt |
|---|---|
| Zwei Adressen | Die private im Heim-WLAN und die für unterwegs (ein dynamischer DNS-Name oder das VPN) im Mobilfunk; antwortet eine nicht, wird die andere versucht, und die Meldung sagt, was fehlschlug (`Reach.swift`, `Connector.swift`) |
| Kameras | Ein Raster, in dem nur die sichtbaren Bilder laufen, eine Vollansicht mit Steuerkreuz und Schnappschuss, und ein Strom, der bei Abbruch mit wachsenden Wartezeiten neu angefordert wird |
| Push | Alarme erreichen eine geschlossene App nur per Push (`Push.swift`, Firebase), und nur wenn der Server Push aktiviert hat und die Installation ihre eigene `GoogleService-Info.plist` mitbringt; nicht erprobt |""",
      "configuration": r"""| Name | Wert | Was sie festlegt |
|---|---|---|
| iOS | 16.0+ | Mindestversion, in `project.yml` festgelegt |
| Xcode / Swift | 15+ / 5.9+ | Zum Bauen der App / zum Ausführen der Tests |
| `MARKETING_VERSION`, `CURRENT_PROJECT_VERSION` | {{fact:version:ARMOR-IOS-CONTROL}}, 13 | Die Version der App, aus `project.yml` |
| `GoogleService-Info.plist` | für Push | Die eigene Datei der Installation, nie im Repository |
| `pins_strict_chain` | on | Zusätzlich verlangen, dass die Kette des Servers zu dem beim Koppeln gespeicherten Zertifikat führt (Glied für Glied signiert); eine Kopplung vor dem Speichern gilt weiter, mit Hinweis. Ein Schalter im Kopplungsbereich der Zertifikate schaltet es ab |
| `scheme_memory` | ein | An einen Rechner, der über https geantwortet hat, geht nichts über unverschlüsseltes http; vergessen, wenn die Adresse in den Einstellungen geändert oder die gespeicherten Zertifikate vergessen werden |

In der App: die zwei Adressen, *Angemeldet bleiben*, die Telefonsperre und die Sprache (die acht Sprachen oder dem Telefon folgen) unter *Mehr > Sprache*.""",
      "quickstart": r"""**Voraussetzungen:** ein Mac mit Xcode 15+ und iOS 16+ zum Bauen der App; Swift 5.9+ (macOS oder Linux) für die Tests; Python 3.11 für die Prüfungen.

```sh
swift test                  # {{fact:swift_tests:ARMOR-IOS-CONTROL}} tests of ArmorCore (macOS or Linux)
python tools/ios_lint.py    # structure, eight languages, contract (any system)
xcodegen generate           # then open ARMOR-IOS-CONTROL.xcodeproj in Xcode (on a Mac)
```

Das Xcode-Projekt wird aus `project.yml` mit XcodeGen erzeugt. Wähle ein Signierteam, füge das App-Symbol und für Push die `GoogleService-Info.plist` der Installation hinzu (nie im Repository). Siehe die [Client-Grenze](docs/CLIENT_BOUNDARY.md).""",
      "testing": r"""```sh
swift test                  # macOS or Linux
python tools/ios_lint.py    # any system, no Mac needed
python -I tools/armor_ci_validate.py
```

| Testdatei | Tests | Was sie abdeckt |
|---|---|---|
| `ControllerTests.swift` | 15 | Die Anwendungsfälle des Controllers |
| `ClientTests.swift` | 15 | Die Verbindung zum Server und ihre Auswertung |
| `LockTests.swift` | 12 | Die Telefonsperre |
| `ModelsTests.swift` | 12 | Die vom Server gelesenen Modelle |
| `ReachTests.swift` | 11 | Die Wahl zwischen den zwei Adressen |
| `SecurityTests.swift` | 8 | Der Sitzungstresor und das Zertifikatsvertrauen |
| `EndpointTests.swift`, `MjpegTests.swift`, `TranslatorTests.swift` | 7 + 10 + 7 | Die Adressauswertung, das MJPEG-Zerlegen und der Übersetzer |
| `ResponseLimitTests.swift` | 2 | Die längste Antwort, die die App von einem Server annimmt |
| `SimulationScenarioTests.swift` | 18 | Die App von Anfang bis Ende gegen einen simulierten Server und eine simulierte Uhr: Anmeldung, Scharfschalten, Alarme, ein auf der Uhr bestätigter Alarm, Unterbrechungen und Ablehnungen |
| `OpenCameraTests.swift`, `TrustedPhoneTests.swift`, `AlarmBannerTests.swift` | 8 + 18 + 10 | Die Kameraaktion einer Meldung, das vertrauenswürdige Telefon (seine Regeln, mit falschem Server und falschem Schlüssel) und das Alarmfenster |
| `ElevationFormTests.swift`, `QrImageTests.swift` | 3 + 5 | Das Blatt für den erneuten Identitätsnachweis und der Kopplungs-QR-Code, als Bild gezeichnet und gelesen (die 5 des QR brauchen einen Mac) |
| `NodeBleTests.swift`, `NodeHealthTests.swift` | 17 + 5 | Der Bluetooth-Kanal eines Knotens (Rahmen, Anfragen, Einrichtungscode, Einstellungen, SHA-256) und der Zustand der Knoten |
| `SessionAndScreensTests.swift` | 14 | Die Bildschirme behaupten nichts Ungelesenes: Zustand und Rechte einzeln, späte, noch laufende Alarme, Wechsel zwischen den zwei Adressen, Warteschlange der Uhr, Tasten der Push-Meldungen |
| `NodeControlTests.swift`, `ConnectionsTests.swift`, `NodePanelTests.swift`, `SiteDesignTests.swift` | 8 + 2 + 6 + 11 | Die Steuerung der Knoten, die Verbindungen, die Adresse der Seite eines Knotens und der Radarplan |
| `PolicyTests.swift`, `AlarmCodesTests.swift`, `AlarmFactsTests.swift` | 6 + 4 + 7 | Die Alarmrichtlinie und die Alarmcodes |
| `SolarTests.swift`, `BatteryTests.swift`, `ElectricalTests.swift`, `ScreenPollingTests.swift`, `EquipmentClientTests.swift`, `AlarmRouteTests.swift`, `NetworkTests.swift`, `WeatherTests.swift`, `ServicesSecurityTests.swift` | 14 + 10 + 5 + 3 + 10 + 2 + 9 + 11 + 8 | Solar, Batterien, Stromnetz und die Aufrufe des Clients |

Die {{fact:swift_tests:ARMOR-IOS-CONTROL}} Tests laufen mit Daten eines echten Servers. `tools/ios_lint.py` besteht ohne Mac: 133 Swift-Dateien, 1793 Sätze in 8 Sprachen, 86 Serverpfade. Kein Test läuft auf einem Gerät.""",
      "build": "Das Xcode-Projekt wird aus `project.yml` mit XcodeGen erzeugt: Wähle ein Signing-Team, füge das App-Symbol zu `App/Resources/Assets.xcassets/AppIcon.appiconset` hinzu und für Push die `GoogleService-Info.plist` der Installation. Es wurde nie in Xcode gebaut.",
      "troubleshooting": r"""| Du siehst | Weil | Tu das |
|---|---|---|
| Die Verbindung wird verweigert und du wirst benachrichtigt | Der Schlüssel des Installationszertifikats hat sich geändert | Koppele erneut mit dem QR von Studio, wenn du es absichtlich geändert hast |
| Keine der beiden Adressen antwortet | Falsche Adresse, kein Netz oder http zu einem Ziel außerhalb des Hauses (abgelehnt: das Passwort wird nicht im Klartext gesendet) | Prüfe beide Adressen; nutze unterwegs https |
| `wrong_pin`, `pin_locked`, `pin_not_set` | Der Server lehnt die Entschärfungs-PIN ab; die App zeigt den Code in deiner Sprache | Gib die PIN erneut ein oder warte das Ende der Sperre ab; lege sie in Studio fest |""",
      "structure": structure("de", "ARMOR-IOS-CONTROL"),
      "roadmap": r"""**Bekannte Grenzen heute**

* Nichts lief auf einem iPhone: Die SwiftUI-Bildschirme wurden nie in Xcode gebaut; Face ID, der Keychain, die Zertifikatsregeln, die Live-Kamera, die Töne der Meldungen, die Stimme und Push über Firebase sind ungetestet.
* Nur die Regeln (`ArmorCore`) sind getestet, und nur unter Linux.
* Die App überwacht nicht im Hintergrund: iOS lässt eine geschlossene App den Server nicht abfragen.

**Als Nächstes**

* Die Bildschirme in Xcode bauen und die App auf einem iPhone gegen den CM5-Prüfstand ausführen.
* Face ID, den Keychain, die Zertifikatsregeln, die Live-Kamera und Push ausprobieren.""",
    },
  },
  "fr": {
    "tagline": "Client opérateur iPhone d'ARMOR-SERVER : état, armement, alarmes, centrales d'alarme, caméras et assistant, en huit langues",
    "honest": "les règles de l'app (liaison au serveur, lecture des réponses, choix de l'adresse, verrou du téléphone, coffre de la session, confiance dans le certificat, politique d'alarmes, cas d'usage, découpage du MJPEG) forment le paquet Swift `ArmorCore`, couvert par {{fact:swift_tests:ARMOR-IOS-CONTROL}} tests unitaires qui s'exécutent avec `swift test` sous macOS ou Linux, et `tools/ios_lint.py` vérifie la structure, les huit tables de langues et le contrat sans Mac. Ce qui n'est **pas** encore prouvé : les écrans SwiftUI et les parties qui exigent un iPhone (Face ID, trousseau, règles de certificat, caméra en direct, push via Firebase) n'ont pas été compilés dans Xcode ni exécutés sur un appareil. L'app fonctionne aussi de bout en bout face à un serveur simulé et une montre simulée, coupures et pannes comprises (preuve : simulateur).",
    "glance": [
      [
        "Rôle",
        "Client opérateur iPhone pour ARMOR-SERVER (famille : Clients, parent : ARMOR-SERVER)",
      ],
      [
        "Technologie",
        "Swift 5.9+ / SwiftUI, iOS 16+",
      ],
      [
        "Tests",
        "{{fact:swift_tests:ARMOR-IOS-CONTROL}} (`swift test`)",
      ],
      [
        "Langues",
        "8 (1793 phrases par langue, vérifiées par `ios_lint.py`)",
      ],
      [
        "Fonctionne sur",
        "Un iPhone avec iOS 16+ ; les tests tournent sous macOS ou Linux",
      ],
      [
        "Sur matériel réel",
        "Pas encore exécuté sur un iPhone ni sur une Apple Watch ; les règles sont testées sous Linux et l'app fonctionne face à un serveur et une montre simulés",
      ],
      [
        "Simulation",
        "Un serveur simulé (`SimulatedServer`) et une montre simulée (`SimulatedWatch`) font fonctionner l'app de bout en bout sans matériel ; des tests de scénarios pilotent le vrai contrôleur",
      ],
      [
        "Licence",
        "GPL-3.0-or-later",
      ],
    ],
    "status": {
      "software": "Les règles de l'application forment un paquet Swift (`ArmorCore`) et l'app SwiftUI est compilée pour le simulateur par la CI sous macOS ; elle n'a pas tourné sur un iPhone.",
      "tests": "{{fact:swift_tests:ARMOR-IOS-CONTROL}} tests unitaires réussissent avec `swift test` sous macOS ou Linux, et `tools/ios_lint.py` vérifie la structure, les tables des huit langues et le contrat sans Mac ; aucun test ne tourne sur un appareil.",
      "ui": "Les écrans SwiftUI sont compilés pour le simulateur par la CI sous macOS mais n'ont pas été exécutés sur un iPhone.",
      "hardware": "Elle n'a pas tourné sur un iPhone ni sur une Apple Watch ; l'app fonctionne de bout en bout face à un serveur simulé et une montre simulée, coupures et pannes comprises (preuve : simulateur), et l'essai sur un vrai iPhone et une vraie montre reste à faire.",
      "security": "Le verrouillage du téléphone, le coffre de la session et la confiance dans le certificat sont des règles testées sous Linux ; Face ID, le trousseau et les règles du certificat n'ont pas tourné sur un appareil.",
      "integration": "La caméra en direct et le push via Firebase n'ont pas été essayés ; la liaison au serveur et l'analyse sont testées contre le contrat partagé.",
      "docs": "Huit langues et le journal des modifications sont à jour.",
    },
    "docs": [
      "[Limites du client](docs/CLIENT_BOUNDARY.md) : ce que le client fait et ne fait jamais, et comment le compiler",
    ],
    "contributing_first": "Avant une pull request, lance `swift test` and `python tools/ios_lint.py` and `python -I tools/armor_ci_validate.py` : il doit réussir. Voir [CONTRIBUTING.md](CONTRIBUTING.md) et le [code de conduite](CODE_OF_CONDUCT.md).",
    "languages_extra": "",
    "body": {
      "overview": r"""* **Connexion avec l'identifiant du serveur lui-même :** les adresses de la maison (à la maison et à l'extérieur), utilisateur et mot de passe ; le mot de passe crée une session HttpOnly et n'est jamais conservé sur le téléphone ; avec **Se souvenir de moi**, seul le nom d'utilisateur est conservé (dans le trousseau de ce téléphone, jamais sauvegardé). Le rôle **viewer** regarde seulement : tout bouton qui modifie quelque chose est désactivé.
* **Deux adresses :** la privée sur le Wi-Fi de la maison, celle de l'extérieur (un nom DNS dynamique ou le VPN) avec les données mobiles ; si l'une ne répond pas, l'autre est essayée et le message dit ce qui échoue.
* **Verrou du téléphone :** Face ID, Touch ID ou le code avant d'armer, de désarmer, de couper une sirène, de déverrouiller et les autres ordres critiques (activé par défaut seulement avec Face ID ou Touch ID) et, si tu l'actives, pour ouvrir l'app. Ton administrateur peut l'exiger, jamais baisser ce que tu as choisi ; un téléphone sans code n'est jamais bloqué et l'écran verrouillé propose toujours de se connecter avec le mot de passe. En option (désactivé, avec avertissement), la session enregistrée n'est lisible que téléphone déverrouillé.
* **Armer et désarmer** après vérification de ce qui resterait aveugle ou bruyant, avec le PIN pour désarmer ; **alarmes** à acquitter, avec compteur ; les **centrales d'alarme** (armer absent ou présent, désarmer, couper la sirène) et l'**historique** ; **appareils** avec Marche / Arrêt et confirmation pour les circuits et les appareils critiques.
* **Le détail d'une alarme :** comme l'app Android : le bouton Détails d'une alarme ouvre une feuille avec sa gravité, sa source, son heure et son état, et tous les faits qu'elle porte avec leur libellé dans la langue de l'app (la table est celle du contrat, lue dans la bibliothèque cœur) ; un fait que la table ne connaît pas est montré tel qu'il arrive.
* **Caméras** via le serveur (l'app n'a jamais le mot de passe de la caméra) : une grille où seules les images à l'écran tournent, une vue complète avec une croix pour déplacer la caméra et une photo, et un flux redemandé avec des attentes croissantes s'il se coupe.
* **Des avis à ta mesure :** tout mettre en sourdine ou l'afficher sans son ; désactiver des gravités et des types (une alarme critique n'est jamais masquée, sauf par l'interrupteur qui coupe tout) ; un fichier de son à toi pour chaque gravité et chaque type, avec un bouton de lecture ; et la voix qui dit les alarmes (femme, homme, âge, style, vitesse, avis de faible gravité), avec un bouton d'essai. Une caméra à deux objectifs dans une même image apparaît comme deux fenêtres. Les notices s'affichent aussi quand l'app est ouverte (une bannière et le son de la notice) ; ce que tu as choisi pour masquer ou couper une notice passe toujours en premier.
* **L'assistant :** commandes écrites (le micro du clavier dicte) et, seulement si tu l'actives dans les réglages (désactivée par défaut), un ordre parlé avec son propre bouton, avec une confirmation liée à toi pour armer et désarmer, derrière le verrou.
* **Confiance dans le certificat :** la clé du certificat de l'installation est retenue la première fois ou appairée avec le QR de Studio ; si elle change, la connexion est refusée et tu es prévenu.
* **Huit langues** (anglais, espagnol, allemand, français, italien, japonais, chinois et portugais du Portugal), choisies dans *Plus > Langue* ou suivant le téléphone, avec une aide pour chaque écran.
* **Configurer un nœud de terrain par Bluetooth, et son code d'appairage :** Plus > Configurer un nœud trouve les nœuds qui s'annoncent, se connecte avec un utilisateur du nœud ou crée son administrateur avec le code de configuration, et règle son nom, son Wi-Fi, son adresse, son broker et son mode Bluetooth ; ensuite il cherche de nouveau le nœud et dit s'il a rejoint le réseau ou pourquoi il ne l'a pas fait. Il affiche le code QR d'un nœud (son nom et l'adresse du serveur, sans secret) et en lit un avec la caméra. Il suit l'app Android ; les règles sont testées, la radio et la caméra n'ont pas été essayées sur un iPhone.
* **La santé des nœuds :** Plus > Santé des nœuds (opérateurs et administrateurs) montre ce que chaque nœud rapporte (durée de marche, cause du redémarrage, mémoire, liaison, dernière erreur) et les avertissements levés par le serveur, les nœuds à regarder en premier.
* **Contrôle des nœuds (administrateurs) :** Plus > Contrôle des nœuds redémarre, met en pause, reprend, met en veille, identifie, demande un diagnostic ou active et termine la maintenance d'un nœud ou de tous ; les ordres délicats demandent de retaper le nom du nœud, et la ligne de chaque nœud montre jusqu'où il est allé. Rien n'efface les réglages ou les identifiants ni n'éteint un nœud.
* **Le configurateur d'un nœud, dans l'app :** Plus > Configurer les nœuds ouvre la page propre du nœud (par son adresse sur le réseau de la maison, ou par le serveur depuis n'importe où), limitée à ce nœud. Enregistrer un fichier depuis la page (l'export des réglages) n'est pas encore porté. Quand le serveur sert les panneaux des nœuds depuis une origine à part, l'application lui demande un ticket à usage unique et y ouvre le panneau, en confirmant ton identité si le serveur l'exige.
* **Les appareils qui se connectent et le plan du radar :** *Alarmes > Connexions* liste les appareils et apps vus par le serveur ; *Plus > Radar* dessine le site tel que Studio l'a conçu, en 2D, avec les personnes suivies par les radars (la vue 3D de l'app Android n'est pas encore portée).
* **Présence et une photo dans l'avis (les deux désactivés jusqu'à ton choix) :** un interrupteur laisse le téléphone dire au serveur seulement le mot *à la maison* ou *absent* quand il franchit le cercle du rappel à la sortie (le lieu ne quitte jamais le téléphone ; le serveur doit avoir activé son option « Présence par personne ») ; un autre ajoute à l'avis d'une caméra qui ne répond plus sa photo, demandée à ton propre serveur et jamais via un service de push.
* **Masquer le texte des notifications (désactivé jusqu'à ton choix) :** la notification indique seulement qu'il y en a une nouvelle, même téléphone déverrouillé ; le texte et la photo se voient en ouvrant l'app. La voix des alarmes dit alors seulement qu'il y a une nouvelle notification. Pour les push reçus app fermée, une extension de service de notification s'en charge ; elle exige une signature avec le groupe d'apps. Non essayé sur un iPhone.
* **Mettre à jour la machine depuis le téléphone (administrateurs) :** Plus > Mettre à jour la machine montre si le serveur et l'assistant l'autorisent (désactivé par défaut : l'interrupteur éteint, rien n'est proposé), liste les programmes qui peuvent être mis à jour, présente un aperçu avec la version installée et la version publiée et un plan à usage unique avec compte à rebours, et l'applique une fois le nom du projet tapé, avec ta preuve d'identité et le code à usage unique de l'administrateur ; les étapes et le journal du travail se suivent en direct et chaque refus du serveur est dit en mots simples.""",
      "role": r"""ARMOR-IOS-CONTROL est la fenêtre de l'iPhone sur le même [ARMOR-SERVER](https://github.com/JuanenRac/ARMOR-SERVER) que celui d'[ARMOR-STUDIO](https://github.com/JuanenRac/ARMOR-STUDIO) et d'[ARMOR-ANDROID-CONTROL](https://github.com/JuanenRac/ARMOR-ANDROID-CONTROL) : il lit et ordonne par lui et rien d'autre, et parle le même contrat que l'app Android.

| Nom | Comment | À quoi ça sert |
|---|---|---|
| ARMOR-SERVER | HTTP `/api/v1`, MJPEG | Tout ce que l'app lit et commande ; elle ne parle à rien d'autre |
| ARMOR-ANDROID-CONTROL | même contrat | `ios_lint.py` vérifie que l'app n'appelle que des chemins appelés par le client Android |
| ARMOR-STUDIO | QR | Apparie la clé du certificat de l'installation |""",
      "architecture": r"""<p align="center">
  <img src="images/architecture.svg" alt="Architecture de ARMOR-IOS-CONTROL : qui l'appelle, ce qu'il contient et de quoi il dépend" width="100%">
</p>""",
      "security": r"""| Menace | Défense |
|---|---|
| Le mot de passe sur le téléphone | Jamais conservé : *Se souvenir de moi* ne garde que le nom d'utilisateur, dans le Keychain de ce téléphone, jamais sauvegardé ; la session est un cookie HttpOnly du serveur |
| Un ordre critique avec le téléphone en d'autres mains | Face ID, Touch ID ou le code avant d'armer, désarmer, couper une sirène, déverrouiller et les autres ordres critiques ; l'administrateur peut l'exiger, jamais abaisser ton choix ; un téléphone sans code n'est jamais exclu |
| Un certificat changé ou falsifié | La clé du certificat de l'installation est mémorisée la première fois ou appariée avec le QR de Studio ; si elle change, la connexion est refusée et tu es prévenu |
| Le mot de passe envoyé en clair | HTTP en clair seulement pour une adresse de réseau privé ou loopback (`NSAllowsLocalNetworking`) ; tout le reste exige https, sinon l'app refuse d'envoyer le mot de passe |
| Un mot de passe de caméra sur le téléphone | Les caméras passent par le serveur : l'app n'a ni mot de passe de caméra ni adresse RTSP |
| Un lecteur change quelque chose | Le rôle *lecteur* ne fait que regarder : tout bouton qui change quelque chose est désactivé ; le serveur revérifie |
| L'assistant arme ou désarme par erreur | Des ordres écrits (le micro du clavier dicte), ou un ordre parlé seulement si tu l'actives (désactivé par défaut) ; armer et désarmer exigent une confirmation liée à toi, derrière le verrouillage du téléphone |

Les textes d'autorisation (Face ID, réseau local, Bluetooth, caméra, microphone et position, « toujours » compris) existent dans les huit langues. La position n'est demandée que pour le rappel en quittant la maison ; elle ne quitte pas le téléphone, sauf le mot à la maison ou dehors si tu actives le partage de ta présence. Rien de tout cela n'a tourné sur un iPhone : Face ID, le Keychain et les règles de certificat ne sont pas testés sur un appareil. Lis [docs/CLIENT_BOUNDARY.md](docs/CLIENT_BOUNDARY.md) et [SECURITY.md](SECURITY.md).""",
      "interfaces": r"""C'est un client : il appelle 86 chemins d'ARMOR-SERVER (`tools/ios_lint.py` les compte et vérifie que le client Android les appelle aussi) et découpe le flux MJPEG des caméras avec son propre analyseur (`MjpegParser.swift`).

| Partie | Ce qu'elle règle |
|---|---|
| Deux adresses | La privée sur le Wi-Fi de la maison et celle pour l'extérieur (un nom DNS dynamique ou le VPN) en données mobiles ; si l'une ne répond pas, l'autre est essayée et le message dit ce qui a échoué (`Reach.swift`, `Connector.swift`) |
| Caméras | Une grille où seules les images à l'écran tournent, une vue complète avec une croix pour bouger la caméra et un instantané, et un flux redemandé avec des attentes croissantes en cas de coupure |
| Push | Les alarmes n'atteignent une app fermée que par push (`Push.swift`, Firebase), et seulement si le serveur a le push activé et que l'installation apporte son propre `GoogleService-Info.plist` ; non essayé |""",
      "configuration": r"""| Nom | Valeur | Ce qu'elle règle |
|---|---|---|
| iOS | 16.0+ | Version minimale, définie dans `project.yml` |
| Xcode / Swift | 15+ / 5.9+ | Pour compiler l'app / pour lancer les tests |
| `MARKETING_VERSION`, `CURRENT_PROJECT_VERSION` | {{fact:version:ARMOR-IOS-CONTROL}}, 13 | La version de l'app, de `project.yml` |
| `GoogleService-Info.plist` | pour le push | Le fichier propre à l'installation, jamais gardé dans le dépôt |
| `pins_strict_chain` | on | Exiger aussi que la chaîne du serveur mène au certificat gardé lors de l'appairage (signée maillon par maillon) ; un appairage antérieur reste valable, avec un avis. Un interrupteur du panneau d'appairage des certificats le désactive |
| `scheme_memory` | activé | Rien n'est envoyé en http non chiffré à un hôte qui a répondu en https ; oublié quand l'adresse change dans les réglages ou que les certificats gardés sont oubliés |

Dans l'app : les deux adresses, *Se souvenir de moi*, le verrouillage du téléphone et la langue (les huit langues ou suivre le téléphone) dans *Plus > Langue*.""",
      "quickstart": r"""**Prérequis:** un Mac avec Xcode 15+ et iOS 16+ pour compiler l'app ; Swift 5.9+ (macOS ou Linux) pour les tests ; Python 3.11 pour les contrôles.

```sh
swift test                  # {{fact:swift_tests:ARMOR-IOS-CONTROL}} tests of ArmorCore (macOS or Linux)
python tools/ios_lint.py    # structure, eight languages, contract (any system)
xcodegen generate           # then open ARMOR-IOS-CONTROL.xcodeproj in Xcode (on a Mac)
```

Le projet Xcode est généré depuis `project.yml` avec XcodeGen. Choisis une équipe de signature, ajoute l'icône de l'app et, pour le push, le `GoogleService-Info.plist` de l'installation (jamais conservé dans le dépôt). Voir la [frontière du client](docs/CLIENT_BOUNDARY.md).""",
      "testing": r"""```sh
swift test                  # macOS or Linux
python tools/ios_lint.py    # any system, no Mac needed
python -I tools/armor_ci_validate.py
```

| Fichier de tests | Tests | Ce qu'il couvre |
|---|---|---|
| `ControllerTests.swift` | 15 | Les cas d'usage du contrôleur |
| `ClientTests.swift` | 15 | Le lien avec le serveur et son analyse |
| `LockTests.swift` | 12 | Le verrouillage du téléphone |
| `ModelsTests.swift` | 12 | Les modèles lus depuis le serveur |
| `ReachTests.swift` | 11 | Le choix entre les deux adresses |
| `SecurityTests.swift` | 8 | Le coffre de session et la confiance dans le certificat |
| `EndpointTests.swift`, `MjpegTests.swift`, `TranslatorTests.swift` | 7 + 10 + 7 | L'analyse d'adresses, le découpage MJPEG et le traducteur |
| `ResponseLimitTests.swift` | 2 | La réponse la plus longue que l'app accepte d'un serveur |
| `SimulationScenarioTests.swift` | 18 | L'app de bout en bout face à un serveur simulé et une montre simulée : connexion, armement, alarmes, une alarme confirmée sur la montre, coupures et refus |
| `OpenCameraTests.swift`, `TrustedPhoneTests.swift`, `AlarmBannerTests.swift` | 8 + 18 + 10 | L'action caméra d'un avis, le téléphone de confiance (ses règles, avec un faux serveur et une fausse clé) et la fenêtre d'alarme |
| `ElevationFormTests.swift`, `QrImageTests.swift` | 3 + 5 | La feuille de la nouvelle preuve d'identité et le QR code d'appairage dessiné et relu comme image (les 5 du QR demandent un Mac) |
| `NodeBleTests.swift`, `NodeHealthTests.swift` | 17 + 5 | Le canal Bluetooth d'un nœud (trames, requêtes, code de configuration, réglages, SHA-256) et la santé des nœuds |
| `SessionAndScreensTests.swift` | 14 | Les écrans n'affirment rien de non lu : état et droits lus un par un, alarmes tardives toujours en cours, passage entre les deux adresses, file de la montre, boutons des notifications |
| `NodeControlTests.swift`, `ConnectionsTests.swift`, `NodePanelTests.swift`, `SiteDesignTests.swift` | 8 + 2 + 6 + 11 | Le contrôle des nœuds, les connexions, l'adresse de la page d'un nœud et le plan du radar |
| `PolicyTests.swift`, `AlarmCodesTests.swift`, `AlarmFactsTests.swift` | 6 + 4 + 7 | La politique d'alarme et les codes d'alarme |
| `SolarTests.swift`, `BatteryTests.swift`, `ElectricalTests.swift`, `ScreenPollingTests.swift`, `EquipmentClientTests.swift`, `AlarmRouteTests.swift`, `NetworkTests.swift`, `WeatherTests.swift`, `ServicesSecurityTests.swift` | 14 + 10 + 5 + 3 + 10 + 2 + 9 + 11 + 8 | Solaire, batteries, réseau électrique et appels du client |

Les {{fact:swift_tests:ARMOR-IOS-CONTROL}} tests utilisent des données d'un vrai serveur. `tools/ios_lint.py` réussit sans Mac : 133 fichiers Swift, 1793 phrases en 8 langues, 86 chemins du serveur. Aucun test ne tourne sur un appareil.""",
      "build": "Le projet Xcode est généré depuis `project.yml` avec XcodeGen : choisis une équipe de signature, ajoute l'icône de l'app à `App/Resources/Assets.xcassets/AppIcon.appiconset` et, pour le push, le `GoogleService-Info.plist` de l'installation. Il n'a jamais été compilé dans Xcode.",
      "troubleshooting": r"""| Tu vois | Parce que | Fais |
|---|---|---|
| La connexion est refusée et tu es prévenu | La clé du certificat de l'installation a changé | Apparie de nouveau avec le QR de Studio si tu l'as changé exprès |
| Aucune des deux adresses ne répond | Mauvaise adresse, pas de réseau, ou http vers un lieu hors de la maison (refusé : le mot de passe n'est pas envoyé en clair) | Vérifie les deux adresses ; utilise https hors de la maison |
| `wrong_pin`, `pin_locked`, `pin_not_set` | Le serveur refuse le PIN de désarmement ; l'app affiche le code dans ta langue | Saisis de nouveau le PIN ou attends la fin du blocage ; définis-le dans Studio |""",
      "structure": structure("fr", "ARMOR-IOS-CONTROL"),
      "roadmap": r"""**Limites connues aujourd'hui**

* Rien n'a tourné sur un iPhone : les écrans SwiftUI n'ont pas été compilés dans Xcode ; Face ID, le Keychain, les règles de certificat, la caméra en direct, les sons des avis, la voix et le push via Firebase ne sont pas testés.
* Seules les règles (`ArmorCore`) sont testées, et seulement sous Linux.
* L'app ne surveille pas en arrière-plan : iOS ne laisse pas une app fermée interroger le serveur.

**Ensuite**

* Compiler les écrans dans Xcode et lancer l'app sur un iPhone contre le banc d'essai CM5.
* Essayer Face ID, le Keychain, les règles de certificat, la caméra en direct et le push.""",
    },
  },
  "it": {
    "tagline": "Client operatore per iPhone di ARMOR-SERVER: stato, armamento, allarmi, centrali di allarme, telecamere e assistente, in otto lingue",
    "honest": "le regole dell'app (collegamento al server, lettura delle risposte, scelta dell'indirizzo, blocco del telefono, cassaforte della sessione, fiducia nel certificato, politica degli allarmi, casi d'uso, taglio dell'MJPEG) sono il pacchetto Swift `ArmorCore`, coperto da {{fact:swift_tests:ARMOR-IOS-CONTROL}} test unitari che girano con `swift test` su macOS o Linux, e `tools/ios_lint.py` controlla la struttura, le otto tabelle delle lingue e il contratto senza Mac. Ciò che **non** è ancora provato: le schermate SwiftUI e le parti che richiedono un iPhone (Face ID, portachiavi, regole del certificato, telecamera dal vivo, push con Firebase) non sono state compilate in Xcode né eseguite su un dispositivo. L'app funziona inoltre da un capo all'altro con un server simulato e un orologio simulato, tagli e guasti compresi (prova: simulatore).",
    "glance": [
      [
        "Ruolo",
        "Client operatore per iPhone di ARMOR-SERVER (famiglia: Clients, padre: ARMOR-SERVER)",
      ],
      [
        "Tecnologia",
        "Swift 5.9+ / SwiftUI, iOS 16+",
      ],
      [
        "Test",
        "{{fact:swift_tests:ARMOR-IOS-CONTROL}} (`swift test`)",
      ],
      [
        "Lingue",
        "8 (1793 frasi per lingua, verificate da `ios_lint.py`)",
      ],
      [
        "Gira su",
        "Un iPhone con iOS 16+; i test girano su macOS o Linux",
      ],
      [
        "Su hardware reale",
        "Non ancora eseguito su un iPhone né su un Apple Watch; le regole sono testate su Linux e l'app funziona con un server e un orologio simulati",
      ],
      [
        "Simulazione",
        "Un server simulato (`SimulatedServer`) e un orologio simulato (`SimulatedWatch`) fanno funzionare l'app da un capo all'altro senza hardware; i test di scenario guidano il controller reale",
      ],
      [
        "Licenza",
        "GPL-3.0-or-later",
      ],
    ],
    "status": {
      "software": "Le regole dell'app sono un pacchetto Swift (`ArmorCore`) e l'app SwiftUI è compilata per il simulatore dalla CI su macOS; non ha girato su un iPhone.",
      "tests": "Superano {{fact:swift_tests:ARMOR-IOS-CONTROL}} test unitari con `swift test` su macOS o Linux, e `tools/ios_lint.py` controlla la struttura, le tabelle delle otto lingue e il contratto senza un Mac; nessun test gira su un dispositivo.",
      "ui": "Le schermate SwiftUI sono compilate per il simulatore dalla CI su macOS ma non sono state eseguite su un iPhone.",
      "hardware": "Non ha girato su un iPhone né su un Apple Watch; l'app funziona da un capo all'altro con un server simulato e un orologio simulato, tagli e guasti compresi (prova: simulatore), e la prova su un iPhone e un orologio reali resta da fare.",
      "security": "Il blocco del telefono, il deposito della sessione e la fiducia nel certificato sono regole provate su Linux; Face ID, il portachiavi e le regole del certificato non sono stati eseguiti su un dispositivo.",
      "integration": "La telecamera dal vivo e il push tramite Firebase non sono stati provati; il collegamento al server e il parsing sono provati contro il contratto condiviso.",
      "docs": "Otto lingue e il registro delle modifiche sono aggiornati.",
    },
    "docs": [
      "[Confini del client](docs/CLIENT_BOUNDARY.md): cosa fa e non fa mai il client, e come compilarlo",
    ],
    "contributing_first": "Prima di una pull request esegui `swift test` and `python tools/ios_lint.py` and `python -I tools/armor_ci_validate.py`: deve passare. Vedi [CONTRIBUTING.md](CONTRIBUTING.md) e il [codice di condotta](CODE_OF_CONDUCT.md).",
    "languages_extra": "",
    "body": {
      "overview": r"""* **Accedi con il login del server stesso:** gli indirizzi di casa (in casa e fuori), utente e password; la password crea una sessione HttpOnly e non viene mai conservata sul telefono; con **Ricordami** viene conservato solo il nome utente (nel portachiavi di questo telefono, mai nel backup). Il ruolo **viewer** guarda soltanto: ogni pulsante che cambia qualcosa è spento.
* **Due indirizzi:** quello privato sul Wi-Fi di casa, quello per fuori (un nome DNS dinamico o la VPN) con i dati mobili; se uno non risponde si prova l'altro e il messaggio dice cosa non va.
* **Blocco con il telefono:** Face ID, Touch ID o il codice prima di armare, disarmare, silenziare una sirena, sbloccare e gli altri ordini critici (attivo di default solo con Face ID o Touch ID) e, se lo attivi, per aprire l'app. Il tuo amministratore può imporlo, mai abbassare ciò che hai scelto; un telefono senza codice non resta mai fuori e la schermata di blocco offre sempre di accedere con la password. Facoltativamente (disattivato, con avviso) la sessione salvata è leggibile solo con il telefono sbloccato.
* **Armare e disarmare** dopo il controllo di ciò che resterebbe cieco o rumoroso, con il PIN per disarmare; **allarmi** da confermare, con contatore; le **centrali di allarme** (armare fuori o in casa, disarmare, silenziare la sirena) e lo **storico**; **dispositivi** con Acceso / Spento e conferma per circuiti e critici.
* **Il dettaglio di un allarme:** come l'app Android: il pulsante Dettagli di un allarme apre un foglio con gravità, origine, ora e stato e tutti i fatti che porta con la loro etichetta nella lingua dell'app (la tabella è quella del contratto, letta nella libreria di base); un fatto che la tabella non conosce viene mostrato così com'è.
* **Telecamere** tramite il server (l'app non ha mai la password della telecamera): una griglia in cui girano solo le immagini visibili, una vista completa con croce direzionale per muovere la telecamera e foto, e un flusso richiesto di nuovo con attese crescenti se si interrompe.
* **Avvisi a tua scelta:** silenziare tutto o mostrarlo senza suono; disattivare gravità e tipi (un allarme critico non viene mai nascosto, salvo con l'interruttore che silenzia tutto); un file audio tuo per ogni gravità e ogni tipo, con pulsante di riproduzione; e la voce che dice gli allarmi (donna, uomo, età, stile, velocità, avvisi di bassa gravità), con pulsante di prova. Una telecamera con due obiettivi in un'unica immagine appare come due finestre. Gli avvisi compaiono anche con l'app aperta (un banner e il suono dell'avviso); quanto hai scelto per nascondere o silenziare un avviso viene comunque prima.
* **L'assistente:** comandi scritti (il microfono della tastiera detta) e, solo se lo attivi nelle impostazioni (spento per impostazione predefinita), un comando vocale con un suo pulsante, con una conferma legata a te per armare e disarmare, dietro il blocco.
* **Fiducia nel certificato:** la chiave del certificato dell'installazione viene ricordata la prima volta o associata con il QR di Studio; se cambia, la connessione viene rifiutata e ti viene detto.
* **Otto lingue** (inglese, spagnolo, tedesco, francese, italiano, giapponese, cinese e portoghese del Portogallo), scelte in *Altro > Lingua* o seguendo il telefono, con un aiuto per ogni schermata.
* **Configurare un nodo di campo via Bluetooth e il suo codice di abbinamento:** Altro > Configura un nodo trova i nodi che si annunciano, accede con un utente del nodo o crea il suo amministratore con il codice di configurazione e imposta nome, Wi-Fi, indirizzo, broker e modalità Bluetooth; poi cerca di nuovo il nodo e dice se è entrato nella rete o perché no. Mostra il codice QR di un nodo (il suo nome e l'indirizzo del server, senza segreti) e ne legge uno con la fotocamera. Segue l'app Android; le regole sono testate, la radio e la fotocamera non sono state provate su un iPhone.
* **La salute dei nodi:** Altro > Salute dei nodi (operatori e amministratori) mostra ciò che ogni nodo riferisce (tempo di attività, motivo del riavvio, memoria, collegamento, ultimo errore) e gli avvisi sollevati dal server, con i nodi da guardare per primi.
* **Controllo dei nodi (amministratori):** Altro > Controllo dei nodi riavvia, mette in pausa, riprende, mette in attesa, identifica, chiede una diagnosi o attiva e termina la manutenzione di un nodo o di tutti; gli ordini delicati chiedono di riscrivere il nome del nodo, e la riga di ogni nodo mostra fin dove è arrivato. Nulla cancella impostazioni o credenziali né spegne un nodo.
* **Il configuratore di un nodo, nell'app:** Altro > Configura i nodi apre la pagina propria del nodo (dal suo indirizzo nella rete di casa, o tramite il server da qualsiasi posto), limitata a quel nodo. Salvare un file dalla pagina (l'esportazione delle impostazioni) non è ancora portato. Quando il server serve i pannelli dei nodi da un'origine propria, l'app gli chiede un biglietto monouso e apre il pannello lì, confermando la tua identità se il server lo richiede.
* **I dispositivi che si collegano e la mappa del radar:** *Allarmi > Connessioni* elenca i dispositivi e le app visti dal server; *Altro > Radar* disegna il sito come l'ha progettato Studio, in 2D, con le persone seguite dai radar (la vista 3D dell'app Android non è ancora portata).
* **Presenza e una foto nell'avviso (entrambe spente finché non le scegli):** un interruttore lascia che il telefono dica al server solo la parola *in casa* o *fuori* quando attraversa il cerchio del promemoria all'uscita (il luogo non lascia mai il telefono; il server deve avere attiva l'opzione «Presenza per persona»); un altro aggiunge all'avviso di una telecamera che non risponde più la sua foto, richiesta al tuo server e mai tramite un servizio push.
* **Nascondere il testo degli avvisi (spento finché non lo scegli):** l'avviso dice solo che ce n'è uno nuovo, anche con il telefono sbloccato; testo e foto si vedono aprendo l'app. La voce degli allarmi dice allora solo che c'è un nuovo avviso. Per i push che arrivano ad app chiusa lo fa un'estensione di servizio delle notifiche, che richiede una firma con il gruppo di app. Non provato su un iPhone.
* **Aggiornare la macchina dal telefono (amministratori):** Altro > Aggiorna la macchina mostra se il server e l'assistente lo consentono (disattivato per impostazione predefinita: con l'interruttore spento non offre nulla), elenca i programmi aggiornabili, mostra un'anteprima con la versione installata e quella pubblicata e un piano monouso con conto alla rovescia, e lo applica dopo aver digitato il nome del progetto, con la tua prova d'identità e il codice monouso dell'amministratore; i passaggi e il registro del lavoro si seguono dal vivo e ogni rifiuto del server è detto in parole semplici.""",
      "role": r"""ARMOR-IOS-CONTROL è la finestra dell'iPhone sullo stesso [ARMOR-SERVER](https://github.com/JuanenRac/ARMOR-SERVER) che usano [ARMOR-STUDIO](https://github.com/JuanenRac/ARMOR-STUDIO) e [ARMOR-ANDROID-CONTROL](https://github.com/JuanenRac/ARMOR-ANDROID-CONTROL): legge e ordina attraverso di esso e nient'altro, e parla lo stesso contratto dell'app Android.

| Nome | Come | A cosa serve |
|---|---|---|
| ARMOR-SERVER | HTTP `/api/v1`, MJPEG | Tutto ciò che l'app legge e ordina; non parla con nient'altro |
| ARMOR-ANDROID-CONTROL | stesso contratto | `ios_lint.py` verifica che l'app chiami solo percorsi chiamati dal client Android |
| ARMOR-STUDIO | QR | Associa la chiave del certificato dell'installazione |""",
      "architecture": r"""<p align="center">
  <img src="images/architecture.svg" alt="Architettura di ARMOR-IOS-CONTROL: chi lo chiama, cosa contiene e da cosa dipende" width="100%">
</p>""",
      "security": r"""| Minaccia | Difesa |
|---|---|
| La password sul telefono | Mai salvata: *Ricordami* conserva solo il nome utente, nel Keychain di questo telefono e mai nei backup; la sessione è un cookie HttpOnly del server |
| Un ordine critico con il telefono in altre mani | Face ID, Touch ID o il codice prima di inserire, disinserire, silenziare una sirena, sbloccare e gli altri ordini critici; l'amministratore può imporlo, mai abbassare la tua scelta; un telefono senza codice non resta mai escluso |
| Un certificato cambiato o falsificato | La chiave del certificato dell'installazione viene ricordata la prima volta o associata con il QR di Studio; se cambia, la connessione è rifiutata e ne sei avvisato |
| La password inviata in chiaro | HTTP in chiaro solo per un indirizzo di rete privata o loopback (`NSAllowsLocalNetworking`); tutto il resto richiede https, altrimenti l'app rifiuta di inviare la password |
| Una password di telecamera sul telefono | Le telecamere passano dal server: l'app non ha password di telecamera né indirizzo RTSP |
| Un visualizzatore cambia qualcosa | Il ruolo *visualizzatore* guarda soltanto: ogni pulsante che cambia qualcosa è spento; il server lo ricontrolla |
| L'assistente inserisce o disinserisce per errore | Comandi scritti (il microfono della tastiera detta), o un comando vocale solo se lo attivi (spento per impostazione predefinita); inserire e disinserire richiedono una conferma legata a te, dietro il blocco del telefono |

I testi dei permessi (Face ID, rete locale, Bluetooth, fotocamera, microfono e posizione, anche "sempre") esistono in tutte e otto le lingue. La posizione è chiesta solo per il promemoria all'uscita di casa; non esce dal telefono, tranne la parola a casa o fuori se attivi la condivisione della presenza. Nulla di tutto ciò è girato su un iPhone: Face ID, il Keychain e le regole del certificato non sono testati su un dispositivo. Leggi [docs/CLIENT_BOUNDARY.md](docs/CLIENT_BOUNDARY.md) e [SECURITY.md](SECURITY.md).""",
      "interfaces": r"""È un client: chiama 86 percorsi di ARMOR-SERVER (`tools/ios_lint.py` li conta e verifica che li chiami anche il client Android) e taglia il flusso MJPEG delle telecamere con un parser proprio (`MjpegParser.swift`).

| Parte | Cosa imposta |
|---|---|
| Due indirizzi | Quella privata sul Wi-Fi di casa e quella per fuori (un nome DNS dinamico o la VPN) con i dati mobili; se una non risponde si prova l'altra e il messaggio dice cosa è fallito (`Reach.swift`, `Connector.swift`) |
| Telecamere | Una griglia dove girano solo le immagini a schermo, una vista completa con un pad per muovere la telecamera e un'istantanea, e un flusso richiesto di nuovo con attese crescenti se cade |
| Push | Gli allarmi raggiungono un'app chiusa solo via push (`Push.swift`, Firebase), e solo se il server ha il push attivo e l'installazione porta il proprio `GoogleService-Info.plist`; non provato |""",
      "configuration": r"""| Nome | Valore | Cosa imposta |
|---|---|---|
| iOS | 16.0+ | Versione minima, definita in `project.yml` |
| Xcode / Swift | 15+ / 5.9+ | Per compilare l'app / per eseguire i test |
| `MARKETING_VERSION`, `CURRENT_PROJECT_VERSION` | {{fact:version:ARMOR-IOS-CONTROL}}, 13 | La versione dell'app, da `project.yml` |
| `GoogleService-Info.plist` | per il push | Il file proprio dell'installazione, mai conservato nel repository |
| `pins_strict_chain` | on | Richiedere anche che la catena del server porti allo stesso certificato conservato all'abbinamento (firmato anello per anello); un abbinamento precedente resta valido, con un avviso. Un interruttore nel pannello di abbinamento dei certificati lo spegne |
| `scheme_memory` | attivo | A un host che ha risposto in https non si invia nulla in http non cifrato; si dimentica quando si cambia l'indirizzo nelle impostazioni o si dimenticano i certificati salvati |

Nell'app: i due indirizzi, *Ricordami*, il blocco del telefono e la lingua (le otto lingue o seguire il telefono) in *Altro > Lingua*.""",
      "quickstart": r"""**Requisiti:** un Mac con Xcode 15+ e iOS 16+ per compilare l'app; Swift 5.9+ (macOS o Linux) per i test; Python 3.11 per le verifiche.

```sh
swift test                  # {{fact:swift_tests:ARMOR-IOS-CONTROL}} tests of ArmorCore (macOS or Linux)
python tools/ios_lint.py    # structure, eight languages, contract (any system)
xcodegen generate           # then open ARMOR-IOS-CONTROL.xcodeproj in Xcode (on a Mac)
```

Il progetto Xcode si genera da `project.yml` con XcodeGen. Scegli un team di firma, aggiungi l'icona dell'app e, per il push, il `GoogleService-Info.plist` dell'installazione (mai conservato nel repository). Vedi il [confine del client](docs/CLIENT_BOUNDARY.md).""",
      "testing": r"""```sh
swift test                  # macOS or Linux
python tools/ios_lint.py    # any system, no Mac needed
python -I tools/armor_ci_validate.py
```

| File di test | Test | Cosa copre |
|---|---|---|
| `ControllerTests.swift` | 15 | I casi d'uso del controller |
| `ClientTests.swift` | 15 | Il collegamento al server e la sua interpretazione |
| `LockTests.swift` | 12 | Il blocco del telefono |
| `ModelsTests.swift` | 12 | I modelli letti dal server |
| `ReachTests.swift` | 11 | La scelta tra i due indirizzi |
| `SecurityTests.swift` | 8 | Il deposito della sessione e la fiducia nel certificato |
| `EndpointTests.swift`, `MjpegTests.swift`, `TranslatorTests.swift` | 7 + 10 + 7 | La lettura degli indirizzi, il taglio MJPEG e il traduttore |
| `ResponseLimitTests.swift` | 2 | La risposta più lunga che l'app accetta da un server |
| `SimulationScenarioTests.swift` | 18 | L'app da un capo all'altro con un server simulato e un orologio simulato: accesso, inserimento, allarmi, un allarme confermato sull'orologio, tagli e rifiuti |
| `OpenCameraTests.swift`, `TrustedPhoneTests.swift`, `AlarmBannerTests.swift` | 8 + 18 + 10 | L'azione telecamera di un avviso, il telefono fidato (le sue regole, con un server finto e una chiave finta) e la finestra d'allarme |
| `ElevationFormTests.swift`, `QrImageTests.swift` | 3 + 5 | Il foglio della nuova prova d'identità e il QR code di abbinamento disegnato e riletto come immagine (i 5 del QR richiedono un Mac) |
| `NodeBleTests.swift`, `NodeHealthTests.swift` | 17 + 5 | Il canale Bluetooth di un nodo (trame, richieste, codice di configurazione, impostazioni, SHA-256) e la salute dei nodi |
| `SessionAndScreensTests.swift` | 14 | Le schermate non affermano nulla di non letto: stato e permessi letti uno per uno, allarmi in ritardo ancora in corso, passaggio tra i due indirizzi, coda dell'orologio, pulsanti delle notifiche |
| `NodeControlTests.swift`, `ConnectionsTests.swift`, `NodePanelTests.swift`, `SiteDesignTests.swift` | 8 + 2 + 6 + 11 | Il controllo dei nodi, le connessioni, l'indirizzo della pagina di un nodo e la mappa del radar |
| `PolicyTests.swift`, `AlarmCodesTests.swift`, `AlarmFactsTests.swift` | 6 + 4 + 7 | La politica degli allarmi e i codici di allarme |
| `SolarTests.swift`, `BatteryTests.swift`, `ElectricalTests.swift`, `ScreenPollingTests.swift`, `EquipmentClientTests.swift`, `AlarmRouteTests.swift`, `NetworkTests.swift`, `WeatherTests.swift`, `ServicesSecurityTests.swift` | 14 + 10 + 5 + 3 + 10 + 2 + 9 + 11 + 8 | Solare, batterie, rete elettrica e chiamate del client |

I {{fact:swift_tests:ARMOR-IOS-CONTROL}} test usano dati di un server reale. `tools/ios_lint.py` passa senza Mac: 133 file Swift, 1793 frasi in 8 lingue, 86 percorsi del server. Nessun test gira su un dispositivo.""",
      "build": "Il progetto Xcode si genera da `project.yml` con XcodeGen: scegli un team di firma, aggiungi l'icona dell'app a `App/Resources/Assets.xcassets/AppIcon.appiconset` e, per il push, il `GoogleService-Info.plist` dell'installazione. Non è mai stato compilato in Xcode.",
      "troubleshooting": r"""| Vedi | Perché | Fai |
|---|---|---|
| La connessione è rifiutata e ne sei avvisato | La chiave del certificato dell'installazione è cambiata | Associa di nuovo con il QR di Studio se l'hai cambiato di proposito |
| Nessuno dei due indirizzi risponde | Indirizzo errato, nessuna rete, o http verso un luogo fuori casa (rifiutato: la password non si invia in chiaro) | Controlla i due indirizzi; usa https fuori casa |
| `wrong_pin`, `pin_locked`, `pin_not_set` | Il server rifiuta il PIN di disinserimento; l'app mostra il codice nella tua lingua | Digita di nuovo il PIN o attendi la fine del blocco; impostalo in Studio |""",
      "structure": structure("it", "ARMOR-IOS-CONTROL"),
      "roadmap": r"""**Limiti noti oggi**

* Nulla è girato su un iPhone: le schermate SwiftUI non sono state compilate in Xcode; Face ID, il Keychain, le regole del certificato, la telecamera dal vivo, i suoni degli avvisi, la voce e il push via Firebase non sono testati.
* Solo le regole (`ArmorCore`) sono testate, e solo su Linux.
* L'app non sorveglia in background: iOS non lascia che un'app chiusa interroghi il server.

**Prossimi passi**

* Compilare le schermate in Xcode e far girare l'app su un iPhone contro il banco di prova CM5.
* Provare Face ID, il Keychain, le regole del certificato, la telecamera dal vivo e il push.""",
    },
  },
  "ja": {
    "tagline": "ARMOR-SERVER の iPhone オペレータークライアント：状態、警戒、警報、警報盤、カメラ、アシスタント。8 言語対応",
    "honest": "アプリのルール（サーバー接続、応答の解析、アドレスの選択、端末ロック、セッションの保管庫、証明書の信頼、警報ポリシー、ユースケース、MJPEG の切り出し）は Swift パッケージ `ArmorCore` にあり、macOS または Linux で `swift test` により実行される {{fact:swift_tests:ARMOR-IOS-CONTROL}} 件の単体テストでカバーされています。`tools/ios_lint.py` は Mac なしで構造、8 言語の表、契約を検査します。**まだ**証明されていないもの：SwiftUI の画面と iPhone が必要な部分（Face ID、キーチェーン、証明書ルール、ライブカメラ、Firebase 経由のプッシュ）は、Xcode でのビルドも実機での実行もしていません。また、アプリは模擬サーバーと模擬ウォッチを相手に、切断や障害も含めて端から端まで動きます（証拠：シミュレーター）。",
    "glance": [
      [
        "役割",
        "ARMOR-SERVER 用の iPhone オペレーター向けクライアント（ファミリー：Clients、親：ARMOR-SERVER）",
      ],
      [
        "技術",
        "Swift 5.9+ / SwiftUI, iOS 16+",
      ],
      [
        "テスト",
        "{{fact:swift_tests:ARMOR-IOS-CONTROL}} (`swift test`)",
      ],
      [
        "言語",
        "8（言語ごとに 1793 フレーズ、`ios_lint.py` が検査）",
      ],
      [
        "動作環境",
        "iOS 16+ の iPhone。テストは macOS または Linux で実行",
      ],
      [
        "実機での確認",
        "iPhone や Apple Watch ではまだ実行していません。ルールは Linux でテスト済みで、アプリは模擬サーバーと模擬ウォッチを相手に動きます",
      ],
      [
        "シミュレーション",
        "模擬サーバー（`SimulatedServer`）と模擬ウォッチ（`SimulatedWatch`）により、ハードウェアなしでアプリを端から端まで動かせます。シナリオテストが実際のコントローラーを駆動します",
      ],
      [
        "ライセンス",
        "GPL-3.0-or-later",
      ],
    ],
    "status": {
      "software": "アプリの規則は Swift パッケージ（`ArmorCore`）で、SwiftUI アプリは macOS の CI でシミュレーター向けにビルドされますが、iPhone では動かしていません。",
      "tests": "{{fact:swift_tests:ARMOR-IOS-CONTROL}} 件のユニットテストが macOS または Linux の `swift test` で通り、`tools/ios_lint.py` が Mac なしで構造、8 言語の表、契約を確認します。実機で動くテストはありません。",
      "ui": "SwiftUI の画面は macOS の CI でシミュレーター向けにビルドされますが、iPhone での実行はしていません。",
      "hardware": "iPhone や Apple Watch 上ではまだ動かしていません。アプリは模擬サーバーと模擬ウォッチを相手に、切断や障害も含めて端から端まで動きます（証拠：シミュレーター）。実機の iPhone とウォッチでの試験は未実施です。",
      "security": "端末のロック、セッションの保管庫、証明書の信頼は Linux でテストした規則です。Face ID、キーチェーン、証明書の規則は実機では動かしていません。",
      "integration": "ライブカメラと Firebase 経由のプッシュは試していません。サーバーとの接続と解析は共有の契約に対してテストしています。",
      "docs": "8 言語と変更履歴は最新です。",
    },
    "docs": [
      "[クライアントの境界](docs/CLIENT_BOUNDARY.md)：クライアントがすることとしないこと、ビルド方法",
    ],
    "contributing_first": "Pull Request の前に `swift test` and `python tools/ios_lint.py` and `python -I tools/armor_ci_validate.py` を実行してください。通る必要があります。[CONTRIBUTING.md](CONTRIBUTING.md) と[行動規範](CODE_OF_CONDUCT.md)を参照してください。",
    "languages_extra": "",
    "body": {
      "overview": r"""* **サーバー自身のログインでサインイン：** 家のアドレス（自宅と外出先）、ユーザー名、パスワード。パスワードは HttpOnly セッションを作り、電話には保存されません。**記憶**にチェックするとユーザー名だけが保存されます（この iPhone のキーチェーン内、バックアップなし）。**viewer** ロールは閲覧のみで、変更するボタンはすべて無効です。
* **2 つのアドレス：** 自宅の Wi-Fi ではプライベートなアドレス、モバイルデータでは外出先用（ダイナミック DNS 名または VPN）。一方が応答しなければもう一方を試し、何が失敗したかを表示します。
* **端末ロック：** 警戒、解除、サイレンの消音、解錠などの重要な操作の前に Face ID、Touch ID またはパスコードを要求します（既定では Face ID / Touch ID がある場合のみオン）。オンにするとアプリを開くときにも要求します。管理者は必須にできますが、あなたの選択を下げることはできません。パスコードのない iPhone が締め出されることはなく、ロック画面には常にパスワードでのサインインがあります。任意（既定でオフ、警告付き）：保存したセッションは iPhone のロック解除中のみ読めます。
* **警戒と解除**：死角やノイズになる箇所を確認した上で行い、解除には PIN が必要です。確認すべき**警報**（バッジ付き）、**警報盤**（外出警戒・在宅警戒、解除、サイレン消音）と**履歴**、オン / オフできる**デバイス**（回路と重要機器は確認付き）。
* **アラームの詳細：** Android アプリと同じく、アラームの「詳細」ボタンで重大度、発生元、時刻、状態と、そのアラームが持つすべての事実がアプリの言語のラベル付きでシートに開きます（表は契約のもので、コアライブラリで読み込みます）。表に無い事実は届いたまま表示されます。
* **カメラ**はサーバー経由（アプリがカメラのパスワードを持つことはありません）：画面に見えている映像だけが動くグリッド、カメラを動かす十字キーと写真付きのフルビュー、途切れたときに待ち時間を延ばしながら再取得するストリーム。
* **通知を自分で選べます：** すべてを消音するか、音なしで表示します。重大度や種類ごとにオフにできます（重大なアラームは、すべてを消音するスイッチを除き、隠されません）。重大度ごと・種類ごとに自分の音声ファイルを選べ、再生ボタンで聞けます。アラームを読み上げる声（女性、男性、年齢、スタイル、速度、重大度の低い通知）も選べ、試し再生ボタンがあります。1枚の映像に2つのレンズがあるカメラは2つのウィンドウで表示されます。 通知はアプリを開いている間も表示されます（バナーと通知の音）。通知を隠す・消すために選んだ設定が引き続き優先されます。
* **アシスタント：** 文字コマンド（キーボードのマイクで音声入力可）と、設定で有効にした場合のみ（初期設定ではオフ）専用ボタンで話す音声コマンド。警戒と解除にはご本人に結び付いた確認が必要で、ロックの内側にあります。
* **証明書の信頼：** インストールの証明書の鍵を初回に記憶するか、Studio の QR コードでペアリングします。変更されると接続を拒否して通知します。
* **8 言語**（英語、スペイン語、ドイツ語、フランス語、イタリア語、日本語、中国語、ポルトガル（ポルトガル）語）を*その他 > 言語*で選択、または iPhone に従い、各画面にヘルプがあります。
* **フィールドノードの Bluetooth 設定とペアリングコード：** 「その他 > ノードを設定」は、広告しているノードを見つけ、ノードのユーザーでサインインするか設定コードで管理者を作成し、名前・Wi-Fi・アドレス・ブローカー・Bluetooth モードを設定します。その後ノードを再び探し、ネットワークに参加したか、できなかった理由を伝えます。ノードの QR コード（名前とサーバーのアドレスのみ、秘密情報なし）を表示し、カメラで読み取ります。Android アプリに準拠しています。ルールはテスト済みですが、無線とカメラは iPhone で試していません。
* **ノードの状態：** 「その他 > ノードの状態」（オペレーターと管理者）は、各ノードの報告（稼働時間、再起動の理由、メモリ、通信、最後のエラー）とサーバーが出した警告を、確認が必要なノードを先頭に表示します。
* **ノードの制御（管理者）：** 「その他 > ノード制御」は、1 つまたはすべてのノードの再起動、一時停止、再開、待機、識別、診断の要求、メンテナンスの開始と終了を行います。注意が必要な操作ではノード名の再入力が必要で、各ノードの行にどこまで進んだかが表示されます。設定や認証情報を消したり、ノードの電源を切ったりする操作はありません。
* **アプリ内のノード設定画面：** 「その他 > ノードを設定」は、ノード自身の Web ページ（ホームネットワーク上のアドレス、またはサーバー経由でどこからでも）を、そのノードに限定して開きます。ページからのファイル保存（設定のエクスポート）はまだ移植していません。サーバーがノードのパネルを専用のオリジンから配信する場合、アプリは使い捨てのチケットを取得してそこでパネルを開き、サーバーが求めれば本人確認を行います。
* **接続する端末とレーダーの平面図：** 「アラーム > 接続」はサーバーが見た端末とアプリを一覧し、「その他 > レーダー」は Studio で設計したサイトを 2D で描き、レーダーが追跡している人を表示します（Android アプリの 3D 表示はまだ移植していません）。
* **在宅状況と通知の写真（選ぶまでどちらもオフ）：** スイッチをオンにすると、外出時のリマインダーの円をまたぐときに、スマートフォンがサーバーへ「在宅」か「外出」という言葉だけを伝えます（場所がスマートフォンの外へ出ることはなく、サーバー側で「人ごとの在宅状況」オプションをオンにする必要があります）。別のスイッチは応答しなくなったカメラの通知に静止画を付け、写真はプッシュサービスを経由せず自分のサーバーに要求します。
* **通知の本文を隠す（選ぶまでオフ）：** 電話のロックを解除していても、通知には新しいお知らせがあることだけが表示されます。本文と画像はアプリを開くと見られます。警報の読み上げも、新しい通知があることだけを伝えます。アプリを閉じているときに届くプッシュは通知サービス拡張が処理し、アプリグループを含む署名が必要です。iPhone では未確認です。
* **スマートフォンから本体を更新（管理者）:** その他 > 本体を更新 は、サーバーとヘルパーが許可しているかを表示します（既定ではオフ。スイッチがオフの間は何も提示しません）。更新できるプログラムを一覧し、インストール済みと公開済みのバージョンを 1 回限りのプランとカウントダウン付きでプレビューし、プロジェクト名を入力したうえで、本人確認と管理者のワンタイムコードとともに実行します。ジョブの手順とログはリアルタイムで追え、サーバーの拒否理由はすべて分かりやすい言葉で表示されます。""",
      "role": r"""ARMOR-IOS-CONTROL は、[ARMOR-STUDIO](https://github.com/JuanenRac/ARMOR-STUDIO) と [ARMOR-ANDROID-CONTROL](https://github.com/JuanenRac/ARMOR-ANDROID-CONTROL) が使うのと同じ [ARMOR-SERVER](https://github.com/JuanenRac/ARMOR-SERVER) への iPhone の窓口です。読み取りも命令もサーバー経由のみで、Android アプリと同じ契約を使います。

| 名前 | 方法 | 用途 |
|---|---|---|
| ARMOR-SERVER | HTTP `/api/v1`, MJPEG | アプリが読み取り・命令するすべて。他とは通信しません |
| ARMOR-ANDROID-CONTROL | 同じコントラクト | `ios_lint.py` が、アプリが Android クライアントも呼ぶパスだけを呼ぶことを検査 |
| ARMOR-STUDIO | QR | 設置環境の証明書の鍵をペアリング |""",
      "architecture": r"""<p align="center">
  <img src="images/architecture.svg" alt="ARMOR-IOS-CONTROL のアーキテクチャ：呼び出し元、内部、依存先" width="100%">
</p>""",
      "security": r"""| 脅威 | 対策 |
|---|---|
| 電話上のパスワード | 保存しません。*ログイン状態を保持* はユーザー名だけをこの電話のキーチェーンに保存し、バックアップされません。セッションはサーバーの HttpOnly Cookie です |
| 電話が他人の手にあるときの重要な命令 | アーム、ディスアーム、サイレン停止、解錠などの重要な命令の前に Face ID、Touch ID またはパスコードを要求します。管理者は必須にできますが、選んだ水準を下げることはできません。パスコードのない電話が締め出されることはありません |
| 変更または偽造された証明書 | 設置環境の証明書の鍵は初回に記憶するか Studio の QR でペアリングします。変わると接続を拒否して知らせます |
| 平文で送られるパスワード | 平文 HTTP はプライベートネットワークまたはループバックのアドレスのみ（`NSAllowsLocalNetworking`）。それ以外は https が必要で、そうでなければアプリはパスワードを送りません |
| 電話上のカメラのパスワード | カメラはサーバー経由で、アプリにはカメラのパスワードも RTSP アドレスもありません |
| 閲覧者が何かを変更する | *閲覧者* ロールは見るだけで、何かを変えるボタンはすべて無効です。サーバーも再確認します |
| アシスタントが誤ってアーム・ディスアームする | 入力したコマンド（音声入力はキーボードのマイク）、または有効にした場合のみ音声コマンド（初期設定ではオフ）。アームとディスアームには、あなたに結び付いた確認が必要で、電話のロックの内側で行います |

権限のテキスト（Face ID、ローカルネットワーク、Bluetooth、カメラ、マイク、位置情報（「常に」を含む））は 8 言語すべてにあります。位置情報は外出時のリマインダーのためだけに求められ、電話の外に出ません。ただし在宅状況の共有をオンにした場合は、在宅か外出かだけが送られます。ここにあるものは iPhone では一度も動いていません。Face ID、キーチェーン、証明書ルールは実機で未検証です。[docs/CLIENT_BOUNDARY.md](docs/CLIENT_BOUNDARY.md) と [SECURITY.md](SECURITY.md) を参照してください。""",
      "interfaces": r"""これはクライアントです。ARMOR-SERVER の 86 のパスを呼び出し（`tools/ios_lint.py` が数え、Android クライアントも呼ぶことを検査）、カメラの MJPEG ストリームを独自のパーサー（`MjpegParser.swift`）で切り出します。

| 部分 | 設定内容 |
|---|---|
| 2 つのアドレス | 自宅 Wi-Fi ではプライベートアドレス、外出先のモバイル通信では動的 DNS 名または VPN のアドレスを使います。片方が応答しなければもう片方を試し、何が失敗したかをメッセージで伝えます（`Reach.swift`、`Connector.swift`） |
| カメラ | 画面に出ている映像だけが動くグリッド、カメラを動かすパッドとスナップショット付きの全画面表示、切れたら待ち時間を延ばしながら再要求するストリーム |
| プッシュ | 閉じたアプリにアラームが届くのはプッシュ（`Push.swift`、Firebase）経由のみで、サーバーでプッシュが有効かつ設置環境が自前の `GoogleService-Info.plist` を用意した場合に限ります。未検証です |""",
      "configuration": r"""| 名前 | 値 | 設定内容 |
|---|---|---|
| iOS | 16.0+ | 最低バージョン（`project.yml` で設定） |
| Xcode / Swift | 15+ / 5.9+ | アプリのビルド／テスト実行用 |
| `MARKETING_VERSION`, `CURRENT_PROJECT_VERSION` | {{fact:version:ARMOR-IOS-CONTROL}}, 13 | アプリのバージョン（`project.yml` より） |
| `GoogleService-Info.plist` | プッシュ用 | 設置環境ごとのファイル。リポジトリには置きません |
| `pins_strict_chain` | on | サーバーのチェーンが、ペアリング時に保存した証明書そのものに（リンクごとの署名で）つながることも要求します。保存前のペアリングは通知付きで引き続き有効です。証明書ペアリングのパネルのスイッチでオフにできます |
| `scheme_memory` | オン | https で応答したホストには暗号化されていない http で何も送りません。設定でアドレスを変更するか保存した証明書を消去すると忘れます |

アプリ内：2 つのアドレス、*ログイン状態を保持*、電話のロック、言語（8 言語または電話に従う）は *その他 > 言語* にあります。""",
      "quickstart": r"""**必要なもの:** アプリのビルドには Xcode 15+ と iOS 16+ の Mac、テストには Swift 5.9+（macOS または Linux）、検査には Python 3.11。

```sh
swift test                  # {{fact:swift_tests:ARMOR-IOS-CONTROL}} tests of ArmorCore (macOS or Linux)
python tools/ios_lint.py    # structure, eight languages, contract (any system)
xcodegen generate           # then open ARMOR-IOS-CONTROL.xcodeproj in Xcode (on a Mac)
```

Xcode プロジェクトは `project.yml` から XcodeGen で生成します。署名チームを選び、アプリアイコンを追加し、プッシュにはインストール専用の `GoogleService-Info.plist` を追加してください（リポジトリには保存しません）。[クライアントの境界](docs/CLIENT_BOUNDARY.md)を参照してください。""",
      "testing": r"""```sh
swift test                  # macOS or Linux
python tools/ios_lint.py    # any system, no Mac needed
python -I tools/armor_ci_validate.py
```

| テストファイル | テスト数 | 対象 |
|---|---|---|
| `ControllerTests.swift` | 15 | コントローラーのユースケース |
| `ClientTests.swift` | 15 | サーバーとの接続とその解析 |
| `LockTests.swift` | 12 | 電話のロック |
| `ModelsTests.swift` | 12 | サーバーから読むモデル |
| `ReachTests.swift` | 11 | 2 つのアドレスの選択 |
| `SecurityTests.swift` | 8 | セッション保管庫と証明書への信頼 |
| `EndpointTests.swift`, `MjpegTests.swift`, `TranslatorTests.swift` | 7 + 10 + 7 | アドレス解析、MJPEG の切り出し、翻訳 |
| `ResponseLimitTests.swift` | 2 | アプリがサーバーから受け取る応答の最大の長さ |
| `SimulationScenarioTests.swift` | 18 | 模擬サーバーと模擬ウォッチを相手にしたアプリの端から端までの動作：サインイン、警戒、警報、ウォッチで確認した警報、切断と拒否 |
| `OpenCameraTests.swift`, `TrustedPhoneTests.swift`, `AlarmBannerTests.swift` | 8 + 18 + 10 | 通知のカメラ操作、信頼済みの電話（偽のサーバーと偽の鍵による規則）、アラームウィンドウ |
| `ElevationFormTests.swift`, `QrImageTests.swift` | 3 + 5 | 本人確認をやり直すシートと、画像として描いて読み戻すペアリング QR コード（QR の 5 件は Mac が必要） |
| `NodeBleTests.swift`, `NodeHealthTests.swift` | 17 + 5 | ノードの Bluetooth チャネル（フレーム、要求、設定コード、設定、SHA-256）とノードの状態 |
| `SessionAndScreensTests.swift` | 14 | 読んでいないことは画面に出さない: 状態と権限の個別読み取り、継続中の遅れたアラーム、2 つのアドレス間の移動、ウォッチの待ち行列、プッシュのボタン |
| `NodeControlTests.swift`, `ConnectionsTests.swift`, `NodePanelTests.swift`, `SiteDesignTests.swift` | 8 + 2 + 6 + 11 | ノードの制御、接続、ノードのページのアドレス、レーダーの平面図 |
| `PolicyTests.swift`, `AlarmCodesTests.swift`, `AlarmFactsTests.swift` | 6 + 4 + 7 | アラームポリシーとアラームコード |
| `SolarTests.swift`, `BatteryTests.swift`, `ElectricalTests.swift`, `ScreenPollingTests.swift`, `EquipmentClientTests.swift`, `AlarmRouteTests.swift`, `NetworkTests.swift`, `WeatherTests.swift`, `ServicesSecurityTests.swift` | 14 + 10 + 5 + 3 + 10 + 2 + 9 + 11 + 8 | 太陽光、バッテリー、電力網、クライアントの呼び出し |

{{fact:swift_tests:ARMOR-IOS-CONTROL}} 件のテストは実サーバーのデータで動きます。`tools/ios_lint.py` は Mac なしで通ります：Swift ファイル 133、8 言語の 1793 フレーズ、サーバーパス 86。実機で動くテストはありません。""",
      "build": "Xcode プロジェクトは XcodeGen で `project.yml` から生成します。署名チームを選び、アプリのアイコンを `App/Resources/Assets.xcassets/AppIcon.appiconset` に、プッシュ用に設置環境の `GoogleService-Info.plist` を追加してください。Xcode でビルドしたことはありません。",
      "troubleshooting": r"""| 症状 | 原因 | 対処 |
|---|---|---|
| 接続が拒否され通知される | 設置環境の証明書の鍵が変わった | 意図して変えたなら Studio の QR で再ペアリング |
| どちらのアドレスも応答しない | アドレスの誤り、ネットワークなし、または自宅外への http（拒否：パスワードは平文で送りません） | 両方のアドレスを確認し、外出先では https を使う |
| `wrong_pin`、`pin_locked`、`pin_not_set` | サーバーが解除 PIN を拒否。アプリはコードをあなたの言語で表示します | PIN を入れ直すかロック解除を待つ。PIN は Studio で設定 |""",
      "structure": structure("ja", "ARMOR-IOS-CONTROL"),
      "roadmap": r"""**現時点の既知の制限**

* iPhone では何も動いていません。SwiftUI 画面は Xcode でビルドしておらず、Face ID、キーチェーン、証明書ルール、ライブカメラ、通知の音、読み上げの声、Firebase のプッシュは未検証です。
* テスト済みなのはルール（`ArmorCore`）だけで、Linux 上のみです。
* アプリはバックグラウンドで監視しません。iOS では閉じたアプリがサーバーに問い合わせることはできません。

**今後**

* Xcode で画面をビルドし、iPhone で CM5 テストベンチに対してアプリを動かす。
* Face ID、キーチェーン、証明書ルール、ライブカメラ、プッシュを試す。""",
    },
  },
  "zh": {
    "tagline": "ARMOR-SERVER 的 iPhone 操作员客户端：状态、布防、警报、报警主机、摄像头和助手，支持八种语言",
    "honest": "应用的规则（服务器连接、响应解析、地址选择、手机锁、会话保险库、证书信任、警报策略、用例、MJPEG 切分）是 Swift 包 `ArmorCore`，由 {{fact:swift_tests:ARMOR-IOS-CONTROL}} 个单元测试覆盖，可在 macOS 或 Linux 上用 `swift test` 运行；`tools/ios_lint.py` 无需 Mac 即可检查结构、八张语言表和接口契约。**尚未**证明的部分：SwiftUI 界面以及需要 iPhone 的部分（Face ID、钥匙串、证书规则、实时摄像头、通过 Firebase 的推送）尚未在 Xcode 中构建，也未在设备上运行。应用还可对模拟服务器和模拟手表端到端运行，包括断线和故障（证据：模拟器）。",
    "glance": [
      [
        "角色",
        "ARMOR-SERVER 的 iPhone 操作客户端（家族：Clients，上级：ARMOR-SERVER）",
      ],
      [
        "技术栈",
        "Swift 5.9+ / SwiftUI, iOS 16+",
      ],
      [
        "测试",
        "{{fact:swift_tests:ARMOR-IOS-CONTROL}} (`swift test`)",
      ],
      [
        "语言",
        "8（每种语言 1793 条短语，由 `ios_lint.py` 检查）",
      ],
      [
        "运行位置",
        "iOS 16+ 的 iPhone；测试在 macOS 或 Linux 上运行",
      ],
      [
        "真实硬件",
        "尚未在 iPhone 或 Apple Watch 上运行；规则在 Linux 上测试，应用对模拟服务器和模拟手表运行",
      ],
      [
        "模拟",
        "模拟服务器（`SimulatedServer`）和模拟手表（`SimulatedWatch`）让应用无需硬件即可端到端运行；场景测试驱动真实的控制器",
      ],
      [
        "许可证",
        "GPL-3.0-or-later",
      ],
    ],
    "status": {
      "software": "应用的规则是一个 Swift 包（`ArmorCore`），SwiftUI 应用由 macOS 上的 CI 为模拟器构建；它没有在 iPhone 上运行过。",
      "tests": "{{fact:swift_tests:ARMOR-IOS-CONTROL}} 项单元测试在 macOS 或 Linux 上通过 `swift test` 运行，`tools/ios_lint.py` 无需 Mac 即可检查结构、八种语言表和契约；没有任何测试在设备上运行。",
      "ui": "SwiftUI 界面由 macOS 上的 CI 为模拟器构建，但没有在 iPhone 上运行过。",
      "hardware": "尚未在 iPhone 或 Apple Watch 上运行过；应用已对模拟服务器和模拟手表端到端运行，包括断线和故障（证据：模拟器），真实 iPhone 和手表上的测试仍待进行。",
      "security": "手机锁定、会话保险库和对证书的信任是在 Linux 上测试的规则；Face ID、钥匙串和证书规则尚未在设备上运行过。",
      "integration": "实时摄像头和通过 Firebase 的推送尚未试过；与服务器的连接和解析已对照共享契约测试。",
      "docs": "八种语言和更新日志均为最新。",
    },
    "docs": [
      "[客户端边界](docs/CLIENT_BOUNDARY.md)：客户端做什么、绝不做什么，以及如何构建",
    ],
    "contributing_first": "提交 Pull Request 之前请运行 `swift test` and `python tools/ios_lint.py` and `python -I tools/armor_ci_validate.py`：必须通过。参见 [CONTRIBUTING.md](CONTRIBUTING.md) 和[行为准则](CODE_OF_CONDUCT.md)。",
    "languages_extra": "",
    "body": {
      "overview": r"""* **使用服务器自身的登录：** 家里的地址（在家与外出）、用户名和密码；密码创建 HttpOnly 会话，手机从不保存它；勾选**记住我**时只保存用户名（存放在这部手机的钥匙串中，不会备份）。**viewer** 角色只能查看：所有会修改内容的按钮都会关闭。
* **两个地址：** 家中 Wi-Fi 使用内网地址，移动数据使用外出地址（动态 DNS 名称或 VPN）；其中一个没有响应时会尝试另一个，并提示哪里出了问题。
* **手机锁：** 在布防、撤防、静音警笛、解锁及其他关键操作之前要求 Face ID、Touch ID 或密码（默认仅在手机有 Face ID 或 Touch ID 时开启），如果您开启，打开应用时也会要求。管理员可以强制要求，但不能降低您的选择；没有密码的手机永远不会被拒之门外，锁定界面始终提供用密码登录。可选（默认关闭，带警告）：仅在手机解锁时才能读取已保存的会话。
* **布防与撤防**：先检查哪些部分会成为盲区或产生误报，撤防需要 PIN；待确认的**警报**及其角标；**报警主机**（外出布防或在家布防、撤防、警笛静音）和**历史记录**；带开/关的**设备**，对回路和关键设备需要确认。
* **报警详情：** 与 Android 应用相同：报警的“详情”按钮会打开一张表单，显示严重程度、来源、时间、状态以及它携带的全部事实，标签使用应用的语言（表为契约所有，由核心库读取）；表中没有的事实按原样显示。
* **摄像头**通过服务器查看（应用永远没有摄像头密码）：只有屏幕上可见的画面才会播放的网格、带方向键用于移动摄像头的全屏视图以及拍照，画面中断时以逐渐增长的等待时间重新请求。
* **按你的意愿设置通知：** 可全部静音，或无声显示；可按严重级别和类型关闭（严重警报绝不会被隐藏，除非使用“全部静音”开关）；可为每个严重级别和每种类型选择自己的声音文件，并带有播放按钮；还可设置朗读警报的声音（女声、男声、年龄、风格、语速、低严重级别通知），并带有试听按钮。一个画面中含两个镜头的摄像头会显示为两个窗口。 应用打开时也会显示通知（横幅和通知声音）；你对隐藏或静音某类通知所做的选择仍然优先。
* **助手：** 文字指令（键盘麦克风可听写），以及仅在设置中开启后（默认关闭）才可用的带专用按钮的语音指令，布防和撤防需要与您绑定的确认，并位于手机锁之后。
* **证书信任：** 首次连接时记住安装证书的密钥，或通过 Studio 的二维码配对；如果发生变化，连接会被拒绝并通知您。
* **八种语言**（英语、西班牙语、德语、法语、意大利语、日语、中文和葡萄牙（葡萄牙）语），可在*更多 > 语言*中选择或跟随手机，每个界面都有帮助。
* **通过蓝牙配置现场节点及其配对码：** “更多 > 设置节点”会找到正在广播的节点，用节点的用户登录或用设置码创建其管理员，并设置名称、Wi-Fi、地址、代理和蓝牙模式；之后再次查找该节点，并说明它是否已加入网络或未加入的原因。它显示节点的二维码（仅含名称和服务器地址，不含任何机密），并用摄像头扫描二维码。与 Android 应用保持一致；规则已测试，无线电和摄像头尚未在 iPhone 上试过。
* **节点健康状况：** “更多 > 节点健康状况”（操作员和管理员）显示每个节点的报告（运行时间、重启原因、内存、链路、最近错误）以及服务器发出的警告，需要查看的节点排在最前。
* **节点控制（管理员）：** “更多 > 节点控制”可对一个或所有节点执行重启、暂停、恢复、待机、识别、请求诊断以及开启和结束维护；风险较高的操作需要再次输入节点名称，每个节点的一行显示进行到了哪一步。任何操作都不会清除设置或凭据，也不会关闭节点。
* **应用内的节点配置器：** “更多 > 设置节点”打开节点自己的网页（通过其在家庭网络中的地址，或通过服务器从任何地方），并限制在该节点内。从网页保存文件（导出设置）尚未移植。当服务器从独立的源提供节点面板时，应用会向它申请一次性票据并在那里打开面板，服务器要求时需确认身份。
* **已连接的设备和雷达平面图：** “警报 > 连接”列出服务器见过的设备和应用；“更多 > 雷达”以 2D 绘制 Studio 设计的站点，并显示雷达跟踪的人员（Android 应用的 3D 视图尚未移植）。
* **在家状态和通知中的照片（选择之前两者都关闭）：** 一个开关让手机在越过离家提醒的圆圈时，只向服务器报告“在家”或“外出”这个词（位置绝不会离开手机；服务器需要打开其“按人员的在家状态”选项）；另一个开关为停止响应的摄像头的通知附上静态照片，向您自己的服务器索取，绝不经过推送服务。
* **隐藏通知内容（选择之前关闭）：** 即使手机已解锁，通知也只提示有新通知；打开应用后才能看到内容和图片。警报语音此时也只提示有新通知。应用关闭时收到的推送由通知服务扩展处理，需要包含应用组的签名。尚未在 iPhone 上试过。
* **从手机更新设备（管理员）：** 更多 > 更新设备 会显示服务器和助手是否允许（默认关闭：开关关闭时不提供任何操作），列出可更新的程序，用一次性计划和倒计时预览已安装版本与已发布版本，并在你输入项目名称后，连同身份验证和管理员的一次性代码执行；任务的步骤和日志实时跟踪，服务器的每一次拒绝都会用通俗的话说明。""",
      "role": r"""ARMOR-IOS-CONTROL 是 iPhone 通往同一个 [ARMOR-SERVER](https://github.com/JuanenRac/ARMOR-SERVER) 的窗口，[ARMOR-STUDIO](https://github.com/JuanenRac/ARMOR-STUDIO) 和 [ARMOR-ANDROID-CONTROL](https://github.com/JuanenRac/ARMOR-ANDROID-CONTROL) 也使用它：只通过它读取和下达命令，并使用与 Android 应用相同的接口契约。

| 名称 | 方式 | 用途 |
|---|---|---|
| ARMOR-SERVER | HTTP `/api/v1`, MJPEG | 应用读取和下达的一切；不与其他对象通信 |
| ARMOR-ANDROID-CONTROL | 相同合约 | `ios_lint.py` 检查应用只调用 Android 客户端也调用的路径 |
| ARMOR-STUDIO | QR | 配对安装环境证书的密钥 |""",
      "architecture": r"""<p align="center">
  <img src="images/architecture.svg" alt="ARMOR-IOS-CONTROL 的架构：谁调用它、它包含什么、它依赖什么" width="100%">
</p>""",
      "security": r"""| 威胁 | 防御 |
|---|---|
| 手机上的密码 | 从不保存：*记住我*只保存用户名，存于本机钥匙串且绝不备份；会话是服务器的 HttpOnly Cookie |
| 手机落入他人之手时的关键操作 | 在布防、撤防、静音警笛、解锁等关键操作前要求 Face ID、Touch ID 或密码；管理员可以强制要求，但不能降低你的选择；没有密码的手机永远不会被拒之门外 |
| 被更改或伪造的证书 | 首次记住安装环境证书的密钥，或用 Studio 的二维码配对；若发生变化，则拒绝连接并通知你 |
| 以明文发送的密码 | 仅对私有网络或回环地址使用明文 HTTP（`NSAllowsLocalNetworking`）；其他情况需要 https，否则应用拒绝发送密码 |
| 手机上的摄像头密码 | 摄像头经服务器转发：应用没有摄像头密码，也没有 RTSP 地址 |
| 查看者修改了内容 | *查看者*角色只能查看：所有会修改内容的按钮都被禁用；服务器会再次检查 |
| 助手误操作布防或撤防 | 文字命令（键盘麦克风负责听写），或仅在开启后（默认关闭）才可用的语音命令；布防和撤防需要与你绑定的确认，并位于手机锁之后 |

权限文字（Face ID、本地网络、蓝牙、相机、麦克风和位置（含“始终”））有全部八种语言。位置仅用于离家提醒，不会离开手机；只有开启共享在家状态时，才会发送“在家”或“外出”。这里的一切都没有在 iPhone 上运行过：Face ID、钥匙串和证书规则都没有在真机上测试。请阅读 [docs/CLIENT_BOUNDARY.md](docs/CLIENT_BOUNDARY.md) 和 [SECURITY.md](SECURITY.md)。""",
      "interfaces": r"""它是客户端：调用 ARMOR-SERVER 的 86 条路径（`tools/ios_lint.py` 会统计并检查 Android 客户端也调用它们），并用自己的解析器切分摄像头的 MJPEG 流（`MjpegParser.swift`）。

| 部分 | 作用 |
|---|---|
| 两个地址 | 在家庭 Wi-Fi 下使用私有地址，在移动数据下使用外出地址（动态 DNS 名称或 VPN）；一个无响应就尝试另一个，并说明失败原因（`Reach.swift`、`Connector.swift`） |
| 摄像头 | 只有屏幕上可见的画面才会运行的网格、带方向盘和快照的全屏视图，以及中断后以递增等待时间重新请求的视频流 |
| 推送 | 报警只能通过推送（`Push.swift`、Firebase）到达已关闭的应用，且仅当服务器开启推送且安装环境提供自己的 `GoogleService-Info.plist` 时才可行；未经试验 |""",
      "configuration": r"""| 名称 | 值 | 作用 |
|---|---|---|
| iOS | 16.0+ | 最低版本，在 `project.yml` 中设置 |
| Xcode / Swift | 15+ / 5.9+ | 用于构建应用／运行测试 |
| `MARKETING_VERSION`, `CURRENT_PROJECT_VERSION` | {{fact:version:ARMOR-IOS-CONTROL}}, 13 | 应用版本，来自 `project.yml` |
| `GoogleService-Info.plist` | 用于推送 | 安装环境自己的文件，绝不保存在仓库中 |
| `pins_strict_chain` | on | 还要求服务器证书链指向配对时保存的那张证书（逐级签名）；保存之前完成的配对仍然有效，并给出提示。可通过证书配对面板中的开关关闭 |
| `scheme_memory` | 开启 | 不向已通过 https 应答过的主机发送任何未加密的 http 内容；在设置中更改地址或清除已保存的证书时忘记 |

应用内：两个地址、*记住我*、手机锁和语言（八种语言或跟随手机）位于*更多 > 语言*。""",
      "quickstart": r"""**要求:** 构建应用需要装有 Xcode 15+ 和 iOS 16+ 的 Mac；测试需要 Swift 5.9+（macOS 或 Linux）；检查需要 Python 3.11。

```sh
swift test                  # {{fact:swift_tests:ARMOR-IOS-CONTROL}} tests of ArmorCore (macOS or Linux)
python tools/ios_lint.py    # structure, eight languages, contract (any system)
xcodegen generate           # then open ARMOR-IOS-CONTROL.xcodeproj in Xcode (on a Mac)
```

Xcode 工程由 `project.yml` 通过 XcodeGen 生成。请选择签名团队、添加应用图标，并为推送添加安装专用的 `GoogleService-Info.plist`（绝不保存在仓库中）。参见[客户端边界](docs/CLIENT_BOUNDARY.md)。""",
      "testing": r"""```sh
swift test                  # macOS or Linux
python tools/ios_lint.py    # any system, no Mac needed
python -I tools/armor_ci_validate.py
```

| 测试文件 | 测试数 | 覆盖内容 |
|---|---|---|
| `ControllerTests.swift` | 15 | 控制器的用例 |
| `ClientTests.swift` | 15 | 与服务器的连接及解析 |
| `LockTests.swift` | 12 | 手机锁 |
| `ModelsTests.swift` | 12 | 从服务器读取的模型 |
| `ReachTests.swift` | 11 | 两个地址之间的选择 |
| `SecurityTests.swift` | 8 | 会话保险库和对证书的信任 |
| `EndpointTests.swift`, `MjpegTests.swift`, `TranslatorTests.swift` | 7 + 10 + 7 | 地址解析、MJPEG 切分和翻译器 |
| `ResponseLimitTests.swift` | 2 | 应用从服务器接收的最长应答 |
| `SimulationScenarioTests.swift` | 18 | 应用对模拟服务器和模拟手表的端到端运行：登录、布防、警报、在手表上确认的警报、断线和拒绝 |
| `OpenCameraTests.swift`, `TrustedPhoneTests.swift`, `AlarmBannerTests.swift` | 8 + 18 + 10 | 通知的摄像头操作、受信任的手机（用假服务器和假密钥测试其规则）以及警报窗口 |
| `ElevationFormTests.swift`, `QrImageTests.swift` | 3 + 5 | 再次验证身份的表单，以及作为图片绘制并读回的配对二维码（二维码的 5 个需要 Mac） |
| `NodeBleTests.swift`, `NodeHealthTests.swift` | 17 + 5 | 节点的蓝牙通道（帧、请求、设置码、设置、SHA-256）和节点健康状况 |
| `SessionAndScreensTests.swift` | 14 | 屏幕不显示未读取的内容：状态和权限逐项读取、仍在持续的迟到警报、两个地址间切换、手表队列、推送按钮 |
| `NodeControlTests.swift`, `ConnectionsTests.swift`, `NodePanelTests.swift`, `SiteDesignTests.swift` | 8 + 2 + 6 + 11 | 节点控制、连接、节点页面的地址和雷达平面图 |
| `PolicyTests.swift`, `AlarmCodesTests.swift`, `AlarmFactsTests.swift` | 6 + 4 + 7 | 报警策略和报警代码 |
| `SolarTests.swift`, `BatteryTests.swift`, `ElectricalTests.swift`, `ScreenPollingTests.swift`, `EquipmentClientTests.swift`, `AlarmRouteTests.swift`, `NetworkTests.swift`, `WeatherTests.swift`, `ServicesSecurityTests.swift` | 14 + 10 + 5 + 3 + 10 + 2 + 9 + 11 + 8 | 太阳能、电池、电网和客户端调用 |

这 {{fact:swift_tests:ARMOR-IOS-CONTROL}} 个测试使用真实服务器的数据。`tools/ios_lint.py` 无需 Mac 即可通过：133 个 Swift 文件、8 种语言的 1793 条短语、86 条服务器路径。没有任何测试在真机上运行。""",
      "build": "Xcode 项目由 XcodeGen 根据 `project.yml` 生成：选择签名团队，把应用图标加入 `App/Resources/Assets.xcassets/AppIcon.appiconset`，推送还需加入安装环境的 `GoogleService-Info.plist`。从未在 Xcode 中构建过。",
      "troubleshooting": r"""| 现象 | 原因 | 处理 |
|---|---|---|
| 连接被拒绝并通知你 | 安装环境证书的密钥发生了变化 | 若是有意更改，请用 Studio 的二维码重新配对 |
| 两个地址都无响应 | 地址错误、没有网络，或对家庭之外使用 http（会被拒绝：密码不会以明文发送） | 检查两个地址；在外时使用 https |
| `wrong_pin`、`pin_locked`、`pin_not_set` | 服务器拒绝撤防 PIN；应用会用你的语言显示该代码 | 重新输入 PIN 或等待锁定结束；在 Studio 中设置 |""",
      "structure": structure("zh", "ARMOR-IOS-CONTROL"),
      "roadmap": r"""**目前已知的限制**

* 尚未在 iPhone 上运行过：SwiftUI 界面没有在 Xcode 中构建；Face ID、钥匙串、证书规则、实时摄像头、通知声音、朗读声音和 Firebase 推送均未测试。
* 只有规则（`ArmorCore`）经过测试，而且仅在 Linux 上。
* 应用不会在后台监视：iOS 不允许已关闭的应用查询服务器。

**下一步**

* 在 Xcode 中构建界面，并在 iPhone 上对 CM5 测试台运行应用。
* 试验 Face ID、钥匙串、证书规则、实时摄像头和推送。""",
    },
  },
  "pt": {
    "tagline": "Cliente de operador para iPhone do ARMOR-SERVER: estado, armar, alarmes, centrais de alarme, câmaras e o assistente, em oito idiomas",
    "honest": "as regras da app (ligação ao servidor, leitura das respostas, escolha do endereço, bloqueio do telemóvel, cofre da sessão, confiança no certificado, política de alarmes, casos de uso, corte do MJPEG) são o pacote Swift `ArmorCore`, coberto por {{fact:swift_tests:ARMOR-IOS-CONTROL}} testes unitários que correm com `swift test` em macOS ou Linux, e `tools/ios_lint.py` verifica a estrutura, as oito tabelas de idiomas e o contrato sem Mac. O que **ainda não** está provado: os ecrãs SwiftUI e as partes que precisam de um iPhone (Face ID, porta-chaves, regras de certificado, câmara em direto, push com Firebase) não foram compilados no Xcode nem executados num dispositivo. A aplicação também corre de ponta a ponta contra um servidor simulado e um relógio simulado, incluindo cortes e falhas (evidência: simulador).",
    "glance": [
      [
        "Função",
        "Cliente de operador para iPhone do ARMOR-SERVER (família: Clients, pai: ARMOR-SERVER)",
      ],
      [
        "Tecnologia",
        "Swift 5.9+ / SwiftUI, iOS 16+",
      ],
      [
        "Testes",
        "{{fact:swift_tests:ARMOR-IOS-CONTROL}} (`swift test`)",
      ],
      [
        "Línguas",
        "8 (1793 frases por língua, verificadas pelo `ios_lint.py`)",
      ],
      [
        "Funciona em",
        "Um iPhone com iOS 16+; os testes correm em macOS ou Linux",
      ],
      [
        "Em hardware real",
        "Ainda não foi executado num iPhone nem num Apple Watch; as regras são testadas em Linux e a aplicação corre contra um servidor e um relógio simulados",
      ],
      [
        "Simulação",
        "Um servidor simulado (`SimulatedServer`) e um relógio simulado (`SimulatedWatch`) permitem correr a aplicação de ponta a ponta sem hardware; os testes de cenário usam o controlador real",
      ],
      [
        "Licença",
        "GPL-3.0-or-later",
      ],
    ],
    "status": {
      "software": "As regras da app são um pacote Swift (`ArmorCore`) e a app SwiftUI é compilada para o simulador pela CI no macOS; não funcionou num iPhone.",
      "tests": "Passam {{fact:swift_tests:ARMOR-IOS-CONTROL}} testes unitários com `swift test` em macOS ou Linux, e o `tools/ios_lint.py` verifica a estrutura, as tabelas dos oito idiomas e o contrato sem um Mac; nenhum teste corre num dispositivo.",
      "ui": "Os ecrãs SwiftUI são compilados para o simulador pela CI no macOS, mas não foram executados num iPhone.",
      "hardware": "Não correu num iPhone nem num Apple Watch; a aplicação corre de ponta a ponta contra um servidor simulado e um relógio simulado, incluindo cortes e falhas (evidência: simulador), e o teste num iPhone e num relógio reais continua pendente.",
      "security": "O bloqueio do telefone, o cofre da sessão e a confiança no certificado são regras testadas em Linux; o Face ID, o porta-chaves e as regras do certificado não correram num dispositivo.",
      "integration": "A câmara em direto e o push através do Firebase não foram experimentados; a ligação ao servidor e a análise são testadas contra o contrato partilhado.",
      "docs": "Oito idiomas e o registo de alterações estão atualizados.",
    },
    "docs": [
      "[Limites do cliente](docs/CLIENT_BOUNDARY.md): o que o cliente faz e nunca faz, e como o compilar",
    ],
    "contributing_first": "Antes de um pull request, execute `swift test` and `python tools/ios_lint.py` and `python -I tools/armor_ci_validate.py`: tem de passar. Consulte [CONTRIBUTING.md](CONTRIBUTING.md) e o [código de conduta](CODE_OF_CONDUCT.md).",
    "languages_extra": "",
    "body": {
      "overview": r"""* **Inicie sessão com o acesso do próprio servidor:** os endereços da casa (em casa e fora), utilizador e palavra-passe; a palavra-passe cria uma sessão HttpOnly e o telemóvel nunca a guarda; com **Lembrar-me** só fica guardado o nome de utilizador (na porta-chaves deste telemóvel, sem cópia de segurança). O papel **viewer** só olha: todo o botão que altera algo fica desligado.
* **Dois endereços:** o privado na Wi-Fi de casa e o de fora (um nome DNS dinâmico ou a VPN) com dados móveis; se um não responder tenta-se o outro e a mensagem diz o que falha.
* **Bloqueio com o telemóvel:** Face ID, Touch ID ou o código antes de armar, desarmar, silenciar uma sirene, desbloquear e as outras ordens críticas (ativo por defeito só com Face ID ou Touch ID) e, se o ativares, para abrir a app. O administrador pode exigi-lo, nunca baixar o que escolheste; um telemóvel sem código nunca fica de fora e o ecrã de bloqueio oferece sempre entrar com a palavra-passe. Opcionalmente (desligado, com aviso) a sessão guardada só se lê com o telemóvel desbloqueado.
* **Armar e desarmar** depois de verificar o que ficaria cego ou ruidoso, com o PIN para desarmar; **alarmes** a confirmar, com contador; as **centrais de alarme** (armar ausente ou em casa, desarmar, silenciar a sirene) e o **histórico**; **dispositivos** com Ligar / Desligar e confirmação para circuitos e críticos.
* **O detalhe de um alarme:** tal como na app Android: o botão Detalhes de um alarme abre uma folha com a gravidade, a origem, a hora e o estado e todos os factos que traz com a sua etiqueta na língua da app (a tabela é a do contrato, lida na biblioteca do núcleo); um facto que a tabela não conhece é mostrado tal como chega.
* **Câmaras** através do servidor (a app nunca tem a palavra-passe da câmara): uma grelha onde só correm as imagens visíveis, uma vista completa com cruzeta para mover a câmara e foto, e um fluxo pedido de novo com esperas crescentes se se cortar.
* **Avisos à tua medida:** silenciar tudo ou mostrá-lo sem som; desligar gravidades e tipos (um alarme crítico nunca é escondido, a não ser com o interruptor que silencia tudo); um ficheiro de som teu para cada gravidade e cada tipo, com botão de reprodução; e a voz que diz os alarmes (mulher, homem, idade, estilo, velocidade, avisos de baixa gravidade), com botão de teste. Uma câmara com duas lentes numa só imagem aparece como duas janelas. Os avisos também aparecem com a app aberta (um banner e o som do aviso); o que escolheu sobre ocultar ou silenciar um aviso continua a ter prioridade.
* **O assistente:** ordens escritas (o microfone do teclado dita) e, só se a ativar nas definições (desligada por predefinição), uma ordem falada com o seu próprio botão, com uma confirmação ligada a ti para armar e desarmar, atrás do bloqueio.
* **Confiança no certificado:** a chave do certificado da instalação é memorizada na primeira vez ou emparelhada com o QR do Studio; se mudar, a ligação é recusada e é avisado.
* **Oito idiomas** (inglês, espanhol, alemão, francês, italiano, japonês, chinês e português de Portugal), a escolher em *Mais > Idioma* ou a seguir o telemóvel, com ajuda para cada ecrã.
* **Configurar um nó de campo por Bluetooth e o seu código de emparelhamento:** Mais > Configurar um nó encontra os nós que se anunciam, entra com um utilizador do nó ou cria o seu administrador com o código de configuração, e define o nome, o Wi-Fi, o endereço, o broker e o modo Bluetooth; depois volta a procurar o nó e diz se entrou na rede ou porque não entrou. Mostra o código QR de um nó (o nome e o endereço do servidor, sem segredos) e lê um com a câmara. Segue a app Android; as regras estão testadas, o rádio e a câmara não foram experimentados num iPhone.
* **A saúde dos nós:** Mais > Saúde dos nós (operadores e administradores) mostra o que cada nó comunica (tempo ligado, porque reiniciou, memória, ligação, último erro) e os avisos levantados pelo servidor, com os nós a ver primeiro.
* **Controlo dos nós (administradores):** Mais > Controlo dos nós reinicia, pausa, retoma, põe em espera, identifica, pede um diagnóstico ou liga e termina a manutenção de um nó ou de todos; as ordens delicadas pedem para voltar a escrever o nome do nó, e a linha de cada nó mostra até onde chegou. Nada apaga definições ou credenciais nem desliga um nó.
* **O configurador de um nó, dentro da app:** Mais > Configurar nós abre a página própria do nó (pelo seu endereço na rede de casa, ou através do servidor a partir de qualquer lado), limitada a esse nó. Guardar um ficheiro a partir da página (a exportação das definições) ainda não foi portado. Quando o servidor serve os painéis dos nós a partir de uma origem própria, a app pede-lhe um bilhete de utilização única e abre o painel aí, confirmando a identidade se o servidor o exigir.
* **Os dispositivos que se ligam e o plano do radar:** *Alarmes > Ligações* lista os dispositivos e apps que o servidor viu; *Mais > Radar* desenha o local como o Studio o desenhou, em 2D, com as pessoas que os radares seguem (a vista 3D da app Android ainda não foi portada).
* **Presença e uma fotografia no aviso (ambas desligadas até escolheres):** um interruptor deixa o telemóvel dizer ao servidor apenas a palavra *em casa* ou *fora* ao atravessar o círculo do lembrete ao sair (o local nunca sai do telemóvel; o servidor precisa de ter ligada a sua opção «Presença por pessoa»); outra junta ao aviso de uma câmara que deixou de responder a sua fotografia, pedida ao seu próprio servidor e nunca através de um serviço de push.
* **Ocultar o texto dos avisos (desligado até escolheres):** o aviso diz apenas que há um novo, mesmo com o telemóvel desbloqueado; o texto e a fotografia veem-se ao abrir a app. A voz dos alarmes diz então apenas que há um novo aviso. Para os push que chegam com a app fechada é uma extensão de serviço de notificações que o faz, e precisa de uma assinatura com o grupo de apps. Não experimentado num iPhone.
* **Atualizar o equipamento a partir do telemóvel (administradores):** Mais > Atualizar o equipamento mostra se o servidor e o ajudante o permitem (desligado por predefinição: com o interruptor desligado não oferece nada), lista os programas que se podem atualizar, mostra uma pré-visualização com a versão instalada e a publicada e um plano de uso único com contagem decrescente, e aplica-o depois de escrever o nome do projeto, com a sua prova de identidade e o código de uso único do administrador; os passos e o registo do trabalho acompanham-se em direto e cada recusa do servidor é dita em palavras simples.""",
      "role": r"""O ARMOR-IOS-CONTROL é a janela do iPhone para o mesmo [ARMOR-SERVER](https://github.com/JuanenRac/ARMOR-SERVER) que o [ARMOR-STUDIO](https://github.com/JuanenRac/ARMOR-STUDIO) e o [ARMOR-ANDROID-CONTROL](https://github.com/JuanenRac/ARMOR-ANDROID-CONTROL) usam: lê e ordena através dele e nada mais, e fala o mesmo contrato que a app Android.

| Nome | Como | Para quê |
|---|---|---|
| ARMOR-SERVER | HTTP `/api/v1`, MJPEG | Tudo o que a app lê e ordena; não fala com mais nada |
| ARMOR-ANDROID-CONTROL | mesmo contrato | O `ios_lint.py` verifica que a app só chama caminhos que o cliente Android também chama |
| ARMOR-STUDIO | QR | Emparelha a chave do certificado da instalação |""",
      "architecture": r"""<p align="center">
  <img src="images/architecture.svg" alt="Arquitetura de ARMOR-IOS-CONTROL: quem o chama, o que contém e de que depende" width="100%">
</p>""",
      "security": r"""| Ameaça | Defesa |
|---|---|
| A palavra-passe no telemóvel | Nunca guardada: *Lembrar-me* guarda só o nome de utilizador, no Keychain deste telemóvel e nunca em cópias de segurança; a sessão é um cookie HttpOnly do servidor |
| Uma ordem crítica com o telemóvel noutras mãos | Face ID, Touch ID ou o código antes de armar, desarmar, silenciar uma sirene, desbloquear e as outras ordens críticas; o administrador pode exigi-lo, nunca baixar o que escolheste; um telemóvel sem código nunca fica de fora |
| Um certificado alterado ou forjado | A chave do certificado da instalação é memorizada à primeira vez ou emparelhada com o QR do Studio; se mudar, a ligação é recusada e é avisado |
| A palavra-passe enviada em claro | HTTP simples só para um endereço de rede privada ou loopback (`NSAllowsLocalNetworking`); tudo o resto exige https, senão a app recusa enviar a palavra-passe |
| Uma palavra-passe de câmara no telemóvel | As câmaras passam pelo servidor: a app não tem palavra-passe de câmara nem endereço RTSP |
| Um visualizador altera algo | O papel *visualizador* só vê: todos os botões que alteram algo estão desligados; o servidor volta a verificar |
| O assistente arma ou desarma por engano | Ordens escritas (o microfone do teclado dita) ou ordem falada só se a ativar (desligada por predefinição); armar e desarmar exigem uma confirmação ligada a si, atrás do bloqueio do telemóvel |

Os textos de permissões (Face ID, rede local, Bluetooth, câmara, microfone e localização, incluindo "sempre") existem nas oito línguas. A localização só é pedida para o lembrete ao sair de casa; não sai do telefone, exceto a palavra em casa ou fora se ativar a partilha da sua presença. Nada disto correu num iPhone: o Face ID, o Keychain e as regras de certificado não foram testados num dispositivo. Leia [docs/CLIENT_BOUNDARY.md](docs/CLIENT_BOUNDARY.md) e [SECURITY.md](SECURITY.md).""",
      "interfaces": r"""É um cliente: chama 86 caminhos do ARMOR-SERVER (o `tools/ios_lint.py` conta-os e verifica que o cliente Android também os chama) e corta o fluxo MJPEG das câmaras com um analisador próprio (`MjpegParser.swift`).

| Parte | O que define |
|---|---|
| Dois endereços | O privado no Wi-Fi de casa e o de fora (um nome DNS dinâmico ou a VPN) com dados móveis; se um não responder tenta-se o outro e a mensagem diz o que falhou (`Reach.swift`, `Connector.swift`) |
| Câmaras | Uma grelha onde só correm as imagens visíveis, uma vista completa com comando para mover a câmara e um instantâneo, e um fluxo pedido de novo com esperas crescentes se cair |
| Push | Os alarmes só chegam a uma app fechada por push (`Push.swift`, Firebase), e só se o servidor tiver o push ativo e a instalação trouxer o seu próprio `GoogleService-Info.plist`; não experimentado |""",
      "configuration": r"""| Nome | Valor | O que define |
|---|---|---|
| iOS | 16.0+ | Versão mínima, definida em `project.yml` |
| Xcode / Swift | 15+ / 5.9+ | Para compilar a app / para executar os testes |
| `MARKETING_VERSION`, `CURRENT_PROJECT_VERSION` | {{fact:version:ARMOR-IOS-CONTROL}}, 13 | A versão da app, de `project.yml` |
| `GoogleService-Info.plist` | para push | O ficheiro próprio da instalação, nunca guardado no repositório |
| `pins_strict_chain` | on | Exigir também que a cadeia do servidor leve ao mesmo certificado guardado no emparelhamento (assinado elo a elo); um emparelhamento anterior continua válido, com um aviso. Um interruptor do painel de emparelhamento de certificados desliga-o |
| `scheme_memory` | ligado | Nada é enviado por http sem cifra a um anfitrião que já respondeu por https; esquecido quando o endereço muda nas definições ou os certificados guardados são esquecidos |

Na app: os dois endereços, *Lembrar-me*, o bloqueio do telemóvel e a língua (as oito ou seguir o telemóvel) em *Mais > Língua*.""",
      "quickstart": r"""**Requisitos:** um Mac com Xcode 15+ e iOS 16+ para compilar a app; Swift 5.9+ (macOS ou Linux) para os testes; Python 3.11 para as verificações.

```sh
swift test                  # {{fact:swift_tests:ARMOR-IOS-CONTROL}} tests of ArmorCore (macOS or Linux)
python tools/ios_lint.py    # structure, eight languages, contract (any system)
xcodegen generate           # then open ARMOR-IOS-CONTROL.xcodeproj in Xcode (on a Mac)
```

O projeto Xcode gera-se a partir de `project.yml` com o XcodeGen. Escolhe uma equipa de assinatura, adiciona o ícone da app e, para o push, o `GoogleService-Info.plist` da instalação (nunca guardado no repositório). Vê o [limite do cliente](docs/CLIENT_BOUNDARY.md).""",
      "testing": r"""```sh
swift test                  # macOS or Linux
python tools/ios_lint.py    # any system, no Mac needed
python -I tools/armor_ci_validate.py
```

| Ficheiro de testes | Testes | O que cobre |
|---|---|---|
| `ControllerTests.swift` | 15 | Os casos de uso do controlador |
| `ClientTests.swift` | 15 | A ligação ao servidor e a sua interpretação |
| `LockTests.swift` | 12 | O bloqueio do telemóvel |
| `ModelsTests.swift` | 12 | Os modelos lidos do servidor |
| `ReachTests.swift` | 11 | A escolha entre os dois endereços |
| `SecurityTests.swift` | 8 | O cofre da sessão e a confiança no certificado |
| `EndpointTests.swift`, `MjpegTests.swift`, `TranslatorTests.swift` | 7 + 10 + 7 | A leitura de endereços, o corte MJPEG e o tradutor |
| `ResponseLimitTests.swift` | 2 | A resposta mais longa que a app aceita de um servidor |
| `SimulationScenarioTests.swift` | 18 | A app de ponta a ponta contra um servidor simulado e um relógio simulado: acesso, armação, alarmes, um alarme confirmado no relógio, cortes e recusas |
| `OpenCameraTests.swift`, `TrustedPhoneTests.swift`, `AlarmBannerTests.swift` | 8 + 18 + 10 | A ação de câmara de um aviso, o telemóvel de confiança (as suas regras, com um servidor falso e uma chave falsa) e a janela de alarme |
| `ElevationFormTests.swift`, `QrImageTests.swift` | 3 + 5 | A folha da nova prova de identidade e o código QR de emparelhamento desenhado e lido como imagem (os 5 do QR precisam de um Mac) |
| `NodeBleTests.swift`, `NodeHealthTests.swift` | 17 + 5 | O canal Bluetooth de um nó (tramas, pedidos, código de configuração, definições, SHA-256) e a saúde dos nós |
| `SessionAndScreensTests.swift` | 14 | Os ecrãs não afirmam nada por ler: estado e permissões lidos um a um, alarmes atrasados ainda em curso, passagem entre os dois endereços, fila do relógio, botões das notificações |
| `NodeControlTests.swift`, `ConnectionsTests.swift`, `NodePanelTests.swift`, `SiteDesignTests.swift` | 8 + 2 + 6 + 11 | O controlo dos nós, as ligações, o endereço da página de um nó e o plano do radar |
| `PolicyTests.swift`, `AlarmCodesTests.swift`, `AlarmFactsTests.swift` | 6 + 4 + 7 | A política de alarmes e os códigos de alarme |
| `SolarTests.swift`, `BatteryTests.swift`, `ElectricalTests.swift`, `ScreenPollingTests.swift`, `EquipmentClientTests.swift`, `AlarmRouteTests.swift`, `NetworkTests.swift`, `WeatherTests.swift`, `ServicesSecurityTests.swift` | 14 + 10 + 5 + 3 + 10 + 2 + 9 + 11 + 8 | Solar, baterias, rede elétrica e as chamadas do cliente |

Os {{fact:swift_tests:ARMOR-IOS-CONTROL}} testes usam dados de um servidor real. O `tools/ios_lint.py` passa sem Mac: 133 ficheiros Swift, 1793 frases em 8 línguas, 86 caminhos do servidor. Nenhum teste corre num dispositivo.""",
      "build": "O projeto Xcode gera-se a partir de `project.yml` com o XcodeGen: escolhe uma equipa de assinatura, junta o ícone da app a `App/Resources/Assets.xcassets/AppIcon.appiconset` e, para push, o `GoogleService-Info.plist` da instalação. Nunca foi compilado no Xcode.",
      "troubleshooting": r"""| Vê | Porque | Faça |
|---|---|---|
| A ligação é recusada e és avisado | A chave do certificado da instalação mudou | Emparelha de novo com o QR do Studio se o mudaste de propósito |
| Nenhum dos dois endereços responde | Endereço errado, sem rede, ou http para um sítio fora de casa (recusado: a palavra-passe não é enviada em claro) | Verifica os dois endereços; usa https fora de casa |
| `wrong_pin`, `pin_locked`, `pin_not_set` | O servidor recusa o PIN de desarmar; a app mostra o código na tua língua | Escreve o PIN de novo ou espera o fim do bloqueio; define-o no Studio |""",
      "structure": structure("pt", "ARMOR-IOS-CONTROL"),
      "roadmap": r"""**Limites conhecidos hoje**

* Nada correu num iPhone: os ecrãs SwiftUI não foram compilados no Xcode; o Face ID, o Keychain, as regras de certificado, a câmara em direto, os sons dos avisos, a voz e o push via Firebase não foram testados.
* Só as regras (`ArmorCore`) estão testadas, e só em Linux.
* A app não vigia em segundo plano: o iOS não deixa uma app fechada consultar o servidor.

**A seguir**

* Compilar os ecrãs no Xcode e correr a app num iPhone contra a bancada de testes CM5.
* Experimentar o Face ID, o Keychain, as regras de certificado, a câmara em direto e o push.""",
    },
  },
}

# the arming modes of the server, in the eight languages
from typing import Any

ARMING_BULLET = {'en': '**Arming modes of the server (Away, Home, Night):** while the server has the arming modes on (Studio, Configuration > Security), the arm button of the status screen opens a picker to arm in a mode, switch between them or disarm; a mode with nothing assigned asks to be confirmed, a change to a mode that defends less asks for the PIN like a disarm, and the status shows the mode in force. Arming from disarmed first runs the check before arming, as a plain arm does. With the modes off the app arms and disarms as before. It follows the Android app; the code and its tests are written and were not compiled or tried on an iPhone.', 'es': '**Modos de armado del servidor (Fuera, En casa, Noche):** mientras el servidor tiene los modos de armado activados (Studio, Configuración > Seguridad), el botón de armar de la pantalla de estado abre un selector para armar en un modo, cambiar de uno a otro o desarmar; un modo sin nada asignado pide confirmación, un cambio a un modo que defiende menos pide el PIN como desarmar, y el estado muestra el modo en vigor. Armar desde desarmado ejecuta antes la comprobación previa al armado, como un armado normal. Con los modos apagados la app arma y desarma como antes. Sigue a la app de Android; el código y sus pruebas están escritos y no se compilaron ni se probaron en un iPhone.', 'de': '**Scharfschaltmodi des Servers (Abwesend, Zuhause, Nacht):** Hat der Server die Scharfschaltmodi eingeschaltet (Studio, Konfiguration > Sicherheit), öffnet die Schaltfläche zum Scharfschalten auf dem Statusbildschirm eine Auswahl, um in einem Modus scharf zu schalten, zu wechseln oder unscharf zu schalten; ein Modus ohne Zuweisung verlangt eine Bestätigung, ein Wechsel zu einem Modus mit weniger Schutz verlangt die PIN wie das Unscharfschalten, und der Status zeigt den aktiven Modus. Das Scharfschalten aus dem unscharfen Zustand führt zuerst die Prüfung vor dem Scharfschalten aus, wie ein einfaches Scharfschalten. Bei ausgeschalteten Modi schaltet die App wie bisher scharf und unscharf. Sie folgt der Android-App; der Code und seine Tests sind geschrieben und wurden weder kompiliert noch auf einem iPhone ausprobiert.', 'fr': "**Modes d'armement du serveur (Absent, À la maison, Nuit) :** quand le serveur a les modes d'armement activés (Studio, Configuration > Sécurité), le bouton d'armement de l'écran d'état ouvre un sélecteur pour armer dans un mode, passer de l'un à l'autre ou désarmer ; un mode sans rien d'attribué demande une confirmation, un passage à un mode qui protège moins demande le PIN comme un désarmement, et l'état montre le mode en vigueur. Armer depuis l'état désarmé exécute d'abord la vérification avant armement, comme un armement simple. Modes éteints, l'application arme et désarme comme avant. Elle suit l'application Android ; le code et ses tests sont écrits et n'ont été ni compilés ni essayés sur un iPhone.", 'it': "**Modalità di inserimento del server (Fuori casa, In casa, Notte):** quando il server ha attive le modalità di inserimento (Studio, Configurazione > Sicurezza), il pulsante di inserimento della schermata di stato apre un selettore per inserire in una modalità, passare dall'una all'altra o disinserire; una modalità senza nulla di assegnato chiede conferma, un passaggio a una modalità che protegge meno chiede il PIN come disinserire, e lo stato mostra la modalità in vigore. L'inserimento da disinserito esegue prima il controllo prima dell'inserimento, come un inserimento semplice. Con le modalità spente l'app inserisce e disinserisce come prima. Segue l'app Android; il codice e i suoi test sono scritti e non sono stati compilati né provati su un iPhone.", 'ja': '**サーバーの警戒モード（外出・在宅・夜間）:** サーバーで警戒モードが有効（Studio の 設定 > セキュリティ）のとき、状態画面の警戒ボタンがモードの選択画面を開き、モードを選んで警戒したり、切り替えたり、解除したりできます。何も割り当てられていないモードは確認を求め、守る範囲が狭いモードへの切り替えは解除と同じようにPINを求め、状態画面には適用中のモードが表示されます。解除状態からの警戒では、通常の警戒と同じく、先に警戒前の確認を行います。モードがオフならアプリはこれまでどおり警戒と解除だけを行います。 Android アプリに準拠しており、コードとテストは書かれていますが、コンパイルも iPhone での動作確認も行っていません。', 'zh': '**服务器的布防模式（离家、在家、夜间）：** 当服务器启用了布防模式（Studio 的 配置 > 安全）时，状态页的布防按钮会打开选择器，可按模式布防、切换或撤防；未分配任何内容的模式需要确认，切换到保护范围更小的模式需要像撤防一样输入 PIN，状态页会显示当前生效的模式。从撤防状态布防时，与普通布防一样，会先执行布防前检查。模式关闭时，应用的布防和撤防与以往相同。 它与 Android 应用保持一致；代码及其测试已编写，但尚未编译，也未在 iPhone 上试用。', 'pt': '**Modos de armar do servidor (Ausente, Em casa, Noite):** quando o servidor tem os modos de armar ativados (Studio, Configuração > Segurança), o botão de armar do ecrã de estado abre um seletor para armar num modo, mudar de um para outro ou desarmar; um modo sem nada atribuído pede confirmação, uma mudança para um modo que defende menos pede o PIN como desarmar, e o estado mostra o modo em vigor. Armar a partir de desarmado executa primeiro a verificação antes de armar, como um armar normal. Com os modos desligados a app arma e desarma como antes. Segue a app Android; o código e os seus testes estão escritos e não foram compilados nem experimentados num iPhone.'}
_text: dict[str, Any] = TEXT
for _lg, _bullet in ARMING_BULLET.items():
    _text[_lg]["body"]["overview"] = _text[_lg]["body"]["overview"].rstrip("\n") + "\n* " + _bullet

# solar, batteries and the electrical network, in the eight languages
EQUIPMENT_BULLET = {'en': '**Solar, batteries and the electrical network, for administrators and operators:** More > Solar shows the sums (sun, consumption, state of charge, grid) and every inverter and battery with its numbers, cells, counters and event log; More > Electrical shows the grid input, the circuits and the DC buses with the transfer switches; More > Battery maintenance (administrators only) offers the simple operations on a Pylontech battery in two steps (the node checks, the screen shows exactly what will be done, and it is written only after the serial number is typed again). Screens ask again every few seconds, at a pace kept in a configuration file. It follows the Android app; the code and its tests are written and were not compiled or tried on an iPhone. Each battery module shows its state in icon, word and colour and every one of its cells (voltage and bar), with a soft pulse on a fault that stays still with Reduce Motion.', 'es': '**Solar, baterías y red eléctrica, para administradores y operadores:** Más > Solar muestra las sumas (sol, consumo, estado de carga, red) y cada inversor y batería con sus números, celdas, contadores y registro de eventos; Más > Eléctrica muestra la entrada de red, los circuitos y los buses de continua con las conmutaciones; Más > Mantenimiento de baterías (solo administradores) ofrece las operaciones sencillas sobre una batería Pylontech en dos pasos (el nodo comprueba, la pantalla muestra exactamente lo que se hará y solo se escribe tras teclear de nuevo el número de serie). Las pantallas preguntan de nuevo cada pocos segundos, a un ritmo guardado en un fichero de configuración. Sigue a la app de Android; el código y sus pruebas están escritos y no se compilaron ni se probaron en un iPhone. Cada módulo de batería muestra su estado en icono, palabra y color y todas sus celdas (tensión y barra), con un parpadeo suave en los fallos que queda quieto con Reducir movimiento.', 'de': '**Solar, Batterien und Stromnetz, für Administratoren und Bediener:** Mehr > Solar zeigt die Summen (Sonne, Verbrauch, Ladezustand, Netz) und jeden Wechselrichter und jede Batterie mit Werten, Zellen, Zählern und Ereignisprotokoll; Mehr > Elektrisch zeigt den Netzeingang, die Stromkreise und die Gleichstromschienen mit den Umschaltern; Mehr > Batteriewartung (nur Administratoren) bietet die einfachen Vorgänge an einer Pylontech-Batterie in zwei Schritten (der Knoten prüft, der Bildschirm zeigt genau, was geschehen wird, und geschrieben wird erst, nachdem die Seriennummer erneut eingegeben wurde). Die Bildschirme fragen alle paar Sekunden erneut, in einem Takt aus einer Konfigurationsdatei. Sie folgt der Android-App; der Code und seine Tests sind geschrieben und wurden weder kompiliert noch auf einem iPhone ausprobiert. Jedes Batteriemodul zeigt seinen Zustand als Symbol, Wort und Farbe und all seine Zellen (Spannung und Balken), mit sanftem Blinken bei einer Störung, das bei reduzierter Bewegung stillsteht.', 'fr': "**Solaire, batteries et réseau électrique, pour les administrateurs et les opérateurs :** Plus > Solaire montre les totaux (soleil, consommation, état de charge, réseau) et chaque onduleur et batterie avec ses valeurs, cellules, compteurs et journal d'événements ; Plus > Électrique montre l'entrée réseau, les circuits et les bus continu avec les commutateurs ; Plus > Maintenance des batteries (administrateurs seulement) propose les opérations simples sur une batterie Pylontech en deux étapes (le nœud vérifie, l'écran montre exactement ce qui sera fait, et l'écriture n'a lieu qu'après avoir saisi à nouveau le numéro de série). Les écrans interrogent de nouveau toutes les quelques secondes, à un rythme gardé dans un fichier de configuration. Elle suit l'application Android ; le code et ses tests sont écrits et n'ont été ni compilés ni essayés sur un iPhone. Chaque module de batterie montre son état en icône, mot et couleur et toutes ses cellules (tension et barre), avec un clignotement doux en cas de défaut qui reste fixe avec Réduire les animations.", 'it': "**Solare, batterie e rete elettrica, per amministratori e operatori:** Altro > Solare mostra i totali (sole, consumo, stato di carica, rete) e ogni inverter e batteria con i suoi valori, celle, contatori e registro eventi; Altro > Elettrica mostra l'ingresso di rete, i circuiti e i bus in continua con i commutatori; Altro > Manutenzione delle batterie (solo amministratori) offre le operazioni semplici su una batteria Pylontech in due passi (il nodo controlla, la schermata mostra esattamente cosa verrà fatto e si scrive solo dopo aver digitato di nuovo il numero di serie). Le schermate chiedono di nuovo ogni pochi secondi, con un ritmo tenuto in un file di configurazione. Segue l'app Android; il codice e i suoi test sono scritti e non sono stati compilati né provati su un iPhone. Ogni modulo di batteria mostra il suo stato in icona, parola e colore e tutte le sue celle (tensione e barra), con un lampeggio leggero in caso di guasto che resta fermo con Riduci movimento.", 'ja': '**管理者とオペレーター向けの太陽光、バッテリー、電力網:** その他 > 太陽光 には合計（太陽、消費、充電状態、系統）と、各インバーターとバッテリーの値、セル、カウンター、イベントログが表示されます。その他 > 電気 には系統入力、回路、切替スイッチ付きの直流バスが表示されます。その他 > バッテリーメンテナンス（管理者のみ）では、Pylontech バッテリーの簡単な操作を2段階で行います（ノードが確認し、画面が実行内容を正確に示し、シリアル番号を再入力した後にのみ書き込みます）。画面は数秒ごとに再取得し、その間隔は設定ファイルに保存されています。Android アプリに準拠しており、コードとテストは書かれていますが、コンパイルも iPhone での動作確認も行っていません。バッテリーの各モジュールは状態をアイコン・言葉・色で示し、すべてのセルを電圧とバーで表示します。故障時は穏やかに点滅し、「視差効果を減らす」が有効なら静止します。', 'zh': '**面向管理员和操作员的太阳能、电池和电网：** 更多 > 太阳能 显示汇总（太阳、用电、充电状态、电网）以及每台逆变器和电池的数值、电芯、计数器和事件日志；更多 > 电气 显示电网输入、回路以及带切换开关的直流母线；更多 > 电池维护（仅管理员）分两步提供对 Pylontech 电池的简单操作（节点检查，屏幕准确显示将要执行的内容，重新输入序列号后才会写入）。各屏幕每隔几秒重新查询，间隔保存在配置文件中。它与 Android 应用保持一致；代码及其测试已编写，但尚未编译，也未在 iPhone 上试用。每个电池模块以图标、文字和颜色显示状态，并显示全部电芯的电压和条形图；故障时柔和闪烁，开启“减弱动态效果”后保持静止。', 'pt': '**Solar, baterias e rede elétrica, para administradores e operadores:** Mais > Solar mostra os totais (sol, consumo, estado de carga, rede) e cada inversor e bateria com os seus valores, células, contadores e registo de eventos; Mais > Elétrica mostra a entrada de rede, os circuitos e os barramentos de corrente contínua com os comutadores; Mais > Manutenção de baterias (só administradores) oferece as operações simples numa bateria Pylontech em dois passos (o nó verifica, o ecrã mostra exatamente o que será feito, e só se escreve depois de voltar a escrever o número de série). Os ecrãs voltam a perguntar a cada poucos segundos, num ritmo guardado num ficheiro de configuração. Segue a app Android; o código e os seus testes estão escritos e não foram compilados nem experimentados num iPhone. Cada módulo de bateria mostra o seu estado em ícone, palavra e cor e todas as suas células (tensão e barra), com um piscar suave nas falhas que fica parado com Reduzir movimento.'}
for _lg, _bullet in EQUIPMENT_BULLET.items():
    _text[_lg]["body"]["overview"] = _text[_lg]["body"]["overview"].rstrip("\n") + "\n* " + _bullet

# weather, network, node finder, services and security, in the eight languages
GROUP2_BULLET = {'en': '**Weather, network, node finder, services and security:** More > Weather shows the weather of a place you choose (now, the rain of the next hour, 48 hours, ten days, air, pollen, sun and moon) with a live rain and cloud radar; only the coordinates of the place leave the phone, and the server is not involved. More > Network shows the internet, the devices, the outages and what changed; the Solar and Electrical screens carry a panel that finds nodes on the network. More > Services lists the programs and field nodes, running or not. More > Security manages the second factor of the account, the open sessions and how the server sees the phone (for administrators also the VPN into the house and the dynamic address; the private key of a device is shown once, never stored, and copying it is off unless the settings allow it). A solar, battery or electrical alarm opens its own screen from its detail. It follows the Android app; the code and its tests are written and were not compiled or tried on an iPhone.', 'es': '**Tiempo, red, buscador de nodos, servicios y seguridad:** Más > Meteorología muestra el tiempo de un lugar que eliges (ahora, la lluvia de la próxima hora, 48 horas, diez días, aire, polen, sol y luna) con un radar de lluvia y nubes en directo; solo sale la coordenada del lugar y el servidor no interviene. Más > Red muestra internet, los dispositivos, los cortes y lo que ha cambiado; las pantallas Solar y Eléctrica llevan un panel que busca nodos en la red. Más > Servicios lista los programas y los nodos de campo, activos o no. Más > Seguridad gestiona el segundo factor de la cuenta, las sesiones abiertas y cómo ve el servidor al móvil (para administradores también la VPN de la casa y la dirección dinámica; la clave privada de un dispositivo se muestra una vez, no se guarda nunca y copiarla está desactivado salvo que los ajustes lo permitan). Una alarma solar, de batería o eléctrica abre su pantalla desde su detalle. Sigue a la app de Android; el código y sus pruebas están escritos y no se compilaron ni se probaron en un iPhone.', 'de': '**Wetter, Netzwerk, Knotensuche, Dienste und Sicherheit:** Mehr > Wetter zeigt das Wetter eines gewählten Ortes (jetzt, der Regen der nächsten Stunde, 48 Stunden, zehn Tage, Luft, Pollen, Sonne und Mond) mit einem Live-Regen- und Wolkenradar; nur die Koordinaten des Ortes verlassen das Telefon, der Server ist nicht beteiligt. Mehr > Netzwerk zeigt das Internet, die Geräte, die Ausfälle und was sich geändert hat; die Bildschirme Solar und Elektrisch enthalten ein Feld, das Knoten im Netzwerk sucht. Mehr > Dienste listet die Programme und Feldknoten auf, laufend oder nicht. Mehr > Sicherheit verwaltet den zweiten Faktor des Kontos, die offenen Sitzungen und wie der Server das Telefon sieht (für Administratoren auch das VPN ins Haus und die dynamische Adresse; der private Schlüssel eines Geräts wird einmal angezeigt, nie gespeichert, und das Kopieren ist aus, solange die Einstellungen es nicht erlauben). Ein Solar-, Batterie- oder Stromalarm öffnet aus seinem Detail den passenden Bildschirm. Sie folgt der Android-App; der Code und seine Tests sind geschrieben und wurden weder kompiliert noch auf einem iPhone ausprobiert.', 'fr': "**Météo, réseau, recherche de nœuds, services et sécurité :** Plus > Météo montre le temps d'un lieu que vous choisissez (maintenant, la pluie de l'heure suivante, 48 heures, dix jours, air, pollen, soleil et lune) avec un radar de pluie et de nuages en direct ; seules les coordonnées du lieu quittent le téléphone et le serveur n'intervient pas. Plus > Réseau montre internet, les appareils, les coupures et ce qui a changé ; les écrans Solaire et Électrique portent un panneau qui cherche des nœuds sur le réseau. Plus > Services liste les programmes et les nœuds de terrain, actifs ou non. Plus > Sécurité gère le second facteur du compte, les sessions ouvertes et la façon dont le serveur voit le téléphone (pour les administrateurs aussi le VPN de la maison et l'adresse dynamique ; la clé privée d'un appareil est montrée une fois, jamais conservée, et la copier est désactivé sauf si les réglages le permettent). Une alarme solaire, de batterie ou électrique ouvre son écran depuis son détail. Elle suit l'application Android ; le code et ses tests sont écrits et n'ont été ni compilés ni essayés sur un iPhone.", 'it': "**Meteo, rete, ricerca di nodi, servizi e sicurezza:** Altro > Meteo mostra il tempo di un luogo scelto (adesso, la pioggia dell'ora successiva, 48 ore, dieci giorni, aria, polline, sole e luna) con un radar di pioggia e nuvole in diretta; solo le coordinate del luogo lasciano il telefono e il server non interviene. Altro > Rete mostra internet, i dispositivi, le interruzioni e ciò che è cambiato; le schermate Solare ed Elettrica hanno un pannello che cerca nodi sulla rete. Altro > Servizi elenca i programmi e i nodi di campo, attivi o no. Altro > Sicurezza gestisce il secondo fattore dell'account, le sessioni aperte e come il server vede il telefono (per gli amministratori anche la VPN di casa e l'indirizzo dinamico; la chiave privata di un dispositivo si mostra una volta, non viene mai conservata e copiarla è disattivato salvo che le impostazioni lo permettano). Un allarme solare, di batteria o elettrico apre la sua schermata dal dettaglio. Segue l'app Android; il codice e i suoi test sono scritti e non sono stati compilati né provati su un iPhone.", 'ja': '**天気、ネットワーク、ノード検索、サービス、セキュリティ:** その他 > 天気 は選んだ場所の天気（現在、次の1時間の雨、48時間、10日間、空気、花粉、太陽と月）をライブの雨雲レーダーとともに表示します。電話から出るのは場所の座標だけで、サーバーは関与しません。その他 > ネットワーク はインターネット、機器、停止、変更点を表示し、太陽光と電気の画面にはネットワーク上のノードを探すパネルがあります。その他 > サービス は稼働中かどうかを問わずプログラムとフィールドノードを一覧します。その他 > セキュリティ ではアカウントの第2要素、開いているセッション、サーバーから見た電話の状態を管理します（管理者は家への VPN と動的アドレスも扱えます。機器の秘密鍵は一度だけ表示され、保存されず、設定で許可しない限りコピーもできません）。太陽光、バッテリー、電気のアラームは詳細から該当の画面を開きます。Android アプリに準拠しており、コードとテストは書かれていますが、コンパイルも iPhone での動作確認も行っていません。', 'zh': '**天气、网络、节点查找、服务和安全：** 更多 > 天气 显示你所选地点的天气（当前、下一小时的降雨、48 小时、十天、空气、花粉、太阳和月亮），并带有实时降雨和云层雷达；只有地点的坐标会离开手机，服务器不参与。更多 > 网络 显示互联网、设备、中断和变化；太阳能和电气界面带有在网络上查找节点的面板。更多 > 服务 列出程序和现场节点，无论是否运行。更多 > 安全 管理账户的第二因素、已打开的会话以及服务器如何看待手机（管理员还可管理通往家里的 VPN 和动态地址；设备的私钥只显示一次、从不保存，除非设置允许，否则无法复制）。太阳能、电池或电气警报可从其详情打开对应界面。它与 Android 应用保持一致；代码及其测试已编写，但尚未编译，也未在 iPhone 上试用。', 'pt': '**Tempo, rede, procura de nós, serviços e segurança:** Mais > Meteorologia mostra o tempo de um lugar que escolhe (agora, a chuva da próxima hora, 48 horas, dez dias, ar, pólen, sol e lua) com um radar de chuva e nuvens em direto; só sai do telemóvel a coordenada do lugar e o servidor não intervém. Mais > Rede mostra a internet, os dispositivos, os cortes e o que mudou; os ecrãs Solar e Elétrica têm um painel que procura nós na rede. Mais > Serviços lista os programas e os nós de campo, ativos ou não. Mais > Segurança gere o segundo fator da conta, as sessões abertas e como o servidor vê o telemóvel (para administradores também a VPN da casa e o endereço dinâmico; a chave privada de um dispositivo mostra-se uma vez, nunca fica guardada e copiá-la está desativado, salvo se as definições o permitirem). Um alarme solar, de bateria ou elétrico abre o seu ecrã a partir do detalhe. Segue a app Android; o código e os seus testes estão escritos e não foram compilados nem experimentados num iPhone.'}
for _lg, _bullet in GROUP2_BULLET.items():
    _text[_lg]["body"]["overview"] = _text[_lg]["body"]["overview"].rstrip("\n") + "\n* " + _bullet

# the status count, the alarm window, the camera from a notice, the widget and the trusted phone, in the eight languages (the same as the Android app)
MOBILE_PARITY_BULLETS = [
    {
        "en": "**The whole system on the status screen, and a window for alarms:** the status screen counts the nodes of every kind (radar, solar, electrical, alarm panel, wall panel), not only the radar nodes of the live stream, and a tap opens their health; while an alarm waits for a person a banner pulses over every screen but the alarms (red and fast for a critical one, amber for the rest, still when the phone is set for less motion), says which alarm is the worst and how many wait, and lets you open the alarms, confirm from the banner or close it until another alarm arrives. The phone also tells the server the language of the app when it registers for push, so the notice is written in it. It follows the Android app; the code and its tests are written and were not tried on an iPhone.",
        "es": "**Todo el sistema en la pantalla de estado y una ventana para las alarmas:** la pantalla de estado cuenta los nodos de todos los tipos (radar, solar, eléctrico, central de alarma, panel de pared), no solo los nodos de radar del flujo en vivo, y al tocarla se abre su salud; mientras una alarma espera a una persona, un aviso pulsa sobre todas las pantallas menos las alarmas (rojo y rápido si es crítica, ámbar en las demás, quieto si el teléfono pide menos movimiento), dice cuál es la peor alarma y cuántas esperan, y deja abrir las alarmas, confirmar desde el aviso o cerrarlo hasta que llegue otra alarma. El teléfono también le dice al servidor el idioma de la app al registrarse para el push, de modo que el aviso llegue escrito en él. Sigue a la app de Android; el código y sus pruebas están escritos y no se probaron en un iPhone.",
        "de": "**Das ganze System auf dem Statusbildschirm und ein Fenster für Alarme:** Der Statusbildschirm zählt die Knoten aller Arten (Radar, Solar, Elektrisch, Alarmzentrale, Wandpanel), nicht nur die Radarknoten des Live-Stroms, und ein Tippen öffnet ihre Gesundheit; solange ein Alarm auf eine Person wartet, pulsiert ein Banner über allen Bildschirmen außer den Alarmen (rot und schnell bei einem kritischen, gelb bei den übrigen, ruhig, wenn das Telefon auf weniger Bewegung eingestellt ist), nennt den schlimmsten Alarm und wie viele warten und lässt die Alarme öffnen, vom Banner aus bestätigen oder es schließen, bis ein weiterer Alarm eintrifft. Das Telefon teilt dem Server beim Anmelden für Push auch die Sprache der App mit, damit die Meldung darin geschrieben ist. Sie folgt der Android-App; der Code und seine Tests sind geschrieben und wurden nicht auf einem iPhone ausprobiert.",
        "fr": "**Tout le système sur l'écran d'état, et une fenêtre pour les alarmes :** l'écran d'état compte les nœuds de tous les types (radar, solaire, électrique, centrale d'alarme, panneau mural), pas seulement les nœuds radar du flux en direct, et un appui ouvre leur santé ; tant qu'une alarme attend une personne, une bannière pulse sur tous les écrans sauf les alarmes (rouge et rapide pour une alarme critique, ambre pour les autres, immobile si le téléphone est réglé pour moins de mouvement), dit quelle est la pire alarme et combien attendent, et permet d'ouvrir les alarmes, de confirmer depuis la bannière ou de la fermer jusqu'à l'arrivée d'une autre alarme. Le téléphone indique aussi au serveur la langue de l'application lors de l'enregistrement pour le push, afin que l'avis soit écrit dans cette langue. Elle suit l'application Android ; le code et ses tests sont écrits et n'ont pas été essayés sur un iPhone.",
        "it": "**Tutto il sistema nella schermata di stato e una finestra per gli allarmi:** la schermata di stato conta i nodi di ogni tipo (radar, solare, elettrico, centrale d'allarme, pannello a muro), non solo i nodi radar del flusso in diretta, e un tocco apre il loro stato di salute; finché un allarme aspetta una persona, un banner pulsa su tutte le schermate tranne gli allarmi (rosso e rapido se critico, ambra per gli altri, fermo se il telefono è impostato per meno movimento), dice qual è l'allarme peggiore e quanti aspettano, e permette di aprire gli allarmi, confermare dal banner o chiuderlo fino all'arrivo di un altro allarme. Il telefono comunica inoltre al server la lingua dell'app quando si registra per il push, così l'avviso è scritto in quella lingua. Segue l'app Android; il codice e i suoi test sono scritti e non sono stati provati su un iPhone.",
        "ja": "**状態画面でシステム全体を確認、アラーム用のウィンドウ:** 状態画面は、ライブストリームのレーダーノードだけでなく、あらゆる種類のノード（レーダー、太陽光、電気、警報盤、壁パネル）を数え、タップするとそのヘルスが開きます。アラームが人の対応を待っている間は、アラーム画面以外のすべての画面の上にバナーが点滅し（重大なものは赤で速く、そのほかは琥珀色、端末が動きを減らす設定なら静止）、最も深刻なアラームと待機中の件数を示し、アラームを開く、バナーから確認する、別のアラームが来るまで閉じる、のいずれかができます。端末はプッシュ登録時にアプリの言語もサーバーへ伝えるため、通知はその言語で書かれます。Android アプリに準拠しており、コードとテストは書かれていますが、iPhone での動作確認は行っていません。",
        "zh": "**在状态页查看整个系统，以及警报窗口：** 状态页会统计所有类型的节点（雷达、太阳能、电气、报警主机、壁挂面板），而不只是实时流中的雷达节点，点按即可打开它们的健康状态；当有警报等待人工处理时，横幅会在除警报页以外的所有页面上闪动（严重警报为红色且更快，其余为琥珀色，手机设置为减少动态效果时则保持静止），显示最严重的警报以及等待的数量，并可打开警报、直接在横幅上确认，或关闭它直到出现新的警报。手机在为推送注册时还会把应用的语言告诉服务器，使通知以该语言书写。它与 Android 应用保持一致；代码及其测试已编写，但尚未在 iPhone 上试用。",
        "pt": "**Todo o sistema no ecrã de estado e uma janela para os alarmes:** o ecrã de estado conta os nós de todos os tipos (radar, solar, elétrico, central de alarme, painel de parede), e não só os nós de radar do fluxo em direto, e um toque abre a sua saúde; enquanto um alarme espera por uma pessoa, um aviso pulsa sobre todos os ecrãs exceto os alarmes (vermelho e rápido se for crítico, âmbar nos restantes, parado se o telemóvel estiver definido para menos movimento), diz qual é o pior alarme e quantos esperam, e deixa abrir os alarmes, confirmar a partir do aviso ou fechá-lo até chegar outro alarme. O telemóvel também diz ao servidor o idioma da app ao registar-se para o push, para que o aviso chegue escrito nele. Segue a app Android; o código e os seus testes estão escritos e não foram experimentados num iPhone.",
    },
    {
        "en": "**Open the camera from a notice, and a widget on its way:** a notice about a camera (one that stopped answering, or an alarm a camera raised) carries the action \"Open camera\"; touching it brings the app to the Cameras place with that camera in full screen. What a home-screen widget says (armed, disarmed or no data) is ready in the core in the eight languages, and its source waits in `docs/widget` until a Mac builds it as a target; like the tile of the Android app it only shows and opens the app, it never arms or disarms. It follows the Android app; the code and its tests are written and were not tried on an iPhone.",
        "es": "**Abrir la cámara desde un aviso, y un widget en camino:** un aviso sobre una cámara (una que dejó de responder, o una alarma que levantó una cámara) lleva la acción \"Abrir cámara\"; al tocarla, la app pasa al lugar Cámaras con esa cámara a pantalla completa. Lo que dice un widget de la pantalla de inicio (armado, desarmado o sin datos) está listo en el núcleo en los ocho idiomas, y su código espera en `docs/widget` hasta que un Mac lo construya como destino; igual que el tile de la app de Android, solo muestra y abre la app, nunca arma ni desarma. Sigue a la app de Android; el código y sus pruebas están escritos y no se probaron en un iPhone.",
        "de": "**Die Kamera aus einer Meldung öffnen, und ein Widget in Vorbereitung:** Eine Meldung zu einer Kamera (eine, die nicht mehr antwortet, oder ein von einer Kamera ausgelöster Alarm) trägt die Aktion \"Kamera öffnen\"; ein Tippen bringt die App auf den Ort Kameras mit dieser Kamera im Vollbild. Was ein Widget des Home-Bildschirms sagt (scharf, unscharf oder keine Daten), ist im Kern in den acht Sprachen fertig, und sein Quelltext wartet in `docs/widget`, bis ein Mac ihn als Ziel baut; wie die Kachel der Android-App zeigt es nur an und öffnet die App, es schaltet nie scharf oder unscharf. Sie folgt der Android-App; der Code und seine Tests sind geschrieben und wurden nicht auf einem iPhone ausprobiert.",
        "fr": "**Ouvrir la caméra depuis un avis, et un widget en route :** un avis à propos d'une caméra (une qui ne répond plus, ou une alarme levée par une caméra) porte l'action « Ouvrir la caméra » ; la toucher amène l'application sur l'onglet Caméras avec cette caméra en plein écran. Ce que dit un widget de l'écran d'accueil (armé, désarmé ou pas de données) est prêt dans le noyau dans les huit langues, et son code attend dans `docs/widget` qu'un Mac le construise comme cible ; comme la tuile de l'application Android, il ne fait qu'afficher et ouvrir l'application, il n'arme ni ne désarme jamais. Elle suit l'application Android ; le code et ses tests sont écrits et n'ont pas été essayés sur un iPhone.",
        "it": "**Aprire la telecamera da un avviso, e un widget in arrivo:** un avviso su una telecamera (una che ha smesso di rispondere, o un allarme sollevato da una telecamera) porta l'azione «Apri telecamera»; toccandola l'app passa alla sezione Telecamere con quella telecamera a schermo intero. Ciò che dice un widget della schermata Home (inserito, disinserito o nessun dato) è pronto nel nucleo nelle otto lingue, e il suo sorgente aspetta in `docs/widget` che un Mac lo costruisca come target; come il tile dell'app Android, mostra soltanto e apre l'app, non inserisce né disinserisce mai. Segue l'app Android; il codice e i suoi test sono scritti e non sono stati provati su un iPhone.",
        "ja": "**通知からカメラを開く、そしてウィジェットの準備:** カメラに関する通知（応答しなくなったカメラ、またはカメラが発した警報）には「カメラを開く」操作が付き、タップするとアプリがカメラの場所に移動し、そのカメラを全画面で表示します。ホーム画面のウィジェットが示す内容（警戒中・解除中・データなし）は8言語でコアに用意済みで、そのソースは Mac がターゲットとしてビルドするまで `docs/widget` に置かれています。Android アプリのタイルと同じく、表示してアプリを開くだけで、警戒も解除もしません。Android アプリに準拠しており、コードとテストは書かれていますが、iPhone での動作確認は行っていません。",
        "zh": "**从通知打开摄像头，以及即将到来的小组件：** 关于摄像头的通知（不再响应的摄像头，或由摄像头触发的警报）带有“打开摄像头”操作；点按后应用会切换到摄像头页面并全屏显示该摄像头。主屏幕小组件所显示的内容（已布防、已撤防或无数据）已在核心库中以八种语言准备好，其源码放在 `docs/widget`，等待有 Mac 将其构建为目标；与 Android 应用的快捷设置磁贴一样，它只显示并打开应用，从不布防或撤防。它与 Android 应用保持一致；代码及其测试已编写，但尚未在 iPhone 上试用。",
        "pt": "**Abrir a câmara a partir de um aviso, e um widget a caminho:** um aviso sobre uma câmara (uma que deixou de responder, ou um alarme levantado por uma câmara) traz a ação \"Abrir câmara\"; ao tocar, a app passa ao separador Câmaras com essa câmara em ecrã inteiro. O que diz um widget do ecrã inicial (armado, desarmado ou sem dados) está pronto no núcleo nos oito idiomas, e o seu código espera em `docs/widget` até um Mac o construir como alvo; tal como o atalho da app Android, só mostra e abre a app, nunca arma nem desarma. Segue a app Android; o código e os seus testes estão escritos e não foram experimentados num iPhone.",
    },
    {
        "en": "**A trusted phone, off until you turn it on:** when the administrator allows it in Studio, a switch in More > Lock with the phone makes the phone create a key pair inside the Secure Enclave (it cannot be exported and works only while the phone is unlocked), register the public half with the server and renew the session by signing a one-time challenge instead of asking for the password and the code again. A phone the server no longer knows forgets its id, a locked phone tries again later, and turning the switch off or signing out makes the server forget the phone. It follows the Android app; the rules are tested with a fake server and a fake key, and the Secure Enclave itself was not tried on an iPhone.",
        "es": "**Un teléfono de confianza, apagado hasta que lo actives:** cuando el administrador lo permite en Studio, un interruptor en Más > Bloqueo con el teléfono hace que el teléfono cree un par de claves dentro del Secure Enclave (no se puede exportar y solo funciona con el teléfono desbloqueado), registre la mitad pública en el servidor y renueve la sesión firmando un reto de un solo uso en lugar de pedir otra vez la contraseña y el código. Un teléfono que el servidor ya no conoce olvida su id, un teléfono bloqueado lo intenta más tarde, y apagar el interruptor o cerrar la sesión hace que el servidor olvide el teléfono. Sigue a la app de Android; las reglas se prueban con un servidor falso y una clave falsa, y el Secure Enclave en sí no se probó en un iPhone.",
        "de": "**Ein vertrauenswürdiges Telefon, aus, bis du es einschaltest:** Erlaubt der Administrator es in Studio, lässt ein Schalter unter Mehr > Sperre mit dem Telefon das Telefon ein Schlüsselpaar im Secure Enclave erzeugen (es lässt sich nicht exportieren und funktioniert nur bei entsperrtem Telefon), die öffentliche Hälfte beim Server registrieren und die Sitzung durch Signieren einer einmaligen Herausforderung erneuern, statt erneut nach Passwort und Code zu fragen. Ein Telefon, das der Server nicht mehr kennt, vergisst seine Kennung, ein gesperrtes Telefon versucht es später erneut, und das Ausschalten des Schalters oder das Abmelden lässt den Server das Telefon vergessen. Sie folgt der Android-App; die Regeln sind mit einem falschen Server und einem falschen Schlüssel getestet, und das Secure Enclave selbst wurde nicht auf einem iPhone ausprobiert.",
        "fr": "**Un téléphone de confiance, désactivé jusqu'à ce que tu l'actives :** quand l'administrateur l'autorise dans Studio, un interrupteur dans Plus > Verrouillage avec le téléphone fait créer au téléphone une paire de clés dans le Secure Enclave (elle ne peut pas être exportée et ne fonctionne que téléphone déverrouillé), enregistrer la moitié publique auprès du serveur et renouveler la session en signant un défi à usage unique au lieu de redemander le mot de passe et le code. Un téléphone que le serveur ne connaît plus oublie son identifiant, un téléphone verrouillé réessaie plus tard, et désactiver l'interrupteur ou se déconnecter fait oublier le téléphone par le serveur. Elle suit l'application Android ; les règles sont testées avec un faux serveur et une fausse clé, et le Secure Enclave lui-même n'a pas été essayé sur un iPhone.",
        "it": "**Un telefono fidato, spento finché non lo accendi:** quando l'amministratore lo consente in Studio, un interruttore in Altro > Blocco con il telefono fa creare al telefono una coppia di chiavi nel Secure Enclave (non si può esportare e funziona solo a telefono sbloccato), registrare la metà pubblica sul server e rinnovare la sessione firmando una sfida monouso invece di chiedere di nuovo la password e il codice. Un telefono che il server non conosce più dimentica il suo identificativo, un telefono bloccato riprova più tardi, e spegnere l'interruttore o uscire fa dimenticare il telefono al server. Segue l'app Android; le regole sono provate con un server finto e una chiave finta, e il Secure Enclave in sé non è stato provato su un iPhone.",
        "ja": "**信頼済みの電話、オンにするまでオフ:** 管理者が Studio で許可すると、その他 > 電話でロック のスイッチにより、電話は Secure Enclave の中にキーペアを作り（書き出しはできず、電話のロック解除中だけ使えます）、公開鍵の半分をサーバーに登録し、パスワードとコードを再び尋ねる代わりに、一度きりのチャレンジに署名してセッションを更新します。サーバーがもう知らない電話は自分の ID を忘れ、ロック中の電話は後でもう一度試し、スイッチをオフにするかサインアウトするとサーバーはその電話を忘れます。Android アプリに準拠しており、規則は偽のサーバーと偽の鍵でテストされ、Secure Enclave 自体は iPhone で試していません。",
        "zh": "**受信任的手机，开启前默认关闭：** 当管理员在 Studio 中允许时，更多 > 用手机锁定 中的开关会让手机在安全隔区（Secure Enclave）内生成一对密钥（无法导出，且仅在手机解锁时可用），把公钥一半注册到服务器，并通过签署一次性挑战来续期会话，而不必再次询问密码和验证码。服务器不再认识的手机会忘记自己的编号，已锁定的手机稍后重试，关闭开关或退出登录会让服务器忘记该手机。它与 Android 应用保持一致；规则用假的服务器和假的密钥测试，安全隔区本身尚未在 iPhone 上试用。",
        "pt": "**Um telemóvel de confiança, desligado até o ligares:** quando o administrador o permite no Studio, um interruptor em Mais > Bloqueio com o telemóvel faz o telemóvel criar um par de chaves dentro do Secure Enclave (não pode ser exportada e só funciona com o telemóvel desbloqueado), registar a metade pública no servidor e renovar a sessão assinando um desafio de utilização única em vez de pedir de novo a palavra-passe e o código. Um telemóvel que o servidor já não conhece esquece o seu id, um telemóvel bloqueado tenta mais tarde, e desligar o interruptor ou terminar a sessão faz o servidor esquecer o telemóvel. Segue a app Android; as regras são testadas com um servidor falso e uma chave falsa, e o próprio Secure Enclave não foi experimentado num iPhone.",
    },
]
for _entry in MOBILE_PARITY_BULLETS:
    for _lg, _text_of in _entry.items():
        _text[_lg]["body"]["overview"] = _text[_lg]["body"]["overview"].rstrip("\n") + "\n* " + _text_of


# the alarms on an Apple Watch (off by default), in the eight languages
WATCH_BULLET = {
    "en": "**The alarms on an Apple Watch, off by default:** a switch in the settings of the voice of the alarms sends the notices you would see (only the title and the text, never one you chose to hide) to a paired watch that runs the Apple Watch app of ARMOR-WATCH, which can confirm an alarm with one tap; the phone acts on that confirmation only for an alert it sent a moment ago, once, with its own session. The messages are the ones of the contract of ARMOR-WATCH, the same the Android app sends to a Wear OS watch, and are tested on a Mac in CI; the Apple Watch app travels inside this app (the Xcode project embeds it and CI builds both for the simulator), and none of it has run with a real watch.",
    "es": "**Las alarmas en un Apple Watch, apagadas por defecto:** un interruptor en los ajustes de la voz de las alarmas envía los avisos que verías (solo el título y el texto, nunca uno que hayas elegido ocultar) a un reloj emparejado que ejecuta la app del Apple Watch de ARMOR-WATCH, que puede confirmar una alarma con un toque; el móvil solo actúa sobre esa confirmación para una alerta que envió hace un momento, una vez y con su propia sesión. Los mensajes son los del contrato de ARMOR-WATCH, los mismos que la app Android envía a un reloj Wear OS, y se prueban en un Mac en CI; la app del Apple Watch viaja dentro de esta app (el proyecto de Xcode la incrusta y la CI compila las dos para el simulador) y nada ha corrido con un reloj real.",
    "de": "**Die Alarme auf einer Apple Watch, standardmäßig aus:** Ein Schalter in den Einstellungen der Alarmstimme schickt die Meldungen, die du sehen würdest (nur Titel und Text, nie eine, die du ausgeblendet hast), an eine gekoppelte Uhr mit der Apple-Watch-App von ARMOR-WATCH, die einen Alarm mit einem Tipp bestätigen kann; das Telefon handelt nach dieser Bestätigung nur für einen Alarm, den es gerade gesendet hat, einmal und mit seiner eigenen Sitzung. Die Nachrichten sind die des Vertrags von ARMOR-WATCH, dieselben, die die Android-App an eine Wear-OS-Uhr sendet, und werden in CI auf einem Mac getestet; die Apple-Watch-App steckt in dieser App (das Xcode-Projekt bettet sie ein und CI baut beide für den Simulator), und nichts davon lief je mit einer echten Uhr.",
    "fr": "**Les alarmes sur une Apple Watch, désactivées par défaut :** un interrupteur dans les réglages de la voix des alarmes envoie les avis que tu verrais (seulement le titre et le texte, jamais un avis que tu as choisi de masquer) à une montre appairée qui exécute l'app Apple Watch d'ARMOR-WATCH, laquelle peut confirmer une alarme d'un toucher ; le téléphone n'agit sur cette confirmation que pour une alerte qu'il vient d'envoyer, une fois, avec sa propre session. Les messages sont ceux du contrat d'ARMOR-WATCH, les mêmes que l'app Android envoie à une montre Wear OS, et sont testés sur un Mac en CI ; l'app Apple Watch voyage dans cette app (le projet Xcode l'intègre et la CI compile les deux pour le simulateur), et rien de tout cela n'a jamais tourné avec une vraie montre.",
    "it": "**Gli allarmi su un Apple Watch, spenti per impostazione predefinita:** un interruttore nelle impostazioni della voce degli allarmi invia gli avvisi che vedresti (solo il titolo e il testo, mai uno che hai scelto di nascondere) a un orologio associato che esegue l'app Apple Watch di ARMOR-WATCH, il quale può confermare un allarme con un tocco; il telefono agisce su quella conferma solo per un avviso appena inviato, una volta, con la propria sessione. I messaggi sono quelli del contratto di ARMOR-WATCH, gli stessi che l'app Android invia a un orologio Wear OS, e sono provati su un Mac in CI; l'app Apple Watch viaggia dentro questa app (il progetto Xcode la incorpora e la CI compila entrambe per il simulatore) e nulla è mai stato eseguito con un orologio reale.",
    "ja": "**Apple Watch でのアラーム（既定ではオフ）:** アラームの音声の設定にあるスイッチで、あなたが見る通知（タイトルと本文のみ。非表示にした通知は送りません）を、ARMOR-WATCH の Apple Watch アプリを実行するペアリング済みウォッチに送ります。ウォッチではタップ 1 回でアラームを確認できます。iPhone はこの確認を、直前に自分が送ったアラートに対して 1 回だけ、自分のセッションで処理します。メッセージは ARMOR-WATCH の契約どおりで、Android アプリが Wear OS ウォッチに送るものと同じです。CI の Mac でテストされています。Apple Watch アプリはこのアプリの中に入っており（Xcode プロジェクトが埋め込み、CI が両方をシミュレーター向けにビルド）、実機のウォッチではまだ何も動かしていません。",
    "zh": "**Apple Watch 上的警报，默认关闭：** 警报语音设置中的开关会把你会看到的通知（只有标题和正文，你选择隐藏的绝不发送）发送到已配对、运行 ARMOR-WATCH 的 Apple Watch 应用的手表，手表可以轻点一下确认警报；iPhone 只对自己刚刚发送的警报处理这一确认，仅一次，并使用自己的会话。消息采用 ARMOR-WATCH 契约，与 Android 应用发送给 Wear OS 手表的相同，并已在 CI 的 Mac 上测试；Apple Watch 应用包含在这个应用内（Xcode 工程将其嵌入，CI 针对模拟器构建两者），尚未在真实手表上运行。",
    "pt": "**Os alarmes num Apple Watch, desligados por defeito:** um interruptor nas definições da voz dos alarmes envia os avisos que verias (só o título e o texto, nunca um que tenhas escolhido ocultar) para um relógio emparelhado que corre a app do Apple Watch do ARMOR-WATCH, o qual pode confirmar um alarme com um toque; o telemóvel só age sobre essa confirmação para um alerta que acabou de enviar, uma vez e com a sua própria sessão. As mensagens são as do contrato do ARMOR-WATCH, as mesmas que a app Android envia a um relógio Wear OS, e são testadas num Mac na CI; a app do Apple Watch segue dentro desta app (o projeto do Xcode incorpora-a e a CI compila as duas para o simulador) e nada correu com um relógio real.",
}
for _lg, _bullet in WATCH_BULLET.items():
    _text[_lg]["body"]["overview"] = _text[_lg]["body"]["overview"].rstrip("\n") + "\n* " + _bullet

# the solar charts of the history the server keeps, in the eight languages
SOLAR_CHARTS_BULLET = {
    'en': '**Solar charts that fold away:** the Solar screen draws the history ARMOR-SERVER keeps of the whole bank, each pack, each battery and its cells, and each inverter, from 1 hour to 30 days, in sections the phone remembers. Built and tested by the CI only; not run on an iPhone.',
    'es': '**Gráficas solares que se pliegan:** la pantalla Solar dibuja el histórico que guarda ARMOR-SERVER del banco completo, de cada pack, de cada batería y sus celdas y de cada inversor, de 1 hora a 30 días, en secciones que el teléfono recuerda. Compilado y probado solo por la integración continua; no se ha ejecutado en un iPhone.',
    'de': '**Solardiagramme zum Einklappen:** Der Solar-Bildschirm zeichnet den Verlauf, den ARMOR-SERVER für die ganze Batteriebank, jeden Stack, jede Batterie mit ihren Zellen und jeden Wechselrichter speichert, von 1 Stunde bis 30 Tage, in Abschnitten, die sich das Telefon merkt. Nur von der CI gebaut und getestet; nicht auf einem iPhone gelaufen.',
    'fr': "**Des graphiques solaires repliables :** l'écran Solaire dessine l'historique qu'ARMOR-SERVER conserve du parc complet, de chaque pack, de chaque batterie et de ses cellules et de chaque onduleur, de 1 heure à 30 jours, en sections que le téléphone mémorise. Compilé et testé uniquement par l'intégration continue ; jamais lancé sur un iPhone.",
    'it': "**Grafici solari richiudibili:** la schermata Solare disegna lo storico che ARMOR-SERVER conserva dell'intero banco, di ogni pacco, di ogni batteria con le sue celle e di ogni inverter, da 1 ora a 30 giorni, in sezioni che il telefono ricorda. Compilato e provato solo dalla CI; non eseguito su un iPhone.",
    'ja': '**折りたためる太陽光グラフ：** ソーラー画面は、ARMOR-SERVERが保存するバンク全体、各スタック、各バッテリーとそのセル、各インバーターの履歴を1時間から30日まで描きます。各セクションの開閉は端末が記憶します。CIでのビルドとテストのみで、iPhoneでは実行していません。',
    'zh': '**可折叠的光伏图表：** 光伏页面按 1 小时到 30 天绘制 ARMOR-SERVER 保存的整个电池组、每个电池包、每块电池及其单体和每台逆变器的历史记录，各区域的展开状态由手机记住。仅经 CI 构建和测试，尚未在 iPhone 上运行。',
    'pt': '**Gráficos solares que se recolhem:** o ecrã Solar desenha o histórico que o ARMOR-SERVER guarda do banco completo, de cada pack, de cada bateria e das suas células e de cada inversor, de 1 hora a 30 dias, em secções que o telemóvel memoriza. Compilado e testado apenas pela CI; não foi executado num iPhone.',
}
for _lg, _bullet in SOLAR_CHARTS_BULLET.items():
    _text[_lg]["body"]["overview"] = _text[_lg]["body"]["overview"].rstrip("\n") + "\n* " + _bullet


# how to get the app without an Apple Developer account: the manual unsigned-build workflow and signing the IPA oneself
UNSIGNED_NOTE = {
    "en": "**An iPhone without an Apple Developer account:** the manual workflow *iOS unsigned build* (Actions > Run workflow) builds the app for the simulator and packs an IPA with no signature; both are kept as artifacts, with their SHA-256 in the summary of the run. Download the IPA, check its checksum and sign it yourself with your Apple ID in AltStore or Sideloadly (My Apps > + > the IPA): the signature lasts 7 days and is renewed from the same tool, and push notifications do not work in a build signed that way. None of this has run on a real iPhone.",
    "es": "**Un iPhone sin cuenta de Apple Developer:** el workflow manual *iOS unsigned build* (Actions > Run workflow) compila la app para el simulador y empaqueta un IPA sin firma; los dos quedan como artefactos, con su SHA-256 en el resumen de la ejecución. Descarga el IPA, comprueba su suma y fírmalo tú con tu Apple ID en AltStore o Sideloadly (My Apps > + > el IPA): la firma dura 7 días y se renueva desde la misma herramienta, y las notificaciones push no funcionan en una compilación firmada así. Nada de esto se ha ejecutado en un iPhone real.",
    "de": "**Ein iPhone ohne Apple-Developer-Konto:** Der manuelle Workflow *iOS unsigned build* (Actions > Run workflow) baut die App für den Simulator und packt eine IPA ohne Signatur; beide bleiben als Artefakte erhalten, ihre SHA-256 steht in der Zusammenfassung des Laufs. Lade die IPA herunter, prüfe ihre Prüfsumme und signiere sie selbst mit deiner Apple-ID in AltStore oder Sideloadly (My Apps > + > die IPA): Die Signatur gilt 7 Tage und wird im selben Werkzeug erneuert; Push-Benachrichtigungen funktionieren in einem so signierten Build nicht. Nichts davon wurde auf einem echten iPhone ausgeführt.",
    "fr": "**Un iPhone sans compte Apple Developer :** le workflow manuel *iOS unsigned build* (Actions > Run workflow) compile l'application pour le simulateur et empaquette un IPA sans signature ; les deux sont conservés comme artefacts, avec leur SHA-256 dans le résumé de l'exécution. Télécharge l'IPA, vérifie sa somme de contrôle et signe-le toi-même avec ton identifiant Apple dans AltStore ou Sideloadly (My Apps > + > l'IPA) : la signature dure 7 jours et se renouvelle depuis le même outil, et les notifications push ne fonctionnent pas dans une version signée ainsi. Rien de cela n'a tourné sur un vrai iPhone.",
    "it": "**Un iPhone senza account Apple Developer:** il workflow manuale *iOS unsigned build* (Actions > Run workflow) compila l'app per il simulatore e impacchetta un IPA senza firma; entrambi restano come artefatti, con il loro SHA-256 nel riepilogo dell'esecuzione. Scarica l'IPA, controlla la sua somma di controllo e firmalo tu con il tuo Apple ID in AltStore o Sideloadly (My Apps > + > l'IPA): la firma dura 7 giorni e si rinnova dallo stesso strumento, e le notifiche push non funzionano in una build firmata così. Niente di tutto questo è stato eseguito su un iPhone reale.",
    "ja": "**Apple Developer アカウントなしの iPhone：** 手動ワークフロー *iOS unsigned build*（Actions > Run workflow）が、シミュレーター向けのアプリをビルドし、署名なしの IPA をまとめます。どちらもアーティファクトとして残り、実行の概要に SHA-256 が表示されます。IPA をダウンロードしてチェックサムを確認し、AltStore または Sideloadly（My Apps > + > IPA）で自分の Apple ID を使って自分で署名してください。署名は 7 日間有効で、同じツールから更新でき、この方法で署名したビルドではプッシュ通知は動作しません。実機の iPhone ではまだ何も実行していません。",
    "zh": "**没有 Apple Developer 账号的 iPhone：** 手动工作流 *iOS unsigned build*（Actions > Run workflow）会为模拟器构建应用，并打包一个未签名的 IPA；两者都作为构件保留，其 SHA-256 显示在运行摘要中。下载 IPA，核对校验和，再用你自己的 Apple ID 在 AltStore 或 Sideloadly 中自行签名（My Apps > + > 该 IPA）：签名有效期 7 天，可在同一工具中续期，以这种方式签名的版本不支持推送通知。以上内容尚未在真实 iPhone 上运行过。",
    "pt": "**Um iPhone sem conta Apple Developer:** o workflow manual *iOS unsigned build* (Actions > Run workflow) compila a app para o simulador e empacota um IPA sem assinatura; os dois ficam como artefactos, com o seu SHA-256 no resumo da execução. Descarrega o IPA, verifica a sua soma de verificação e assina-o tu com o teu Apple ID no AltStore ou no Sideloadly (My Apps > + > o IPA): a assinatura dura 7 dias e renova-se a partir da mesma ferramenta, e as notificações push não funcionam numa compilação assinada assim. Nada disto foi executado num iPhone real.",
}
for _lg, _note in UNSIGNED_NOTE.items():
    _text[_lg]["body"]["quickstart"] = _text[_lg]["body"]["quickstart"].rstrip("\n") + "\n\n" + _note

# the battery service mode (watch and phone), in the eight languages
SERVICE_MODE_BULLET = {
    'en': '**Battery service mode (administrators and operators; not built yet: waiting for a Mac):** More > Battery service mode puts a group in service while a module is taken away for a while, for good, replaced, added or moved to another group or node, so that a group that stops reporting is not taken for broken. You open a session (the module from the list or by its sticker, read with the camera), follow the phases, read the warnings before the first step, answer the questions of the node and register a new battery only by reading its sticker (never typed, and never twice: a serial that is somewhere else is refused). A battery that moves is two linked sessions, and one left on the way is listed and warned of at the top. A battery with no readable serial gets a key you make up, starting with `SYN-`. The Apple Watch is told of every event, and the screen reminds you every hour when the time is over (never an alarm). Nothing is ever sent to a battery.',
    'es': '**Modo mantenimiento de baterías (administradores y operadores; aún sin compilar: a la espera de un Mac):** Más > Modo mantenimiento de baterías pone un grupo en servicio mientras se retira un módulo un tiempo, para siempre, se sustituye, se añade o se mueve a otro grupo o nodo, para que un grupo que deja de informar no se tome por averiado. Abres una sesión (el módulo de la lista o por su pegatina, leída con la cámara), sigues las fases, lees los avisos antes del primer paso, respondes a las preguntas del nodo y registras una batería nueva solo leyendo su pegatina (nunca escrita a mano, y nunca dos veces: una serie que está en otro sitio se rechaza). Una batería que se mueve son dos sesiones enlazadas, y una que queda en camino se lista y se avisa arriba. Una batería sin serie legible recibe una clave que inventas, que empieza por `SYN-`. El Apple Watch recibe aviso de cada evento y la pantalla te lo recuerda cada hora cuando pasa el tiempo (nunca una alarma). Nunca se envía nada a una batería.',
    'de': '**Batterie-Wartungsmodus (Administratoren und Operatoren; noch nicht gebaut: wartet auf einen Mac):** Mehr > Batterie-Wartungsmodus setzt eine Gruppe in Wartung, solange ein Modul eine Zeit lang, für immer, ersetzt, hinzugefügt oder in eine andere Gruppe oder einen anderen Knoten verschoben wird, damit eine Gruppe, die nicht mehr meldet, nicht für defekt gehalten wird. Du öffnest eine Sitzung (das Modul aus der Liste oder über seinen Aufkleber, mit der Kamera gelesen), folgst den Phasen, liest die Warnungen vor dem ersten Schritt, beantwortest die Fragen des Knotens und erfasst eine neue Batterie nur durch Lesen ihres Aufklebers (nie getippt und nie doppelt: eine Seriennummer, die woanders ist, wird abgelehnt). Eine verschobene Batterie sind zwei verbundene Sitzungen; eine unterwegs gebliebene wird aufgelistet und oben gemeldet. Eine Batterie ohne lesbare Seriennummer bekommt einen selbst erfundenen Schlüssel, der mit `SYN-` beginnt. Die Apple Watch wird über jedes Ereignis informiert, und der Bildschirm erinnert dich stündlich, wenn die Zeit abgelaufen ist (nie ein Alarm). An eine Batterie wird nie etwas gesendet.',
    'fr': "**Mode maintenance des batteries (administrateurs et opérateurs ; pas encore compilé : en attente d'un Mac) :** Plus > Mode maintenance des batteries met un groupe en service pendant qu'un module est retiré un moment, pour de bon, remplacé, ajouté ou déplacé vers un autre groupe ou nœud, pour qu'un groupe qui ne rapporte plus ne soit pas pris pour en panne. Tu ouvres une session (le module de la liste ou par son étiquette, lue avec la caméra), tu suis les phases, tu lis les avertissements avant la première étape, tu réponds aux questions du nœud et tu n'enregistres une batterie neuve qu'en lisant son étiquette (jamais tapée, et jamais deux fois : un numéro de série qui est ailleurs est refusé). Une batterie qui se déplace, ce sont deux sessions liées, et une batterie restée en chemin est listée et signalée en haut. Une batterie sans numéro de série lisible reçoit une clé que tu inventes, qui commence par `SYN-`. L'Apple Watch est prévenue de chaque événement et l'écran te le rappelle chaque heure quand le temps est dépassé (jamais une alarme). Rien n'est jamais envoyé à une batterie.",
    'it': "**Modalità manutenzione delle batterie (amministratori e operatori; non ancora compilata: in attesa di un Mac):** Altro > Modalità manutenzione delle batterie mette un gruppo in servizio mentre un modulo viene tolto per un po', per sempre, sostituito, aggiunto o spostato in un altro gruppo o nodo, così un gruppo che smette di riferire non viene scambiato per guasto. Apri una sessione (il modulo dall'elenco o dalla sua etichetta, letta con la fotocamera), segui le fasi, leggi gli avvisi prima del primo passo, rispondi alle domande del nodo e registri una batteria nuova solo leggendo la sua etichetta (mai digitata, e mai due volte: un seriale che è altrove viene rifiutato). Una batteria che si sposta sono due sessioni collegate, e una rimasta in viaggio viene elencata e segnalata in alto. Una batteria senza seriale leggibile riceve una chiave che inventi tu, che inizia con `SYN-`. L'Apple Watch è avvisato di ogni evento e lo schermo te lo ricorda ogni ora quando il tempo è scaduto (mai un allarme). Non viene mai inviato nulla a una batteria.",
    'ja': '**バッテリー保守モード（管理者とオペレーター。まだビルドしていません。Mac 待ち）：** その他 > バッテリー保守モードは、モジュールを一時的に外す、完全に外す、交換する、追加する、別のグループやノードへ移す間、グループを保守状態にして、報告が止まったグループを故障と取り違えないようにします。セッションを開き（一覧から、またはカメラで読んだシールからモジュールを選ぶ）、各段階に従い、最初の手順の前に警告を読み、ノードの質問に答え、新しいバッテリーはシールを読んだときだけ登録します（手入力は不可で、二重登録も不可。ほかの場所にあるシリアルは拒否されます）。移動するバッテリーは連結した 2 つのセッションで、途中のままのものは一覧に出て画面上部で知らせます。読めるシリアルのないバッテリーには自分で決めた `SYN-` で始まるキーを付けます。Apple Watch にはすべての出来事が通知され、時間が過ぎると画面が 1 時間ごとに知らせます（アラームにはなりません）。バッテリーには何も送りません。',
    'zh': '**电池维护模式（管理员和操作员；尚未构建：等待 Mac）：** 更多 > 电池维护模式会在模块被暂时取下、永久取下、更换、添加或移到另一个群组或节点期间，让群组进入维护状态，避免把不再上报的群组当作故障。你打开一个会话（从列表或用相机读取的贴纸选择模块），按阶段操作，在第一步之前阅读警告，回答节点的问题，只有读取新电池的贴纸才能登记它（绝不手输，也绝不重复：已在别处的序列号会被拒绝）。移动电池是两个相连的会话，停在途中的电池会列出并在顶部提示。没有可读序列号的电池使用你自己编的、以 `SYN-` 开头的密钥。Apple Watch 会收到每个事件的通知，时间用完后屏幕每小时提醒一次（绝不是报警）。绝不会向电池发送任何内容。',
    'pt': '**Modo de manutenção de baterias (administradores e operadores; ainda por compilar: à espera de um Mac):** Mais > Modo de manutenção de baterias põe um grupo em serviço enquanto um módulo é retirado por um tempo, para sempre, substituído, acrescentado ou movido para outro grupo ou nó, para que um grupo que deixa de reportar não seja tomado por avariado. Abres uma sessão (o módulo da lista ou pela sua etiqueta, lida com a câmara), segues as fases, lês os avisos antes do primeiro passo, respondes às perguntas do nó e só registas uma bateria nova lendo a sua etiqueta (nunca escrita à mão, e nunca duas vezes: uma série que está noutro sítio é recusada). Uma bateria que se move são duas sessões ligadas, e uma que fica a caminho é listada e avisada no topo. Uma bateria sem série legível recebe uma chave que inventas, que começa por `SYN-`. O Apple Watch é avisado de cada evento e o ecrã lembra-te de hora a hora quando o tempo passa (nunca um alarme). Nunca se envia nada a uma bateria.',
}
for _lg, _bullet in SERVICE_MODE_BULLET.items():
    _text[_lg]["body"]["overview"] = _text[_lg]["body"]["overview"].rstrip("\n") + "\n* " + _bullet
