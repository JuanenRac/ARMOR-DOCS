# The facts that do not depend on the language, and the words of every language, of ARMOR-NODE-SOLAR-HMI, in the universal README layout.
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D). GPL-3.0-or-later.

from readme_src._kit import DOES, DOES_NOT, LIMITS, NEXT, REQ, P, arch, code, structure, table

REPO = "ARMOR-NODE-SOLAR-HMI"
TESTS = "{{fact:ctest_cpp:ARMOR-NODE-SOLAR-HMI}}"


def url(name):
    return f"[{name}](https://github.com/JuanenRac/{name})"


SERVER, NODE, HMI = url("ARMOR-SERVER"), url("ARMOR-NODE-SOLAR"), url("ARMOR-NODE-HMI")

FACTS = {
    "emoji": "🔋",
    "layout": "universal",
    "license_badge": "License-GPL%203.0--or--later-blue",
    "status": [["software", "yellow"], ["tests", "yellow"], ["ui", "yellow"], ["hardware", "yellow"], ["security", "orange"], ["updates", "orange"], ["integration", "yellow"], ["docs", "yellow"]],
    "badges": [["Language", "C%2B%2B17", "00599c"], ["Board", "ESP32--P4%207%20inch", "e7352c"], ["Tests", TESTS + "%20host%20programs", "2ea44f"]],
}

TAGLINE = P(
    "The energy screen of the house: a 7-inch touch screen that shows the battery stacks, their cells and the inverters as ARMOR-SERVER knows them",
    "La pantalla de energía de la casa: una pantalla táctil de 7 pulgadas que muestra las baterías, sus celdas y los inversores tal como los conoce ARMOR-SERVER",
    "Der Energiebildschirm des Hauses: ein 7-Zoll-Touchscreen, der die Batteriestapel, ihre Zellen und die Wechselrichter so zeigt, wie ARMOR-SERVER sie kennt",
    "L'écran d'énergie de la maison : un écran tactile de 7 pouces qui montre les batteries, leurs cellules et les onduleurs tels qu'ARMOR-SERVER les connaît",
    "Lo schermo dell'energia di casa: uno schermo touch da 7 pollici che mostra le batterie, le loro celle e gli inverter come li conosce ARMOR-SERVER",
    "家のエネルギー画面：バッテリースタック、セル、インバーターを ARMOR-SERVER が把握している通りに表示する 7 インチタッチ画面",
    "家中的能源屏幕：一块 7 英寸触摸屏，按照 ARMOR-SERVER 掌握的情况显示电池组、电芯和逆变器",
    "O ecrã de energia da casa: um ecrã tátil de 7 polegadas que mostra as baterias, as suas células e os inversores tal como o ARMOR-SERVER os conhece",
)

HONEST = P(
    f"The screen runs on the real board (Guition JC1060P470C, ESP32-P4 with ESP32-C6): it signs in to ARMOR-SERVER over the cable or Wi-Fi and shows the totals, the batteries and their cells and the inverters, with the settings, the clock, a PIN and an update check set up on the glass. The logic and the screens are also tested on a computer ({TESTS} host programs). **Known limits: the Wi-Fi radio is irregular, an update has not been installed on the board yet, and nothing here sends an order to a battery.**",
    f"La pantalla funciona en la placa real (Guition JC1060P470C, ESP32-P4 con ESP32-C6): inicia sesión en ARMOR-SERVER por el cable o por Wi-Fi y muestra los totales, las baterías con sus celdas y los inversores, con los ajustes, el reloj, un PIN y la búsqueda de actualizaciones configurados en el cristal. La lógica y las pantallas también se prueban en un ordenador ({TESTS} programas de host). **Límites conocidos: la radio Wi-Fi es irregular, todavía no se ha instalado una actualización en la placa y nada de aquí envía órdenes a una batería.**",
    f"Der Bildschirm läuft auf der echten Platine (Guition JC1060P470C, ESP32-P4 mit ESP32-C6): Er meldet sich über Kabel oder WLAN bei ARMOR-SERVER an und zeigt die Summen, die Batterien mit ihren Zellen und die Wechselrichter, mit Einstellungen, Uhr, PIN und Update-Suche, die auf dem Glas eingerichtet werden. Die Logik und die Bildschirme werden zusätzlich auf einem Computer getestet ({TESTS} Host-Programme). **Bekannte Grenzen: Das WLAN-Funkmodul ist unregelmäßig, ein Update wurde noch nicht auf der Platine installiert und nichts hier sendet einen Befehl an eine Batterie.**",
    f"L'écran fonctionne sur la vraie carte (Guition JC1060P470C, ESP32-P4 avec ESP32-C6) : il se connecte à ARMOR-SERVER par le câble ou le Wi-Fi et montre les totaux, les batteries avec leurs cellules et les onduleurs, avec les réglages, l'horloge, un PIN et la recherche de mises à jour configurés sur la vitre. La logique et les écrans sont aussi testés sur ordinateur ({TESTS} programmes hôte). **Limites connues : la radio Wi-Fi est irrégulière, aucune mise à jour n'a encore été installée sur la carte et rien ici n'envoie d'ordre à une batterie.**",
    f"Lo schermo funziona sulla scheda reale (Guition JC1060P470C, ESP32-P4 con ESP32-C6): accede ad ARMOR-SERVER via cavo o Wi-Fi e mostra i totali, le batterie con le loro celle e gli inverter, con impostazioni, orologio, PIN e ricerca di aggiornamenti configurati sul vetro. La logica e le schermate sono provate anche su un computer ({TESTS} programmi host). **Limiti noti: la radio Wi-Fi è irregolare, non è ancora stato installato un aggiornamento sulla scheda e nulla qui invia ordini a una batteria.**",
    f"画面は実機（Guition JC1060P470C、ESP32-P4 と ESP32-C6）で動作します。ケーブルまたは Wi-Fi で ARMOR-SERVER にサインインし、合計、セル付きのバッテリー、インバーターを表示します。設定、時計、PIN、更新確認は画面上で行います。ロジックと画面はコンピュータでもテストしています（ホストプログラム {TESTS} 本）。**既知の制限：Wi-Fi の無線は不安定で、更新はまだ基板に導入しておらず、ここからバッテリーへ命令を送るものはありません。**",
    f"屏幕已在真实电路板上运行（Guition JC1060P470C，ESP32-P4 搭配 ESP32-C6）：通过网线或 Wi-Fi 登录 ARMOR-SERVER，显示总量、带电芯的电池组和逆变器，设置、时钟、PIN 和更新检查都在屏幕上完成。逻辑和界面也在电脑上测试（{TESTS} 个主机程序）。**已知限制：Wi-Fi 无线不稳定，尚未在电路板上安装过更新，这里没有任何东西向电池发送指令。**",
    f"O ecrã funciona na placa real (Guition JC1060P470C, ESP32-P4 com ESP32-C6): inicia sessão no ARMOR-SERVER pelo cabo ou por Wi-Fi e mostra os totais, as baterias com as suas células e os inversores, com as definições, o relógio, um PIN e a procura de atualizações configurados no vidro. A lógica e os ecrãs também são testados num computador ({TESTS} programas de host). **Limites conhecidos: a rádio Wi-Fi é irregular, ainda não foi instalada uma atualização na placa e nada aqui envia ordens a uma bateria.**",
)

GLANCE_LABELS = {
    "en": ["Role", "Stack", "Tests", "Board", "Runs on", "On real hardware", "License"],
    "es": ["Función", "Tecnología", "Pruebas", "Placa", "Funciona en", "En hardware real", "Licencia"],
    "de": ["Rolle", "Technik", "Tests", "Platine", "Läuft auf", "Auf echter Hardware", "Lizenz"],
    "fr": ["Rôle", "Technologie", "Tests", "Carte", "Fonctionne sur", "Sur matériel réel", "Licence"],
    "it": ["Ruolo", "Tecnologia", "Test", "Scheda", "Gira su", "Su hardware reale", "Licenza"],
    "ja": ["役割", "技術", "テスト", "基板", "動作環境", "実機で", "ライセンス"],
    "zh": ["角色", "技术栈", "测试", "电路板", "运行环境", "真实硬件上", "许可证"],
    "pt": ["Função", "Tecnologia", "Testes", "Placa", "Funciona em", "Em hardware real", "Licença"],
}

GLANCE_VALUES = {
    "en": ["Solar touch screen of A.R.M.O.R. (family: Clients, parent: ARMOR-SERVER)", "C++17 core and simulator, CMake; Python checks", f"{TESTS} host programs",
           "Guition JC1060P470C (ESP32-P4 with ESP32-C6, 7-inch 1024 x 600); runs on it, Wi-Fi with known limits", "A computer with CMake, a C++17 compiler and Python 3.11+", "It runs: the screens, the server link, the setup and the update check", "GPL-3.0-or-later"],
    "es": ["Pantalla táctil solar de A.R.M.O.R. (familia: Clients, padre: ARMOR-SERVER)", "Núcleo y simulador en C++17, CMake; comprobaciones en Python", f"{TESTS} programas de host",
           "Guition JC1060P470C (ESP32-P4 con ESP32-C6, 7 pulgadas, 1024 x 600); funciona en ella, Wi-Fi con límites conocidos", "Un ordenador con CMake, un compilador C++17 y Python 3.11+", "Funciona: las pantallas, el enlace con el servidor, los ajustes y la búsqueda de actualizaciones", "GPL-3.0-or-later"],
    "de": ["Solar-Touchscreen von A.R.M.O.R. (Familie: Clients, übergeordnet: ARMOR-SERVER)", "Kern und Simulator in C++17, CMake; Prüfungen in Python", f"{TESTS} Host-Programme",
           "Guition JC1060P470C (ESP32-P4 mit ESP32-C6, 7 Zoll, 1024 x 600); läuft darauf, WLAN mit bekannten Grenzen", "Ein Computer mit CMake, C++17-Compiler und Python 3.11+", "Läuft: Bildschirme, Serveranbindung, Einstellungen und Update-Suche", "GPL-3.0-or-later"],
    "fr": ["Écran tactile solaire d'A.R.M.O.R. (famille : Clients, parent : ARMOR-SERVER)", "Cœur et simulateur en C++17, CMake ; contrôles en Python", f"{TESTS} programmes hôte",
           "Guition JC1060P470C (ESP32-P4 avec ESP32-C6, 7 pouces, 1024 x 600) ; fonctionne dessus, Wi-Fi avec limites connues", "Un ordinateur avec CMake, un compilateur C++17 et Python 3.11+", "Fonctionne : les écrans, le lien avec le serveur, les réglages et la recherche de mises à jour", "GPL-3.0-or-later"],
    "it": ["Schermo touch solare di A.R.M.O.R. (famiglia: Clients, genitore: ARMOR-SERVER)", "Nucleo e simulatore in C++17, CMake; controlli in Python", f"{TESTS} programmi host",
           "Guition JC1060P470C (ESP32-P4 con ESP32-C6, 7 pollici, 1024 x 600); ci gira, Wi-Fi con limiti noti", "Un computer con CMake, un compilatore C++17 e Python 3.11+", "Funziona: schermate, collegamento al server, impostazioni e ricerca di aggiornamenti", "GPL-3.0-or-later"],
    "ja": ["A.R.M.O.R. の太陽光タッチ画面（ファミリー：Clients、親：ARMOR-SERVER）", "C++17 のコアとシミュレータ、CMake、Python の検査", f"ホストプログラム {TESTS} 本",
           "Guition JC1060P470C（ESP32-P4 と ESP32-C6、7 インチ 1024 x 600）。基板上で動作、Wi-Fi には既知の制限あり", "CMake、C++17 コンパイラ、Python 3.11+ を備えた PC", "動作中：画面、サーバー接続、設定、更新確認", "GPL-3.0-or-later"],
    "zh": ["A.R.M.O.R. 的太阳能触摸屏（家族：Clients，上级：ARMOR-SERVER）", "C++17 核心与模拟器、CMake；Python 检查", f"{TESTS} 个主机程序",
           "Guition JC1060P470C（ESP32-P4 搭配 ESP32-C6，7 英寸 1024 x 600）；已在板上运行，Wi-Fi 有已知限制", "装有 CMake、C++17 编译器和 Python 3.11+ 的电脑", "已运行：界面、服务器连接、设置和更新检查", "GPL-3.0-or-later"],
    "pt": ["Ecrã tátil solar do A.R.M.O.R. (família: Clients, principal: ARMOR-SERVER)", "Núcleo e simulador em C++17, CMake; verificações em Python", f"{TESTS} programas de host",
           "Guition JC1060P470C (ESP32-P4 com ESP32-C6, 7 polegadas, 1024 x 600); funciona nela, Wi-Fi com limites conhecidos", "Um computador com CMake, um compilador C++17 e Python 3.11+", "Funciona: os ecrãs, a ligação ao servidor, as definições e a procura de atualizações", "GPL-3.0-or-later"],
}

STATUS = {
    "software": P("The screens, the server link, the setup, the clock, the PIN and the update check run on the board; Wi-Fi has known limits.", "Las pantallas, el enlace con el servidor, los ajustes, el reloj, el PIN y la búsqueda de actualizaciones funcionan en la placa; la Wi-Fi tiene límites conocidos.", "Bildschirme, Serveranbindung, Einstellungen, Uhr, PIN und Update-Suche laufen auf der Platine; das WLAN hat bekannte Grenzen.", "Les écrans, le lien avec le serveur, les réglages, l'horloge, le PIN et la recherche de mises à jour fonctionnent sur la carte ; le Wi-Fi a des limites connues.", "Schermate, collegamento al server, impostazioni, orologio, PIN e ricerca di aggiornamenti funzionano sulla scheda; il Wi-Fi ha limiti noti.", "画面、サーバー接続、設定、時計、PIN、更新確認は基板上で動作。Wi-Fi には既知の制限があります。", "界面、服务器连接、设置、时钟、PIN 和更新检查已在电路板上运行；Wi-Fi 有已知限制。", "Os ecrãs, a ligação ao servidor, as definições, o relógio, o PIN e a procura de atualizações funcionam na placa; o Wi-Fi tem limites conhecidos."),
    "tests": P("Host programs and two checks against ARMOR-COMMON; the board is tried by hand.", "Programas de host y dos comprobaciones contra ARMOR-COMMON; la placa se prueba a mano.", "Host-Programme und zwei Prüfungen gegen ARMOR-COMMON; die Platine wird von Hand erprobt.", "Programmes hôte et deux contrôles avec ARMOR-COMMON ; la carte est essayée à la main.", "Programmi host e due controlli con ARMOR-COMMON; la scheda si prova a mano.", "ホストプログラムと ARMOR-COMMON に対する 2 つの検査。基板は手作業で確認。", "主机程序以及两项对照 ARMOR-COMMON 的检查；电路板靠手动试验。", "Programas de host e duas verificações face ao ARMOR-COMMON; a placa é experimentada à mão."),
    "ui": P("The screens are drawn on the panel and by a simulator on a computer; the look follows the phone app.", "Las pantallas se dibujan en el panel y con un simulador en el ordenador; el aspecto sigue el de la app del móvil.", "Die Bildschirme werden auf dem Panel und von einem Simulator am Computer gezeichnet; das Aussehen folgt der Handy-App.", "Les écrans sont dessinés sur la dalle et par un simulateur sur ordinateur ; l'aspect suit celui de l'appli mobile.", "Le schermate sono disegnate sul pannello e da un simulatore su computer; l'aspetto segue quello dell'app mobile.", "画面は実機パネルとコンピュータ上のシミュレータで描画。見た目はスマホアプリに合わせています。", "界面在面板上和电脑模拟器中绘制；外观与手机应用一致。", "Os ecrãs são desenhados no painel e por um simulador no computador; o aspeto segue o da app do telemóvel."),
    "hardware": P("Runs on the Guition JC1060P470C (chip revision 3.2, new panel); the Wi-Fi radio is irregular.", "Funciona en la Guition JC1060P470C (chip revisión 3.2, panel nuevo); la radio Wi-Fi es irregular.", "Läuft auf der Guition JC1060P470C (Chip-Revision 3.2, neues Panel); das WLAN-Funkmodul ist unregelmäßig.", "Fonctionne sur la Guition JC1060P470C (puce révision 3.2, nouvelle dalle) ; la radio Wi-Fi est irrégulière.", "Funziona sulla Guition JC1060P470C (chip revisione 3.2, pannello nuovo); la radio Wi-Fi è irregolare.", "Guition JC1060P470C（チップ リビジョン 3.2、新パネル）で動作。Wi-Fi の無線は不安定です。", "已在 Guition JC1060P470C 上运行（芯片版本 3.2，新面板）；Wi-Fi 无线不稳定。", "Funciona na Guition JC1060P470C (chip revisão 3.2, painel novo); a rádio Wi-Fi é irregular."),
    "security": P("PIN, sealed settings and signed updates are written and tested on the board and on a computer; no independent review.", "PIN, ajustes sellados y actualizaciones firmadas están escritos y probados en la placa y en el ordenador; sin revisión independiente.", "PIN, versiegelte Einstellungen und signierte Updates sind geschrieben und auf der Platine und am Computer getestet; keine unabhängige Prüfung.", "PIN, réglages scellés et mises à jour signées sont écrits et testés sur la carte et sur ordinateur ; aucune revue indépendante.", "PIN, impostazioni sigillate e aggiornamenti firmati sono scritti e provati sulla scheda e al computer; nessuna revisione indipendente.", "PIN、封印された設定、署名付き更新は実装済みで、基板とコンピュータで確認。第三者レビューなし。", "PIN、加封设置和签名更新已编写，并在电路板和电脑上测试；没有独立审查。", "PIN, definições seladas e atualizações assinadas estão escritos e testados na placa e no computador; sem revisão independente."),
    "updates": P("The daily look for a newer release and the install by a touch are written; signed images are published, but an update has not been installed on the board yet.", "La búsqueda diaria de una versión nueva y la instalación con un toque están escritas; hay imágenes firmadas publicadas, pero todavía no se ha instalado una actualización en la placa.", "Die tägliche Suche nach einer neuen Version und die Installation per Fingertipp sind geschrieben; signierte Abbilder sind veröffentlicht, aber ein Update wurde noch nicht auf der Platine installiert.", "La recherche quotidienne d'une nouvelle version et l'installation d'un toucher sont écrites ; des images signées sont publiées, mais aucune mise à jour n'a encore été installée sur la carte.", "La ricerca quotidiana di una nuova versione e l'installazione con un tocco sono scritte; le immagini firmate sono pubblicate, ma non è ancora stato installato un aggiornamento sulla scheda.", "新バージョンの毎日の確認とタッチでのインストールは実装済み。署名済みイメージは公開済みですが、更新はまだ基板に導入していません。", "每天检查新版本并点按安装已编写；签名映像已发布，但尚未在电路板上安装过更新。", "A procura diária de uma versão nova e a instalação com um toque estão escritas; há imagens assinadas publicadas, mas ainda não foi instalada uma atualização na placa."),
    "integration": P("Signs in to ARMOR-SERVER from the board and reads the solar equipment, over the cable or Wi-Fi.", "Inicia sesión en ARMOR-SERVER desde la placa y lee el equipo solar, por el cable o por Wi-Fi.", "Meldet sich von der Platine bei ARMOR-SERVER an und liest die Solargeräte, über Kabel oder WLAN.", "Se connecte à ARMOR-SERVER depuis la carte et lit les équipements solaires, par le câble ou le Wi-Fi.", "Accede ad ARMOR-SERVER dalla scheda e legge gli apparecchi solari, via cavo o Wi-Fi.", "基板から ARMOR-SERVER にサインインし、ケーブルまたは Wi-Fi で太陽光機器を読み取ります。", "从电路板登录 ARMOR-SERVER，通过网线或 Wi-Fi 读取太阳能设备。", "Inicia sessão no ARMOR-SERVER a partir da placa e lê o equipamento solar, pelo cabo ou por Wi-Fi."),
    "docs": P("README in eight languages and the design note.", "README en ocho idiomas y la nota de diseño.", "README in acht Sprachen und die Entwurfsnotiz.", "README en huit langues et la note de conception.", "README in otto lingue e la nota di progetto.", "8 言語の README と設計メモ。", "八种语言的 README 和设计说明。", "README em oito línguas e a nota de conceção."),
}

OVERVIEW = P(
    ["Shows the energy side of an installation: totals, battery stacks, cells and inverters.", "Reads everything from the server over the network; it has no serial or battery cable.", "Becomes read-only, and says so, when the data is old."],
    ["Muestra la parte de energía de una instalación: totales, baterías, celdas e inversores.", "Lo lee todo del servidor por la red; no tiene cable serie ni de batería.", "Pasa a solo lectura, y lo dice, cuando los datos son antiguos."],
    ["Zeigt die Energieseite einer Anlage: Summen, Batteriestapel, Zellen und Wechselrichter.", "Liest alles über das Netz vom Server; kein serielles Kabel und keines zur Batterie.", "Wird bei alten Daten nur lesend und sagt das auch."],
    ["Montre le côté énergie d'une installation : totaux, batteries, cellules et onduleurs.", "Lit tout depuis le serveur par le réseau ; aucun câble série ni batterie.", "Passe en lecture seule, et le dit, quand les données sont anciennes."],
    ["Mostra la parte energetica di un impianto: totali, batterie, celle e inverter.", "Legge tutto dal server via rete; non ha cavi seriali né verso la batteria.", "Diventa di sola lettura, e lo dice, quando i dati sono vecchi."],
    ["設備のエネルギー面（合計、バッテリースタック、セル、インバーター）を表示します。", "すべてネットワーク経由でサーバーから読み取り、シリアルやバッテリーへの配線はありません。", "データが古いときは読み取り専用になり、そのことを表示します。"],
    ["显示设备的能源部分：总量、电池组、电芯和逆变器。", "全部通过网络从服务器读取；没有串口线或电池线。", "数据过旧时变为只读，并明确提示。"],
    ["Mostra a parte de energia de uma instalação: totais, baterias, células e inversores.", "Lê tudo do servidor pela rede; não tem cabo série nem de bateria.", "Passa a só de leitura, e di-lo, quando os dados são antigos."],
)

ROLE = P(
    f"{NODE} reads the equipment, {SERVER} keeps what it says and decides every order, and this screen shows it. {HMI} is the panel of the whole system; this one is only about energy.",
    f"{NODE} lee los equipos, {SERVER} guarda lo que dicen y decide cada orden, y esta pantalla lo muestra. {HMI} es el panel de todo el sistema; este es solo de energía.",
    f"{NODE} liest die Geräte, {SERVER} hält fest, was sie melden, und entscheidet jeden Befehl; dieser Bildschirm zeigt es. {HMI} ist das Panel des ganzen Systems; dieses hier betrifft nur die Energie.",
    f"{NODE} lit les équipements, {SERVER} garde ce qu'ils disent et décide de chaque ordre, et cet écran l'affiche. {HMI} est le panneau de tout le système ; celui-ci ne concerne que l'énergie.",
    f"{NODE} legge gli apparecchi, {SERVER} conserva ciò che dicono e decide ogni ordine, e questo schermo lo mostra. {HMI} è il pannello di tutto il sistema; questo riguarda solo l'energia.",
    f"{NODE} が機器を読み取り、{SERVER} がその内容を保持してすべての命令を判断し、この画面が表示します。{HMI} はシステム全体のパネルで、こちらはエネルギー専用です。",
    f"{NODE} 读取设备，{SERVER} 保存其数据并决定每一条指令，本屏幕负责显示。{HMI} 是整个系统的面板；本屏幕只关注能源。",
    f"O {NODE} lê os equipamentos, o {SERVER} guarda o que eles dizem e decide cada ordem, e este ecrã mostra-o. O {HMI} é o painel de todo o sistema; este é só de energia.",
)

FEATURES = P(
    ["A value that is missing or impossible is not shown, never as a zero.", "Cells, modules and stacks have a level with an icon and a word; only an alarm blinks, at most twice a second.", "A PIN kept as a salted hash, with growing locks and a short session.", "A battery operation is offered only when the server allows it, the data is fresh, the PIN is open and the person confirmed.", "Who made the equipment, and what a battery says of itself in three levels: a notice, a protection and a fault of its electronics, which is red and still.", "A simulator with six scenarios, checked against the message schemas.", "Screens at 1024 x 600 in eight languages, drawn on a computer by the same code as the firmware.", "A board check screen for the first day: chip, memory, panel, touch, I2C, cable network, colour bars and corners.", "A web page for the screen (off by default): it shows the same figures and, with a second switch, configures the screen from a browser; the screen shows the address or why it does not answer."],
    ["Un valor que falta o es imposible no se muestra, nunca como cero.", "Celdas, módulos y baterías tienen un nivel con icono y palabra; solo parpadea una alarma, como mucho dos veces por segundo.", "PIN guardado como hash con sal, con bloqueos crecientes y sesión corta.", "Una operación de batería solo se ofrece si el servidor lo permite, los datos son recientes, el PIN está abierto y la persona ha confirmado.", "Quién fabricó el equipo y lo que dice la batería en tres niveles: aviso, protección y fallo de su electrónica, en rojo fijo.", "Simulador con seis escenarios, comprobado contra los esquemas de los mensajes.", "Pantallas a 1024 x 600 en ocho idiomas, dibujadas en el ordenador con el mismo código que el firmware.", "Pantalla de comprobación para el primer día: chip, memoria, panel, táctil, I2C, red por cable, barras de color y esquinas.", "Una web de la pantalla (apagada por defecto): muestra las mismas cifras y, con un segundo interruptor, configura la pantalla desde el navegador; la pantalla enseña la dirección o por qué no responde."],
    ["Ein fehlender oder unmöglicher Wert wird nicht angezeigt, nie als Null.", "Zellen, Module und Stapel haben eine Stufe mit Symbol und Wort; nur ein Alarm blinkt, höchstens zweimal pro Sekunde.", "PIN als gesalzener Hash, mit wachsenden Sperren und kurzer Sitzung.", "Eine Batterieaktion wird nur angeboten, wenn der Server es erlaubt, die Daten frisch sind, die PIN offen ist und die Person bestätigt hat.", "Wer das Gerät baute und was die Batterie in drei Stufen meldet: Hinweis, Schutz und Fehler der Elektronik, der rot und ruhig steht.", "Simulator mit sechs Szenarien, gegen die Nachrichtenschemas geprüft.", "Bildschirme in 1024 x 600 in acht Sprachen, am Computer mit demselben Code wie die Firmware gezeichnet.", "Platinentest für den ersten Tag: Chip, Speicher, Panel, Touch, I2C, Kabelnetz, Farbbalken und Ecken.", "Eine Webseite des Bildschirms (standardmäßig aus): zeigt dieselben Werte und konfiguriert mit einem zweiten Schalter den Bildschirm im Browser; der Bildschirm zeigt die Adresse oder warum sie nicht antwortet."],
    ["Une valeur absente ou impossible n'est pas affichée, jamais comme un zéro.", "Cellules, modules et batteries ont un niveau avec icône et mot ; seule une alarme clignote, deux fois par seconde au plus.", "PIN conservé sous forme de hachage salé, avec blocages croissants et session courte.", "Une opération batterie n'est proposée que si le serveur l'autorise, les données sont récentes, le PIN est ouvert et la personne a confirmé.", "Qui a fabriqué l'équipement et ce que dit la batterie sur trois niveaux : avis, protection et panne de l'électronique, en rouge fixe.", "Simulateur à six scénarios, vérifié contre les schémas des messages.", "Écrans 1024 x 600 en huit langues, dessinés sur ordinateur par le même code que le firmware.", "Écran de contrôle pour le premier jour : puce, mémoire, dalle, tactile, I2C, réseau filaire, barres de couleur et coins.", "Une page web de l'écran (désactivée par défaut) : elle montre les mêmes chiffres et, avec un second interrupteur, configure l'écran depuis un navigateur ; l'écran affiche l'adresse ou la raison du silence."],
    ["Un valore mancante o impossibile non viene mostrato, mai come zero.", "Celle, moduli e batterie hanno un livello con icona e parola; lampeggia solo un allarme, al massimo due volte al secondo.", "PIN conservato come hash con sale, con blocchi crescenti e sessione breve.", "Un'operazione sulla batteria è proposta solo se il server la consente, i dati sono recenti, il PIN è aperto e la persona ha confermato.", "Chi ha prodotto l'apparecchio e cosa dice la batteria su tre livelli: avviso, protezione e guasto dell'elettronica, in rosso fisso.", "Simulatore con sei scenari, verificato con gli schemi dei messaggi.", "Schermate 1024 x 600 in otto lingue, disegnate al computer dallo stesso codice del firmware.", "Schermata di controllo per il primo giorno: chip, memoria, pannello, tocco, I2C, rete via cavo, barre di colore e angoli.", "Una pagina web dello schermo (spenta per impostazione): mostra gli stessi valori e, con un secondo interruttore, configura lo schermo dal browser; lo schermo indica l'indirizzo o perché non risponde."],
    ["欠けている値やあり得ない値は表示せず、ゼロにもしません。", "セル、モジュール、スタックにはアイコンと言葉付きのレベルがあり、点滅するのは警報のみで毎秒 2 回までです。", "PIN はソルト付きハッシュで保存し、ロックは次第に長くなり、セッションは短時間です。", "バッテリー操作は、サーバーが許可し、データが新しく、PIN が開かれ、本人が確認した場合のみ提示します。", "機器の製造元と、電池が伝える内容を注意・保護・回路故障の 3 段階で表示します。回路故障は点滅しない赤です。", "6 つのシナリオを持つシミュレータ。メッセージスキーマと照合します。", "1024 x 600 の画面を 8 言語で表示。ファームウェアと同じコードをコンピュータ上で描画します。", "初日用の基板確認画面：チップ、メモリ、パネル、タッチ、I2C、有線ネットワーク、カラーバーと四隅。", "画面の Web ページ（初期状態はオフ）：同じ数値を表示し、2 つ目のスイッチを入れるとブラウザーから画面を設定できます。画面にはアドレス、または応答しない理由が表示されます。"],
    ["缺失或不可能的数值不显示，也绝不显示为零。", "电芯、模块和电池组的级别带有图标和文字；只有警报闪烁，每秒最多两次。", "PIN 以加盐哈希保存，锁定时间递增，会话很短。", "仅当服务器允许、数据新鲜、PIN 已解锁且本人确认时，才提供电池操作。", "显示设备制造商以及电池自述的三个级别：提示、保护和电路故障（红色常亮不闪烁）。", "包含六个场景的模拟器，并对照消息模式进行检查。", "八种语言的 1024 x 600 界面，用与固件相同的代码在电脑上绘制。", "首日使用的电路板检查界面：芯片、内存、面板、触摸、I2C、有线网络、色条和四角。", "屏幕的网页（默认关闭）：显示相同的数值，打开第二个开关后可在浏览器中配置屏幕；屏幕会显示网址或无法访问的原因。"],
    ["Um valor em falta ou impossível não é mostrado, nunca como zero.", "Células, módulos e baterias têm um nível com ícone e palavra; só um alarme pisca, no máximo duas vezes por segundo.", "PIN guardado como hash com sal, com bloqueios crescentes e sessão curta.", "Uma operação na bateria só é proposta se o servidor permitir, os dados forem recentes, o PIN estiver aberto e a pessoa tiver confirmado.", "Quem fez o equipamento e o que a bateria diz em três níveis: aviso, proteção e falha da eletrónica, a vermelho fixo.", "Simulador com seis cenários, verificado face aos esquemas das mensagens.", "Ecrãs a 1024 x 600 em oito línguas, desenhados no computador com o mesmo código do firmware.", "Ecrã de verificação para o primeiro dia: chip, memória, painel, toque, I2C, rede por cabo, barras de cor e cantos.", "Uma página web do ecrã (desligada por omissão): mostra os mesmos valores e, com um segundo interruptor, configura o ecrã a partir do navegador; o ecrã mostra o endereço ou porque não responde."],
)

SECURITY = {
    "en": [["Somebody guesses the PIN", "Growing locks that survive a restart; a short session that ends without touches"], ["Old data is acted on", "Without a fresh answer the screen only reads and offers no operation"], ["The flash is read", "A short PIN does not resist this: the board will have to encrypt its flash; the server still decides every order"]],
    "es": [["Alguien adivina el PIN", "Bloqueos crecientes que sobreviven a un reinicio; sesión corta que acaba sin toques"], ["Se actúa con datos antiguos", "Sin respuesta reciente la pantalla solo lee y no ofrece operaciones"], ["Alguien lee la flash", "Un PIN corto no resiste eso: la placa tendrá que cifrar su flash; el servidor sigue decidiendo cada orden"]],
    "de": [["Jemand errät die PIN", "Wachsende Sperren, die einen Neustart überdauern; kurze Sitzung, die ohne Berührung endet"], ["Handeln nach alten Daten", "Ohne frische Antwort liest der Bildschirm nur und bietet keine Aktion an"], ["Der Flash wird ausgelesen", "Eine kurze PIN hält dem nicht stand: Die Platine muss ihren Flash verschlüsseln; der Server entscheidet weiterhin jeden Befehl"]],
    "fr": [["Quelqu'un devine le PIN", "Blocages croissants qui survivent à un redémarrage ; session courte qui s'arrête sans contact"], ["Agir sur des données anciennes", "Sans réponse récente, l'écran ne fait que lire et ne propose rien"], ["La flash est lue", "Un PIN court n'y résiste pas : la carte devra chiffrer sa flash ; le serveur décide toujours de chaque ordre"]],
    "it": [["Qualcuno indovina il PIN", "Blocchi crescenti che sopravvivono a un riavvio; sessione breve che termina senza tocchi"], ["Si agisce su dati vecchi", "Senza una risposta recente lo schermo legge soltanto e non propone operazioni"], ["La flash viene letta", "Un PIN corto non resiste: la scheda dovrà cifrare la flash; il server decide comunque ogni ordine"]],
    "ja": [["PIN を推測される", "再起動後も続く段階的なロックと、操作がないと終わる短いセッション"], ["古いデータで操作する", "新しい応答がなければ画面は読み取り専用で、操作を提示しません"], ["フラッシュを読み出される", "短い PIN では防げません。基板のフラッシュ暗号化が必要で、命令の判断は常にサーバーが行います"]],
    "zh": [["有人猜测 PIN", "锁定时间递增且重启后仍有效；会话很短，无触摸即结束"], ["依据过旧数据操作", "没有最新应答时屏幕只读，不提供任何操作"], ["闪存被读取", "短 PIN 无法抵御：电路板需要加密闪存；每条指令仍由服务器决定"]],
    "pt": [["Alguém adivinha o PIN", "Bloqueios crescentes que sobrevivem a um reinício; sessão curta que acaba sem toques"], ["Agir sobre dados antigos", "Sem uma resposta recente o ecrã só lê e não propõe operações"], ["A flash é lida", "Um PIN curto não resiste: a placa terá de cifrar a flash; o servidor continua a decidir cada ordem"]],
}

CMD = P(
    "the host tests (needs CMake and a C++17 compiler)", "las pruebas de host (necesita CMake y un compilador C++17)", "die Host-Tests (braucht CMake und einen C++17-Compiler)", "les tests hôte (CMake et un compilateur C++17)",
    "i test host (servono CMake e un compilatore C++17)", "ホストテスト（CMake と C++17 コンパイラが必要）", "主机测试（需要 CMake 和 C++17 编译器）", "os testes de host (precisa de CMake e de um compilador C++17)",
)
SIM = P("one answer of the simulator", "una respuesta del simulador", "eine Antwort des Simulators", "une réponse du simulateur", "una risposta del simulatore", "シミュレータの応答を 1 件", "模拟器的一条应答", "uma resposta do simulador")
REQS = P("CMake 3.16+, a C++17 compiler and Python 3.11+.", "CMake 3.16+, un compilador C++17 y Python 3.11+.", "CMake 3.16+, ein C++17-Compiler und Python 3.11+.", "CMake 3.16+, un compilateur C++17 et Python 3.11+.",
         "CMake 3.16+, un compilatore C++17 e Python 3.11+.", "CMake 3.16 以降、C++17 コンパイラ、Python 3.11 以降。", "CMake 3.16+、C++17 编译器和 Python 3.11+。", "CMake 3.16+, um compilador C++17 e Python 3.11+.")

TEST_ROWS = [
    ["`test_solar_data.cpp`", P("what is read and what is left out", "qué se lee y qué se descarta", "was gelesen und was weggelassen wird", "ce qui est lu et ce qui est écarté", "cosa si legge e cosa si scarta", "読む値と除外する値", "读取与忽略的内容", "o que se lê e o que se descarta")],
    ["`test_solar_view.cpp`", P("old data, levels, blinking", "datos antiguos, niveles, parpadeo", "alte Daten, Stufen, Blinken", "données anciennes, niveaux, clignotement", "dati vecchi, livelli, lampeggio", "古いデータ、レベル、点滅", "旧数据、级别、闪烁", "dados antigos, níveis, intermitência")],
    ["`test_pin_gate.cpp`", P("PIN hash, locks, session", "hash del PIN, bloqueos, sesión", "PIN-Hash, Sperren, Sitzung", "hachage du PIN, blocages, session", "hash del PIN, blocchi, sessione", "PIN のハッシュ、ロック、セッション", "PIN 哈希、锁定、会话", "hash do PIN, bloqueios, sessão")],
    ["`test_write_gate.cpp`", P("every reason that stops an operation", "cada motivo que impide una operación", "jeder Grund, der eine Aktion verhindert", "chaque raison qui bloque une opération", "ogni motivo che blocca un'operazione", "操作を止めるすべての理由", "阻止操作的每一种原因", "cada motivo que impede uma operação")],
    ["`test_plant.cpp`", P("the six scenarios", "los seis escenarios", "die sechs Szenarien", "les six scénarios", "i sei scenari", "6 つのシナリオ", "六个场景", "os seis cenários")],
    ["`test_screen_text.cpp`", P("every word in the eight languages", "cada texto en los ocho idiomas", "jeder Text in acht Sprachen", "chaque texte en huit langues", "ogni testo nelle otto lingue", "全文言の 8 言語", "每条文字的八种语言", "cada texto nas oito línguas")],
    ["`test_server_link.cpp`", P("the reading of the server: cuts, refusals", "la lectura del servidor: cortes, rechazos", "das Lesen des Servers: Abbrüche, Absagen", "la lecture du serveur : coupures, refus", "la lettura del server: interruzioni, rifiuti", "サーバー読取：切断と拒否", "读取服务器：中断与拒绝", "a leitura do servidor: cortes, recusas")],
    ["`test_panel.cpp`", P("settings, serial console, session, update check", "ajustes, consola serie, sesión, comprobación de actualización", "Einstellungen, serielle Konsole, Sitzung, Update-Prüfung", "réglages, console série, session, contrôle de mise à jour", "impostazioni, console seriale, sessione, verifica aggiornamento", "設定、シリアルコンソール、セッション、更新の確認", "设置、串口控制台、会话、更新校验", "definições, consola série, sessão, verificação de atualização")],
    ["`test_screen_model.cpp`", P("the alarms listed, numbers, board pins", "las alarmas listadas, cifras, pines", "gelistete Alarme, Zahlen, Pins", "alarmes listées, chiffres, broches", "allarmi elencati, cifre, pin", "警報一覧、数値、ピン", "警报列表、数值、引脚", "alarmes listados, números, pinos")],
    ["`check_font_glyphs.py`", P("the fonts hold every character", "las fuentes tienen cada carácter", "die Schriften haben jedes Zeichen", "les polices ont chaque caractère", "i font hanno ogni carattere", "フォントに全文字がある", "字体包含全部字符", "os tipos de letra têm cada carácter")],
    ["`check_simulator.py`", P("the simulator follows the schemas", "el simulador cumple los esquemas", "der Simulator folgt den Schemas", "le simulateur respecte les schémas", "il simulatore rispetta gli schemi", "シミュレータがスキーマに従う", "模拟器符合模式", "o simulador cumpre os esquemas")],
    ["`check_base_copies.py`", P("shared files match their source", "los ficheros compartidos coinciden con su origen", "gemeinsame Dateien entsprechen der Quelle", "les fichiers partagés correspondent à leur source", "i file condivisi coincidono con l'origine", "共有ファイルが元と一致", "共享文件与来源一致", "os ficheiros partilhados coincidem com a origem")],
]
TEST_HEAD = P(["File", "What it covers"], ["Fichero", "Qué cubre"], ["Datei", "Was sie abdeckt"], ["Fichier", "Ce qu'il couvre"], ["File", "Cosa copre"], ["ファイル", "対象"], ["文件", "覆盖内容"], ["Ficheiro", "O que cobre"])

BUILD = P(
    "The release carries one file per variant (screen revision, panel and Wi-Fi), built in GitHub Actions, with its hash and its signature, and a complete image written at address 0 with `esptool`; the application image alone is written at 0x20000 and keeps the settings (`flash_screen.py` of the project's tools does it). **Tried on the Guition JC1060P470C with chip revision 3.2 and the new panel; the other variants are built but not tried.** The workflow `Screen pictures (simulator)` draws the screens.",
    "La release lleva un fichero por variante (revisión de pantalla, panel y Wi-Fi), compilado en GitHub Actions, con su hash y su firma, y una imagen completa grabada en la dirección 0 con `esptool`; la imagen de la aplicación sola se graba en 0x20000 y conserva los ajustes. **Probada en la Guition JC1060P470C con chip revisión 3.2 y panel nuevo; las demás variantes se compilan pero no se han probado.** El flujo `Screen pictures (simulator)` dibuja las pantallas.",
    "Das Release enthält eine Datei je Variante (Bildschirmrevision, Panel und WLAN), in GitHub Actions gebaut, mit Hash und Signatur, und ein komplettes Abbild, das mit `esptool` ab Adresse 0 geschrieben wird; das reine Anwendungsabbild wird bei 0x20000 geschrieben und behält die Einstellungen. **Auf der Guition JC1060P470C mit Chip-Revision 3.2 und neuem Panel erprobt; die anderen Varianten werden gebaut, aber nicht erprobt.** Der Workflow `Screen pictures (simulator)` zeichnet die Bildschirme.",
    "La version publiée contient un fichier par variante (révision de l'écran, dalle et Wi-Fi), compilé dans GitHub Actions, avec son empreinte et sa signature, et une image complète écrite à l'adresse 0 avec `esptool` ; l'image de l'application seule s'écrit en 0x20000 et garde les réglages. **Essayée sur la Guition JC1060P470C avec puce révision 3.2 et nouvelle dalle ; les autres variantes sont compilées mais pas essayées.** Le workflow `Screen pictures (simulator)` dessine les écrans.",
    "La release contiene un file per variante (revisione dello schermo, pannello e Wi-Fi), compilato in GitHub Actions, con il suo hash e la sua firma, e un'immagine completa scritta all'indirizzo 0 con `esptool`; la sola immagine dell'applicazione si scrive a 0x20000 e conserva le impostazioni. **Provata sulla Guition JC1060P470C con chip revisione 3.2 e pannello nuovo; le altre varianti si compilano ma non sono provate.** Il workflow `Screen pictures (simulator)` disegna le schermate.",
    "リリースには、画面リビジョン・パネル・Wi-Fi の組み合わせごとに 1 つのファイルがあり、GitHub Actions でビルドしてハッシュと署名を付け、完全イメージは `esptool` でアドレス 0 に書き込みます。アプリケーションのイメージだけなら 0x20000 に書き込み、設定は保持されます。**Guition JC1060P470C（チップ リビジョン 3.2、新パネル）で動作確認済み。他の組み合わせはビルドのみで未確認です。** ワークフロー `Screen pictures (simulator)` が画面を描画します。",
    "发布版本为每个变体（屏幕版本、面板和 Wi-Fi）提供一个文件，在 GitHub Actions 中编译，附带哈希和签名，另有完整映像用 `esptool` 写入地址 0；仅写入应用映像时写到 0x20000，设置会保留。**已在 Guition JC1060P470C（芯片版本 3.2，新面板）上试验；其他变体已编译但未试验。** 工作流 `Screen pictures (simulator)` 绘制各个屏幕。",
    "A release traz um ficheiro por variante (revisão do ecrã, painel e Wi-Fi), compilado no GitHub Actions, com o seu hash e a sua assinatura, e uma imagem completa gravada no endereço 0 com `esptool`; a imagem da aplicação sozinha grava-se em 0x20000 e conserva as definições. **Testada na Guition JC1060P470C com chip revisão 3.2 e painel novo; as outras variantes compilam mas não foram testadas.** O workflow `Screen pictures (simulator)` desenha os ecrãs.",
)

DOES_TEXT = P(
    "Shows the totals, the batteries with their cells and the inverters from ARMOR-SERVER on the board, with the look of the phone app; keeps its settings in flash, joins Wi-Fi (it looks for the networks around), takes a fixed address, shows the time in the chosen zone, goes dark after a time, asks for a PIN, and looks once a day for a signed update that a person installs by a touch. A checker of batteries and inverters (read only, off until its warning is read) gives a verdict with the reasons and the faults the unit lists, over the RS485 of the board and, with an adapter board, RS232, a TTL UART and CAN; so far tested only against simulated units.",
    "Muestra los totales, las baterías con sus celdas y los inversores de ARMOR-SERVER en la placa, con el aspecto de la app del móvil; guarda sus ajustes en flash, se une a la Wi-Fi (busca las redes de alrededor), admite una dirección fija, muestra la hora en la zona elegida, se apaga tras un tiempo, pide un PIN y busca una vez al día una actualización firmada que una persona instala con un toque. Un comprobador de baterías e inversores (solo lectura, apagado hasta leer su aviso) da un veredicto con los motivos y los fallos que lista la unidad, por el RS485 de la placa y, con una placa de adaptación, RS232, un UART TTL y CAN; hasta ahora probado solo con unidades simuladas.",
    "Zeigt die Summen, die Batterien mit ihren Zellen und die Wechselrichter von ARMOR-SERVER auf der Platine, mit dem Aussehen der Handy-App; speichert seine Einstellungen im Flash, verbindet sich mit dem WLAN (sucht die Netze in der Nähe), nimmt eine feste Adresse, zeigt die Uhrzeit in der gewählten Zone, wird nach einer Zeit dunkel, fragt nach einer PIN und sucht einmal am Tag ein signiertes Update, das eine Person per Fingertipp installiert. Ein Prüfer für Batterien und Wechselrichter (nur Lesen, aus, bis die Warnung gelesen ist) gibt ein Urteil mit den Gründen und den vom Gerät gemeldeten Fehlern, über den RS485 der Platine und mit einer Adapterplatine über RS232, einen TTL-UART und CAN; bisher nur mit simulierten Geräten getestet.",
    "Montre sur la carte les totaux, les batteries avec leurs cellules et les onduleurs d'ARMOR-SERVER, avec l'aspect de l'appli mobile ; garde ses réglages en flash, rejoint le Wi-Fi (cherche les réseaux alentour), accepte une adresse fixe, affiche l'heure dans le fuseau choisi, s'éteint après un temps, demande un PIN et cherche une fois par jour une mise à jour signée qu'une personne installe d'un toucher. Un testeur de batteries et d'onduleurs (lecture seule, éteint tant que son avertissement n'est pas lu) donne un verdict avec les motifs et les défauts listés par l'appareil, par le RS485 de la carte et, avec une carte d'adaptation, RS232, un UART TTL et CAN ; testé pour l'instant seulement sur des appareils simulés.",
    "Mostra sulla scheda i totali, le batterie con le loro celle e gli inverter di ARMOR-SERVER, con l'aspetto dell'app mobile; conserva le impostazioni in flash, si collega al Wi-Fi (cerca le reti intorno), accetta un indirizzo fisso, mostra l'ora nel fuso scelto, si spegne dopo un po', chiede un PIN e cerca una volta al giorno un aggiornamento firmato che una persona installa con un tocco. Un verificatore di batterie e inverter (sola lettura, spento finché non si legge l'avviso) dà un verdetto con i motivi e i guasti elencati dall'unità, tramite l'RS485 della scheda e, con una scheda di adattamento, RS232, un UART TTL e CAN; finora provato solo su unità simulate.",
    "ARMOR-SERVER の合計、セル付きバッテリー、インバーターを基板上でスマホアプリと同じ見た目で表示します。設定をフラッシュに保存し、Wi-Fi に接続（周囲のネットワークを検索）、固定アドレス、選んだタイムゾーンの時刻表示、一定時間後の消灯、PIN の要求に対応し、署名付き更新を 1 日 1 回確認して、人がタッチでインストールします。電池とインバーターのチェッカー（読み取り専用、警告を読むまでオフ）が、基板の RS485、および変換基板があれば RS232、TTL UART、CAN を通して、判定と理由、機器が報告する故障の一覧を出します。今のところ模擬機器でのみ試験済みです。",
    "在电路板上按手机应用的外观显示 ARMOR-SERVER 的总量、带电芯的电池组和逆变器；把设置保存在闪存中，连接 Wi-Fi（搜索周围的网络），支持固定地址，按所选时区显示时间，一段时间后熄屏，要求输入 PIN，并每天检查一次签名更新，由人点按安装。电池与逆变器检测器（只读，读完警告前保持关闭）通过电路板的 RS485，以及配合转接板的 RS232、TTL UART 和 CAN，给出结论、原因和设备列出的故障；目前只用模拟设备测试过。",
    "Mostra os totais, as baterias com as suas células e os inversores do ARMOR-SERVER na placa, com o aspeto da app do telemóvel; guarda as definições na flash, liga-se ao Wi-Fi (procura as redes à volta), aceita um endereço fixo, mostra a hora no fuso escolhido, apaga-se passado um tempo, pede um PIN e procura uma vez por dia uma atualização assinada que uma pessoa instala com um toque. Um verificador de baterias e inversores (só leitura, desligado até ler o aviso) dá um veredicto com os motivos e as falhas que a unidade lista, pelo RS485 da placa e, com uma placa de adaptação, RS232, um UART TTL e CAN; até agora testado só com unidades simuladas.",
)
DOES_NOT_TEXT = P(
    "Send an order to a battery (none is written), solve the problems of the Wi-Fi radio yet, or install an update by itself.",
    "Enviar órdenes a una batería (no hay ninguna escrita), resolver aún los problemas de la radio Wi-Fi ni instalar una actualización por sí sola.",
    "Befehle an eine Batterie senden (keiner ist geschrieben), die WLAN-Funkprobleme schon lösen oder ein Update von allein installieren.",
    "Envoyer un ordre à une batterie (aucun n'est écrit), résoudre déjà les problèmes de la radio Wi-Fi ni installer une mise à jour seul.",
    "Inviare ordini a una batteria (nessuno è scritto), risolvere già i problemi della radio Wi-Fi né installare un aggiornamento da solo.",
    "バッテリーへの命令送信（命令は実装なし）、Wi-Fi 無線の問題の解決、更新の自動インストールは行いません。",
    "向电池发送指令（尚未编写任何指令）、解决 Wi-Fi 无线问题，或自行安装更新。",
    "Enviar ordens a uma bateria (nenhuma está escrita), resolver já os problemas da rádio Wi-Fi nem instalar uma atualização sozinho.",
)
NEXT_ITEMS = P(
    ["The first power-up on the board with the board check screen.", "Try the sign-in, the reading link, Wi-Fi and an update on the board.", "Try the setup with the keyboard on the screen on the board.", "The board layer shared with ARMOR-NODE-HMI.", "Try the checker on real batteries and inverters with the adapter board."],
    ["El primer encendido en la placa con la pantalla de comprobación.", "Probar en la placa el inicio de sesión, el enlace de lectura, la Wi-Fi y una actualización.", "Probar en la placa la configuración con el teclado en pantalla.", "La capa de placa compartida con ARMOR-NODE-HMI.", "Probar el comprobador con baterías e inversores reales y la placa de adaptación."],
    ["Das erste Einschalten auf der Platine mit dem Platinentest.", "Anmeldung, Leseanbindung, WLAN und ein Update auf der Platine erproben.", "Die Einrichtung mit der Bildschirmtastatur auf der Platine erproben.", "Die mit ARMOR-NODE-HMI gemeinsame Platinenschicht.", "Den Prüfer mit echten Batterien und Wechselrichtern und der Adapterplatine erproben."],
    ["La première mise sous tension avec l'écran de contrôle.", "Essayer sur la carte la connexion, le lien de lecture, le Wi-Fi et une mise à jour.", "Essayer sur la carte la configuration avec le clavier à l'écran.", "La couche carte partagée avec ARMOR-NODE-HMI.", "Essayer le testeur sur de vraies batteries et de vrais onduleurs avec la carte d'adaptation."],
    ["La prima accensione sulla scheda con la schermata di controllo.", "Provare sulla scheda l'accesso, il collegamento di lettura, il Wi-Fi e un aggiornamento.", "Provare sulla scheda la configurazione con la tastiera sullo schermo.", "Lo strato di scheda condiviso con ARMOR-NODE-HMI.", "Provare il verificatore con batterie e inverter reali e la scheda di adattamento."],
    ["基板確認画面を使った基板での初回起動。", "基板上でサインイン、読み取り接続、Wi-Fi、更新を試す。", "基板上で画面キーボードによる設定を試す。", "ARMOR-NODE-HMI と共有する基板レイヤー。", "変換基板を使って実際のバッテリーとインバーターでチェッカーを試す。"],
    ["借助电路板检查界面在板上首次上电。", "在板上试验登录、读取连接、Wi-Fi 和更新。", "在板上试验用屏幕键盘进行设置。", "与 ARMOR-NODE-HMI 共享的板级层。", "用转接板在真实的电池和逆变器上试用检测器。"],
    ["O primeiro arranque na placa com o ecrã de verificação.", "Experimentar na placa o início de sessão, a ligação de leitura, o Wi-Fi e uma atualização.", "Experimentar na placa a configuração com o teclado no ecrã.", "A camada de placa partilhada com o ARMOR-NODE-HMI.", "Experimentar o verificador com baterias e inversores reais e a placa de adaptação."],
)

ALT = P(
    "ARMOR-NODE-SOLAR-HMI architecture: the simulator, the tested core and the server",
    "Arquitectura de ARMOR-NODE-SOLAR-HMI: el simulador, el núcleo probado y el servidor",
    "Architektur von ARMOR-NODE-SOLAR-HMI: Simulator, getesteter Kern und Server",
    "Architecture d'ARMOR-NODE-SOLAR-HMI : le simulateur, le cœur testé et le serveur",
    "Architettura di ARMOR-NODE-SOLAR-HMI: il simulatore, il nucleo provato e il server",
    "ARMOR-NODE-SOLAR-HMI の構成：シミュレータ、テスト済みコア、サーバー",
    "ARMOR-NODE-SOLAR-HMI 架构：模拟器、经过测试的核心和服务器",
    "Arquitetura do ARMOR-NODE-SOLAR-HMI: o simulador, o núcleo testado e o servidor",
)
DESIGN = P("[Design](docs/DESIGN.md): the rules and the plan", "[Diseño](docs/DESIGN.md): las reglas y el plan", "[Entwurf](docs/DESIGN.md): Regeln und Plan", "[Conception](docs/DESIGN.md) : les règles et le plan",
           "[Progetto](docs/DESIGN.md): le regole e il piano", "[設計](docs/DESIGN.md)：ルールと計画", "[设计](docs/DESIGN.md)：规则与计划", "[Conceção](docs/DESIGN.md): as regras e o plano")
FIRST = P(
    "Before a pull request run `python tools/armor_project_tool.py build-test .` and `python -I tools/armor_ci_validate.py`: both must pass. See [CONTRIBUTING.md](CONTRIBUTING.md) and the [code of conduct](CODE_OF_CONDUCT.md).",
    "Antes de un pull request ejecuta `python tools/armor_project_tool.py build-test .` y `python -I tools/armor_ci_validate.py`: ambos deben pasar. Consulta [CONTRIBUTING.md](CONTRIBUTING.md) y el [código de conducta](CODE_OF_CONDUCT.md).",
    "Führe vor einem Pull Request `python tools/armor_project_tool.py build-test .` und `python -I tools/armor_ci_validate.py` aus: Beides muss bestehen. Siehe [CONTRIBUTING.md](CONTRIBUTING.md) und den [Verhaltenskodex](CODE_OF_CONDUCT.md).",
    "Avant une pull request, lancez `python tools/armor_project_tool.py build-test .` et `python -I tools/armor_ci_validate.py` : les deux doivent réussir. Voir [CONTRIBUTING.md](CONTRIBUTING.md) et le [code de conduite](CODE_OF_CONDUCT.md).",
    "Prima di una pull request esegui `python tools/armor_project_tool.py build-test .` e `python -I tools/armor_ci_validate.py`: devono passare entrambi. Vedi [CONTRIBUTING.md](CONTRIBUTING.md) e il [codice di condotta](CODE_OF_CONDUCT.md).",
    "プルリクエストの前に `python tools/armor_project_tool.py build-test .` と `python -I tools/armor_ci_validate.py` を実行してください。両方の成功が必要です。[CONTRIBUTING.md](CONTRIBUTING.md) と[行動規範](CODE_OF_CONDUCT.md)を参照してください。",
    "提交拉取请求前请运行 `python tools/armor_project_tool.py build-test .` 和 `python -I tools/armor_ci_validate.py`：两者都必须通过。参见 [CONTRIBUTING.md](CONTRIBUTING.md) 和[行为准则](CODE_OF_CONDUCT.md)。",
    "Antes de um pull request execute `python tools/armor_project_tool.py build-test .` e `python -I tools/armor_ci_validate.py`: ambos têm de passar. Consulte [CONTRIBUTING.md](CONTRIBUTING.md) e o [código de conduta](CODE_OF_CONDUCT.md).",
)


def bullets(items):
    return "\n".join(f"* {item}" for item in items)


def words(lg):
    run = code(lg, [("python tools/armor_project_tool.py build-test .", CMD), ("build/host/solar_sim cell-high", SIM)])
    return {
        "tagline": TAGLINE[lg],
        "honest": HONEST[lg],
        "glance": [list(row) for row in zip(GLANCE_LABELS[lg], GLANCE_VALUES[lg], strict=True)],
        "status": {area: note[lg] for area, note in STATUS.items()},
        "docs": [DESIGN[lg]],
        "contributing_first": FIRST[lg],
        "languages_extra": "",
        "body": {
            "overview": bullets(OVERVIEW[lg]),
            "role": ROLE[lg],
            "architecture": arch(lg, REPO, ALT[lg]),
            "features": bullets(FEATURES[lg]),
            "security": table(lg, "threat", SECURITY[lg]),
            "quickstart": f"{REQ[lg]} {REQS[lg]}\n\n{run}",
            "testing": code(lg, ["python tools/armor_project_tool.py build-test .", "python -I tools/armor_ci_validate.py"]) + "\n\n" + table(lg, TEST_HEAD[lg], TEST_ROWS),
            "build": BUILD[lg],
            "structure": structure(lg, REPO),
            "roadmap": f"{LIMITS[lg]}\n\n* {DOES[lg]}: {DOES_TEXT[lg]}\n* {DOES_NOT[lg]}: {DOES_NOT_TEXT[lg]}\n\n{NEXT[lg]}\n\n{bullets(NEXT_ITEMS[lg])}",
        },
    }


TEXT = {lg: words(lg) for lg in ("en", "es", "de", "fr", "it", "ja", "zh", "pt")}
