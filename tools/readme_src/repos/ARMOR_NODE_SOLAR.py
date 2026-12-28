# The facts that do not depend on the language, and the words of every language, of ARMOR-NODE-SOLAR, in the universal README layout.
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.

from readme_src._kit import structure

FACTS = {
  "emoji": "☀️",
  "layout": "universal",
  "license_badge": "License-GPL%203.0--or--later-blue",
  "status": [
    [
      "software",
      "green",
    ],
    [
      "tests",
      "green",
    ],
    [
      "protocols",
      "yellow",
    ],
    [
      "ui",
      "yellow",
    ],
    [
      "hardware",
      "yellow",
    ],
    [
      "security",
      "orange",
    ],
    [
      "updates",
      "yellow",
    ],
    [
      "writing",
      "orange",
    ],
    [
      "integration",
      "yellow",
    ],
    [
      "docs",
      "green",
    ],
  ],
  "badges": [
    [
      "Language",
      "C%2B%2B17",
      "00599c",
    ],
    [
      "Devices",
      "Voltronic%20%C2%B7%20Pylontech",
      "ffb020",
    ],
    [
      "Tests",
      "{{fact:ctest_cpp:ARMOR-NODE-SOLAR}}%20host%20programs",
      "2ea44f",
    ],
  ],
}

TEXT = {
  "en": {
    "tagline": "Solar gateway node: reads inverters and batteries through up to ten serial ports (ESP32-S3 firmware, its web panel and the protocol library)",
    "honest": "The firmware builds in the ESP-IDF 5.5.5 container, its core (the settings, the exchange with each kind of equipment, the arithmetic of the emulated UART, the Bluetooth channel, the release and signature checks: 33,000+ checks in {{fact:ctest_cpp:ARMOR-NODE-SOLAR}} test programs) is tested on a computer with stand-in equipment, the messages it makes are accepted by ARMOR-COMMON and the panel was exercised in a browser against a stand-in node. **On a real board it has read Pylontech batteries through its ports and a 5 kW PI30 inverter over RS232, served Wi-Fi, MQTT and the web panel, run on the ESP32-S3-ETH board and been updated over the network, and the batteries are seen with all their cells in ARMOR-STUDIO and in the phone app.** Apart from resetting a battery's counters, ordered from the solar screen, nothing has been written to a battery; the rest is not confirmed on hardware. The ANT-BMS frames in its tests were captured by other people on their own units: this project has not read one itself.",
    "glance": [
      [
        "Role",
        "Solar field node for ESP32-S3: inverters and batteries (family: Field Nodes, parent: ARMOR-COMMON)",
      ],
      [
        "Stack",
        "C++17, ESP-IDF 5.5.5, ESP32-S3",
      ],
      [
        "Tests",
        "{{fact:ctest_cpp:ARMOR-NODE-SOLAR}} host programs and {{fact:ctest_python:ARMOR-NODE-SOLAR}} Python checks (`ctest`)",
      ],
      [
        "Equipment",
        "Voltronic / MPP Solar inverters, Pylontech batteries, ANT-BMS; 10 serial ports",
      ],
      [
        "Runs on",
        "ESP32-S3-WROOM-1 N16R8 or Waveshare ESP32-S3-ETH; host tests on any computer",
      ],
      [
        "On real hardware",
        "Reading Pylontech batteries and a 5 kW PI30 inverter, Wi-Fi, the ESP32-S3-ETH board, MQTT, the web panel and an update over the network. Writes to batteries: only the counter reset. Evidence level: bench only (a board on the maintainer's bench); not proven in the field",
      ],
      [
        "License",
        "GPL-3.0-or-later",
      ],
    ],
    "status": {
      "software": "The firmware builds in the ESP-IDF 5.5.5 container for both boards (Wi-Fi and Ethernet).",
      "tests": "33,000+ checks in {{fact:ctest_cpp:ARMOR-NODE-SOLAR}} host programs pass (`ctest`): the settings, the exchange with each kind of equipment, the emulated UART, the Bluetooth channel and the release checks.",
      "protocols": "The Voltronic, Pylontech and ANT-BMS frames, checksums and readings are checked against the documented frames and recorded samples; Pylontech batteries and an inverter have been read on a board.",
      "ui": "The web panel has been used on a board, and is also exercised in a browser against a mock of the node.",
      "hardware": "Tried on a board: reading Pylontech batteries and a 5 kW PI30 inverter over RS232, Wi-Fi, the ESP32-S3-ETH board, MQTT, the web panel, the silent-port detection and an update over the network. The only write tried on a battery is the counter reset.",
      "security": "The set-up code, the login with a limit on wrong passwords, the Bluetooth PIN and the signed updates are tested on the host; there has been no independent review.",
      "updates": "The hash and Ed25519 signature checks and the rollback logic pass on the host; an update over the network has been done on a board.",
      "writing": "Writing to Pylontech batteries is off by default; on a real battery only the reset of its counters has been tried, the rest only against a simulator.",
      "integration": "The messages of the node are validated against the shared schemas and conformance vectors of ARMOR-COMMON. Its MQTT client is played against a real Mosquitto in the tests, and MQTT has been tried on a board.",
      "docs": "Eight languages, the firmware guide, the wiring notes and the changelog are up to date.",
    },
    "docs": [
      "[Node firmware](docs/NODE_FIRMWARE.md): the board, the ports, the first start and the bench checklist",
      "[Wiring](docs/NODE_HARDWARE.md), [protocols](docs/PROTOCOLS.md) and [messages](docs/SOLAR_MESSAGES.md)",
      "[Battery maintenance](docs/BATTERY_MAINTENANCE.md) and its [bench test plan](docs/BATTERY_BENCH_TEST_PLAN.md)",
      "[Studio menus](docs/STUDIO_MENUS.md), [bench tests](docs/BENCH_TESTS.md), [compatibility table](docs/COMPATIBILITY.md), [set-up code](docs/SETUP_CODE.md) and [Bluetooth provisioning](docs/BLE_PROVISIONING.md)",
    ],
    "contributing_first": "Before a pull request run `ctest --test-dir build/host` and `python -I tools/armor_ci_validate.py`: it must pass. See [CONTRIBUTING.md](CONTRIBUTING.md) and the [code of conduct](CODE_OF_CONDUCT.md).",
    "languages_extra": "",
    "body": {
      "overview": r"""* **Two boards, one firmware:** an ESP32-S3-WROOM-1 N16R8 on Wi-Fi (the default) and the Waveshare ESP32-S3-ETH on its Ethernet cable (DHCP or a fixed address; its own Wi-Fi network is kept to reach it from a phone). The image is chosen when it is built (`tools/build_node.sh generic s3-wifi` or `generic s3-eth`); the pin table, the default pins of the ports and the way in follow the board, and an image is only for its own board. Both build and are host-tested; the Wi-Fi one has run on a board, the Ethernet one has not been tried.
* **The firmware of the node** (ESP32-S3-WROOM-1 N16R8 on Wi-Fi, or the Waveshare ESP32-S3-ETH on its cable): ten serial ports, three hardware UARTs and seven emulated ones (up to 19200 baud), each independent and each reading an inverter, a battery or a raw monitor, so a node may read only inverters, only batteries or a mix.
* **The node's web panel,** the radar nodes' too: set-up with a code shown on the USB console, login and users, Wi-Fi (station and access point), broker, update over the air with rollback, log, HTTPS, and the pages of the ports (with what each one hears, for protocols not decoded yet) and of the readings, in eight languages.
* **Readings page of the panel:** the whole system added up, a section for each port and a card for each battery with its 15 or 16 cells as bars coloured by voltage, state of charge, current, temperatures, health and a soft blink on an alarm. The readings are asked for one port at a time, and the data of the ports is kept in the external memory, so that four stacks of batteries leave the internal memory free (checked on the host only).
* **Voltronic / MPP Solar inverters** (Axpert, PIP, InfiniSolar and clones), RS232 at 2400 baud: the frames and their CRC, and the readings `QPIGS` (grid, output, battery, PV, status bits), `QMOD` (mode), `QPIWS` (warnings and faults by name) and `QPIRI` (ratings). Only reading commands can be built: a setting changes how the house is fed. Three dialects, chosen on the port or found by it (*auto*): PI30, REVO (another `QPIGS`, checksum replies) and PI18 (`^P005GS`: InfiniSolar V, LV5048, SunGoldPower), read only.
* **Other protocols, one catalogue:** Modbus inverters and chargers (EASun SMG II, SRNE), DALY, JBD and JK battery boards, Victron VE.Direct and the PI41 and PI34 variants of the Voltronic family, each a port type of its own ([protocols](docs/PROTOCOLS.md)). Written from the public documents and tried on a computer only. An inverter that never answers its mode or warnings is still read, and the raw view of a port shows what was sent and the last error. A Modbus port can also read a charge controller from a register table ("SRNE MPPT (register table)", off by default; not tried on a controller).
* **Batteries over Modbus RTU, Seplos and Growatt:** PACE, DALY, JK and Seplos V3 batteries (functions 03 and 04 only, registers from public documents), Seplos 2.0 telemetry and Growatt inverters (input registers). The node only reads them; none of this equipment has been connected (simulator only).
* **Probe a silent port:** a diagnosis launched from the panel that sweeps speeds, formats and polarities with reading questions only (never an order that writes), keeps every byte sent and received, and tells an echo from an answer and from silence. The silent-port detection has been tried on a board.
* **Dyness B4850 / Turbo Energy in its Growatt mode (read only):** a battery with its DIP switches in the "Growatt SPF over RS485" mode ignores every Pylontech question, so the node has a driver of its own, `growatt-bms` (a variant of the Pylontech port: 9600 baud 8N1, addresses 1 to 16, Modbus RTU function `0x03` only; function `0x10` is never built). It reads the registers `0x0010` to `0x001F` and, when the battery answers them, `0x0020` to `0x002F`: state of charge, voltage, current, temperature, charge and discharge limits, capacity, cycles, state of health, status, error, warning and extended error words by name and the cell extremes, sent to the server, Studio and the screen in the same battery message as the other Pylontech batteries. The panel offers it as "Dyness B4850 / Turbo Energy (RS485, Growatt mode)" in the brand list and in the RS-485 profile (address 1, 9600 baud), and the port probe also asks the Growatt BMS questions (slaves 0 to 16, at 9600 and 19200 baud). The unit of the maximum charge current, the sign of the current and the bits of the state of health are readings of the public document that it does not settle. Tried only with the simulator, not on a battery: the test on a real battery is pending on the bench.
* **Total silence says to swap A and B first:** when not one byte comes back in any combination (and no framing error), the probe cannot tell an RS-485 line with A and B swapped from a dead one, so its verdict ("This is wiring, not a protocol") lists the checks in this order: swap A and B (the most frequent cause), the RJ45 pins of the battery (Pylontech and Dyness: pin 1 = 485A, pin 2 = GND, pin 3 = 485B, as in the maker's manual), the address DIP switches, that the cable is on the battery's RS-485 port (not CAN or the link port), one battery only at first, and a restart of the battery after each change. The same text is in the probe record of the firmware, in the panel (eight languages) and in [docs/NODE_FIRMWARE.md](docs/NODE_FIRMWARE.md); no protocol changes. Tested on a computer, not on a board.
* **An unreadable port says why:** the *Ports* page tells whether only zeros arrive, the node's own question comes back, the bytes are unreadable (speed, level or polarity), another equipment writes readable text or a frame is never whole, with the speed, pins, polarity, byte count and last bytes; the console of a slave Pylontech battery is said so, and a module that does not answer its data sheet is marked on the *Readings* page. Tested on a computer; not tried on a board.
* **A web request that does not end is said:** after 20 seconds on the same request the log names it, with the internal memory at that moment, and the health report takes it to the server although the panel does not answer; a request of 5 seconds or more is a warning. Tested on a computer; not tried on a board.
* **Battery limits and system charge:** the limits that mark a cell, the spread between cells and the temperature are settings of the node (defaults 2.80 / 3.00 / 3.55 / 3.65 V, 50 / 100 mV, 0 / 50 °C), and the state of charge of the whole system is weighted by capacity, with no figure when a stack does not say its own.
* **Pylontech batteries** (US2000, US3000, US5000): the console's `pwr` table (every module's voltage, current, temperatures and state of charge), `bat <n>` (the voltage and temperature of every cell) and `info <n>` (model, remaining and full capacity, cycles), summarised as one stack with its total capacity and energy, and the RS485 frame with its two checks. The formats are written from memory of the public console and may differ between firmwares. The columns are found by the header's names (the US5000 V2.3 layout with its Id columns, MosTempr and SysAlarm.St included), the remaining charge and the balancing come from `bat`, and the model, rated capacity and cycles from `info` and `stat`, asked once and kept for half an hour. With the port set to "RS485 frames" (off by default), the analogue values of the whole stack and the master's charge limits are read over RS485, reading only; not tried on a battery or a board.
* **What a Pylontech module tells about itself:** its model and the versions of its board and software, its cells and the current it allows, the counters of its life (`stat`), the health of each cell (`soh`, the abnormal one marked) and the newest entry of its event log, with the protection names exactly as the console prints them. The console only reads, and an administrator can download what a port heard as a text file.
* **The messages of the node** (`armor/solar/<node>/<device>/state`, one per inverter or battery stack), defined in ARMOR-COMMON with schemas and conformance vectors; what the ports make is checked against them.
* **ANT-BMS batteries** (the black boards of home-made packs, 7S to 32S), 3.3 V UART at 19200 baud: both protocols of its firmware (the node asks in one and then in the other and keeps to the one that answers), with the cells, temperatures, state of charge, current, capacities and the states of the MOSFETs and the balancer, checked against frames captured on four real models. Reading only: its write commands can disconnect a battery under load. A button on the ports page also reads the BMS's model, version and 56 protection and balancing settings (newer protocol), read only.
* **Configuration from a phone over Bluetooth,** the same channel as the radar node's: the ARMOR app finds the node as `ARMOR-XXXXXX` and sets its name, Wi-Fi, address, broker and Bluetooth mode with the panel's users and set-up code ([the protocol](docs/BLE_PROVISIONING.md)). It listens only while the node has no user, unless told otherwise. The radio side has never run on a board.
* **The base board with multiplexers (the *mux* profile):** three hardware UARTs, each behind a 74HC4052, serve up to eight ports in groups of 4, 2 and 2 that take turns on their line, each port with its own speed and polarity, and one LED per port through a 74HC595; the cells of a tall Pylontech stack can be read in rotation. For an inverter in the standard dialect, the **second PV input** (`QPIGS2`) and the **units of a parallel system** (`QPGS`) are optional readings. None of it has run on a board.
* **Signed over-the-air updates:** the node installs from GitHub only an image whose SHA-256 matches and that carries a valid Ed25519 signature of the maintainer (the public key is in the firmware, the private one never leaves the maintainer); a file uploaded by hand by an administrator in the panel is still accepted. The pages and messages of the panel are in eight languages.
* **Bluetooth pairing with a PIN:** the six-digit PIN is derived from the set-up code, printed on the USB console and shown to an administrator in the panel; the phone has to enter it before it may write the node's settings.
* **Not yet:** the ANT-BMS's Bluetooth link (the node uses the cable, the more stable of the two) and writes to a real battery other than the counter reset.
* **Only the house may use the panel:** the panel answers the private network by default (or the networks its owner lists, such as a VPN), refuses a list that would lock out whoever saves it, counts wrong passwords for each person as well as each address, and works behind the server's proxy so that it can be reached from outside the house without publishing the node.
* **Unknown is not none:** a REVO inverter has no warning query, so its message carries `warnings_known: false` and Studio shows the warnings as unknown instead of "none".
* **Optional encrypted link to the broker (TLS):** off by default, so the node talks plain MQTT as before. A switch and a box for the certificate of the installation's own authority (PEM, at most 2 KB) in the Broker page make it connect with `mqtts://`, trust that authority only and check that the broker's certificate was made for the address it reached; anything that is not one PEM certificate is refused. Covered by host tests; the handshake has not been run on a board yet.
* **Health report:** about once a minute the node publishes how long it has been up and why it last restarted, its free memory, its link and Wi-Fi signal, how many times it connected to the broker and the last error it logged (`armor/health/<node>`, the `node_health` contract of ARMOR-COMMON). The code that builds it is shared by every node and tested on a computer; it has not run on a board.
* **Writing to Pylontech batteries (off by default):** typed operations only - clock, counters and logs, restart, capacity, the reset of the charge level, limits and protections, outputs, serial number, external memory and an expert console with a block list - in two steps (arm, then execute with a one-time token), with the battery read before and after, the service password kept only in the node and a simulated console for the tests. Untried on a real battery: see the [bench test plan](docs/BATTERY_BENCH_TEST_PLAN.md).
* **Control from the server:** Studio can restart the node cleanly, pause it for up to an hour (it resumes by itself), put its work in standby (no end, kept across restarts, the node stays connected and keeps answering), make it show itself, ask for a diagnostics snapshot and mark it as in maintenance (`armor/control/<node>/...`, the `node_control` contract of ARMOR-COMMON). Every order takes two steps with a one-time token that belongs to that operation, only the server may write them on the broker, and there is no factory reset, no erase and no deep sleep. While the node is paused or in standby it writes no battery (a running operation can still be cancelled) and keeps reading the inverters and batteries. The code is shared by every node and tested on a computer; it has not run on a board.
* **Absurd values are named, not hidden:** when an inverter sends a number beyond what is possible, the node holds it at the contract's limit and names it in `clamped`, so the server shows it as not real; and the raw dump of a port is only made while the panel is looking at it.
* **Diagnostics without a cable:** after a start that was not clean (a crash, a watchdog, a sag of the supply, a failed allocation) the health report says why for ten minutes; a crash leaves its core dump to look at, download or erase from the panel; the stored settings are copied before every firmware install and recovered if an update damages them; and an administrator can ask the node, through the server, for a diagnostic package or its log with a one-time token.
* **Sealing of stored secrets:** on by default on a node set up from now on (`security.seal_secrets`, or the server's `nodes.nvs_encryption`). When on, the passwords, tokens, keys, PINs and password hashes the node stores are kept sealed with ChaCha20-Poly1305 and everything else stays readable; turning it on or off rewrites them with nothing lost, even if the node stops half-way. No eFuse is burned and the flash is not encrypted: the key lives in a partition of the same chip, so it does **not** protect against someone who holds the board, and a node installed before that partition existed keeps its secrets as they were until it is flashed with the new partition table.""",
      "role": r"""ARMOR-NODE-SOLAR is the gateway between the house's solar equipment and the family. It reads inverters and batteries through up to ten serial ports and publishes what it reads for [ARMOR-SERVER](https://github.com/JuanenRac/ARMOR-SERVER), which keeps the history, the sums and the alarms; the *Inverters* and *Batteries* menus of [ARMOR-STUDIO](https://github.com/JuanenRac/ARMOR-STUDIO) and the Solar screen of [ARMOR-ANDROID-CONTROL](https://github.com/JuanenRac/ARMOR-ANDROID-CONTROL) show it. It only reads: it never writes a setting to any equipment.

| Name | How | What for |
|---|---|---|
| ARMOR-SERVER | MQTT `armor/solar/<node>/<device>/state` | Receives one message per inverter or battery stack; orders the maintenance of a battery |
| ARMOR-STUDIO | menus, panel link | Shows inverters and batteries and opens the node's panel |
| ARMOR-ANDROID-CONTROL | Bluetooth | Sets the node up in the field and shows the energy screens |
| ARMOR-COMMON | solar contract | The messages are checked against its schemas; the common firmware is copied from it |""",
      "architecture": r"""<p align="center">
  <img src="images/architecture.svg" alt="ARMOR-NODE-SOLAR architecture: who calls it, what it holds and what it depends on" width="100%">
</p>""",
      "security": r"""| Threat | Defence |
|---|---|
| Passwords in clear or compiled in | PBKDF2-HMAC-SHA256 with 10 000 rounds; no password in the firmware (a node with no user enters set-up); at most 4 users (admin or viewer) and 8 to 64 characters; at most 6 sessions, 30 minutes idle |
| Taking a freshly flashed node | Set-up needs a start-up code: the one of the build (`CONFIG_ARMOR_SETUP_CODE`) or a random one kept in flash and shown on the USB console; with a fleet secret it is `HMAC-SHA256(secret, MAC)`; it is also the key of the set-up Wi-Fi (WPA2, never bridged) |
| The panel reached from the internet | It answers the private networks of a house by default (10/8, 172.16/12, 192.168/16, 169.254/16, 127/8 and 100.64/10 where some VPNs live); the setting `web.admin_sources` lists other IPv4 addresses and networks (8 entries, 120 characters); anything outside is refused except the public identity `GET /api/v1/session`; a list that would lock out the person saving it is rejected |
| The panel in clear over HTTP | HTTPS on 443 with a certificate the node makes itself (self-signed, in flash, SHA-256 fingerprint shown to compare); the panel can be http, https or both; the session cookie is always HttpOnly and SameSite=Strict (and Secure over TLS) |
| A fake firmware from GitHub | An image is installed only with a matching SHA-256 and a valid Ed25519 signature made with the maintainer's key (`no_checksum`, `no_signature`, `bad_signature`, `checksum_mismatch`, `wrong_firmware`, `not_newer`, `version_mismatch` refuse it); a manual upload by an administrator is not checked: an explicit limit |
| Hijacking the Bluetooth set-up | A 6-digit PIN derived from the set-up code, shown on the USB console and to an administrator; the phone must type it before writing settings; the set-up window lasts `CONFIG_ARMOR_BLE_SETUP_MINUTES` (10 by default, 1 to 120) |
| A remote order that does harm | Two steps with a single-use token tied to that operation; only the server may write those topics to the broker; a pause lasts one hour at most; there is no factory reset, no erase and no deep sleep by remote order |
| Stored secrets read by someone who has the board | On a new node (on by default on a node set up from now on, switch `security.seal_secrets` or the server's `nodes.nvs_encryption`): ChaCha20-Poly1305 for passwords, tokens, keys, PINs and hashes. It does not encrypt the flash or burn an eFuse: the key is in a partition of the same chip, so it does not protect against whoever holds the board |
| The broker link in clear | Optional TLS (`mqtts://`) with the owner's own authority (PEM up to 2 KB) and a check of the name; off by default. The handshake has only run in host tests, not on a board |
| A battery written by mistake or by an attacker | Three locks: the node setting `battery.write_enabled` (administrators) with the battery's service password, the server's `ARMOR_BATTERY_WRITE=1`, and the broker's access list for `armor/solar/<node>/maintenance/command` and `.../result` |
| A repeated or stolen write order | Two steps (arm, then run with a single-use token), an arming window of 120 s, 30 s of cooldown between writes to a port, 3 failures in 10 minutes lock it for 5; the battery's serial number is typed again, the battery must be idle and without a critical alarm, and a firmware image is kept for 30 minutes and checked |
| Writing to an inverter or an ANT-BMS | The write commands of an inverter (a setting changes how the house is fed) and of an ANT-BMS (it can disconnect a battery under load) cannot even be built |
| Absurd numbers shown as real | A value beyond what is possible is held at the limit of the contract and named in `clamped`, so the server shows it as not real; a REVO inverter has no warning query, so its message says `warnings_known: false` instead of claiming no warnings |

A 5 kW PI30 inverter and Pylontech batteries have been read on a board, the other inverter dialects have not; the formats are written from public documents and from memory, and the ANT-BMS frames of the tests were captured by other people. Read [docs/BATTERY_MAINTENANCE.md](docs/BATTERY_MAINTENANCE.md) and [SECURITY.md](SECURITY.md).""",
      "interfaces": r"""| Part | What it sets |
|---|---|
| MQTT | `armor/solar/<node>/<device>/state` (one message per inverter or battery stack, kind `inverter` or `battery` of the ARMOR-COMMON contract), `armor/solar/<node>/maintenance/{command,result}`, `armor/health/<node>` (last will), `armor/control/<id>/{command,result,maintenance}` and `armor/control/all/command` |
| Ports | 10 serial ports (3 hardware UARTs and 7 emulated, up to 19200 baud when emulated); per port a type: `voltronic` (2400 baud, every 5 s), `pylontech` (115200, every 10 s), `ant` (19200, every 5 s) or `raw` (9600, listen only, publishes nothing); inverter dialects `auto`, `pi30`, `revo`, `pi18`; the mux profile has 3 groups of ports |
| Queries | Voltronic: `QPIGS`, `QMOD`, `QPIWS`, `QPIRI` (and `QPIGS2`, `QPGS` on a standard inverter with the mux); Pylontech console: `pwr`, `bat <n>`, `info <n>`, `stat`, `soh`, event log, up to 16 modules asked cell by cell |
| Panel | The family routes (`tests/check_routes.py` checks that every route the panel calls exists) plus the ports and readings pages; 52 error codes with a text in eight languages (891 rows in `panel/text.js`); see [docs/STUDIO_MENUS.md](docs/STUDIO_MENUS.md) for the menus of Studio |

**How far each protocol is proved** (the table of protocols of ARMOR-COMMON; only the first level counts as read on real equipment):

| Proof | Protocols |
|---|---|
| Read on real equipment by this project | `pylontech-console` |
| Decodes a capture of real equipment published by somebody else; this project has not connected it | `pylontech-rs485`, `ant-bms`, `seplos-rs485` |
| Written from public documents, tried only with test frames | `pi30`, `pi00`, `pi17`, `pi30-revo`, `pi18`, `pi41`, `pi34`, `modbus-smg2`, `modbus-srne-hybrid`, `modbus-srne-mppt`, `modbus-srne-mppt-table`, `vedirect-mppt`, `vedirect-inverter`, `vedirect-monitor`, `vedirect-monitor-hex`, `pylontech-rs485-system`, `daly-uart`, `jbd`, `jk-rs485`, `modbus-growatt`, `growatt-bms`, `pace-rs485` , `pace-modbus`, `daly-modbus`, `jk-modbus`, `seplos-v3` |""",
      "configuration": r"""| Variable | Default | What it sets |
|---|---|---|
| `enabled`, `kind`, `name`, `baud`, `rx`, `tx`, `de`, `poll_s`, `modules`, `dialect` | - | The settings of each port: on or off, the type, the device name in the topic, the speed (0 = the type's own), the pins (and the DE/RE pin of an RS485), the polling period (0 = the type's own), the number of modules and the inverter dialect; at most 3 backup networks and 2 backup brokers |
| `battery.write_enabled` | off | The node's lock for writing to a Pylontech battery (administrators, with the battery's service password, which never leaves the node) |
| `CONFIG_ARMOR_BOARD_S3_WIFI` / `_S3_ETH` | wifi | The board: ESP32-S3-WROOM-1 N16R8 on Wi-Fi (the default) or the Waveshare ESP32-S3-ETH |
| `CONFIG_ARMOR_NODE_ID`, `_SETUP_CODE`, `_FLEET_SECRET`, `_MQTT_*`, `_HEARTBEAT_S`, `_BLE_SETUP_MINUTES`, `_BOOT_FACTORY_RESET` | - | The settings every node shares: the name (empty gives `armor-` and the last bytes of the MAC), the set-up code (empty: random), the fleet secret (16+ characters, never in the repository), the first broker settings, the heartbeat (2 to 300 s), the minutes of Bluetooth set-up (1 to 120) and the reset with BOOT (8 s in the first 30 s) |
| `system.login_limit_per_minute` | 30 (0-120) | Wrong passwords per minute before the panel locks sign-in for everyone (0 = no global limit); read and change it from Studio (a button on every node) or with `POST /api/v1/admin/nodes/settings`, where the panel login is used once and never kept |
| `system.gateway_rescue` | on | With a fixed address and nothing answering on the network, open the rescue Wi-Fi network after `system.gateway_rescue_after_s` seconds (300, 120 to 3600) so that the address can be corrected; it closes when the gateway answers again |
| `security.ota_check_board` | on | Refuse an uploaded firmware that was built for the other board (Wi-Fi or Ethernet); the image carries a mark of its board that the node reads while it arrives |
| `security.ota_require_board_mark` | on | Also refuse an image that carries no board mark (an older firmware); turn it off to go back to a version made before the marks |""",
      "quickstart": r"""**Requirements:** a C++17 compiler for the host tests; the ESP-IDF 5.5.5 container to build the image; an ESP32-S3-WROOM-1 N16R8 or a Waveshare ESP32-S3-ETH.

```bash
cmake -S tests -B build/host && cmake --build build/host && ctest --test-dir build/host   # host tests, -Werror
build/host/emit_poller_samples | python tests/check_samples.py   # what the ports make is accepted by ARMOR-COMMON
tools/build_node.sh generic                       # the image for the N16R8 board in the ESP-IDF container: dist/generic-s3-wifi.bin
tools/build_node.sh generic s3-eth               # the same firmware for the Waveshare ESP32-S3-ETH (Ethernet): dist/generic-s3-eth.bin
node tools/panel_mock.mjs --user admin:adminpass123   # the panel without a board
```

See the [firmware guide](docs/NODE_FIRMWARE.md) (the board, the ports, the first start and the bench checklist) and the [wiring notes](docs/NODE_HARDWARE.md).""",
      "testing": r"""```bash
cmake -S tests -B build/host && cmake --build build/host && ctest --test-dir build/host
python -I tools/armor_ci_validate.py
```

{{fact:ctest_cpp:ARMOR-NODE-SOLAR}} host test programs and {{fact:ctest_python:ARMOR-NODE-SOLAR}} Python checks run under `ctest`, built with `-Werror`.

Python checks: the panel texts in eight languages, the tasks, the save paths, the Bluetooth session under its lock and the routes the panel calls (and, in some nodes, the HTTP codes or the glyphs of the fonts)

The host tests need any C++17 compiler (Linux, WSL, MSYS2); the web panel is also exercised in a real browser against a stand-in node (`tools/panel_mock.mjs`, `tools/panel_browser_test.mjs`).

`test_clock` prints only `ok` and has no counter; every other program reports its checks. The real frames of the tests are in `tests/pylontech_real.hpp`, `pylontech_us2000_real.hpp`, `pylontech_logs_real.hpp`, `ant_frames.hpp` and `battery_bench.hpp`.""",
      "build": "`tools/build_node.sh` builds the image in the ESP-IDF 5.5.5 container and the release carries the image, its SHA-256 and its Ed25519 signature, one per board; the image is written by USB-C the first time and updated from the panel afterwards.",
      "troubleshooting": r"""| You see | Because | Do |
|---|---|---|
| You lost the password or the node no longer joins the network | A node with set-up and no address after 90 s opens its own Wi-Fi `ARMOR-SETUP-xxxxxx` (open `http://192.168.4.1/`) | To start again hold BOOT for 8 seconds in the first 30 seconds after power-up (erases settings and users), or use *Factory reset* in the panel |
| A fixed address is needed, or a wrong one was typed | DHCP or a fixed address (mask, gateway, DNS) is chosen on the *Network* page or on the first screen, on every board; it applies after a restart, and a wrong address is not corrected by itself | Join the node's own Wi-Fi network if it is on, or wait a few minutes for the rescue network `ARMOR-SETUP-xxxxxx` (set-up code as password; nothing is erased), open `http://192.168.4.1/` and correct it; as a last resort hold BOOT (see the row above) |
| An update from GitHub is refused | The release has no checksum or signature, they do not match (`e_no_checksum`, `e_no_signature`, `e_checksum_mismatch`, `e_bad_signature`), has no image for this board (`e_no_asset_for_board`) or is for another project (`e_wrong_firmware`) | Nothing changed on the node; try again or let an administrator upload the file by hand |
| A write to a battery is refused with a code | `serial_mismatch`, `not_pylontech`, `no_battery`, `unknown_model`, `not_idle`, `critical_alarm`, `busy`, `cooldown`, `locked`, `not_armed`, `bad_token`, `expired`, `disabled`, `image_missing`, `image_mismatch`...: the node refuses what is not exactly the operation armed | Read the code in the result, fix the cause and arm the operation again (see [docs/BATTERY_MAINTENANCE.md](docs/BATTERY_MAINTENANCE.md)) |
| A port publishes nothing | The port is off, its type is `raw` (listen only), the speed or the pins do not match the equipment, or the equipment does not answer | Check the port settings and the wiring in [docs/NODE_HARDWARE.md](docs/NODE_HARDWARE.md); the panel shows the raw dump of a port while it looks at it |""",
      "structure": structure("en", "ARMOR-NODE-SOLAR"),
      "roadmap": r"""**Known limits today**

* The Voltronic, Pylontech and ANT-BMS frames, checksums and readings are checked against the documented frames and recorded samples; Pylontech batteries and an inverter have been read on a board.
* The web panel has been used on a board, and is also exercised in a browser against a mock of the node.
* Tried on a board: reading Pylontech batteries and a 5 kW PI30 inverter over RS232, Wi-Fi, the ESP32-S3-ETH board, MQTT, the web panel, the silent-port detection and an update over the network. The only write tried on a battery is the counter reset.
* The set-up code, the login with a limit on wrong passwords, the Bluetooth PIN and the signed updates are tested on the host; there has been no independent review.
* The hash and Ed25519 signature checks and the rollback logic pass on the host; an update over the network has been done on a board.
* Writing to Pylontech batteries is off by default; on a real battery only the reset of its counters has been tried, the rest only against a simulator.

**Next**

* Try the other inverter dialects, the Bluetooth link of the ANT-BMS (the cable is used today), banks of three or four packs and the other writes to a battery.""",
    },
  },
  "es": {
    "tagline": "Nodo pasarela solar: lee inversores y baterías por hasta diez puertos serie (firmware para ESP32-S3, su panel web y la biblioteca de protocolos)",
    "honest": "El firmware compila en el contenedor ESP-IDF 5.5.5, su núcleo (los ajustes, el intercambio con cada tipo de equipo, la aritmética de la UART emulada, el canal Bluetooth, las comprobaciones de versión y firma: 33.000+ comprobaciones en {{fact:ctest_cpp:ARMOR-NODE-SOLAR}} programas de test) se prueba en un ordenador con equipos de pega, los mensajes que hace los acepta ARMOR-COMMON y el panel se ejercitó en un navegador contra un nodo de pega. **En una placa real ha leído baterías Pylontech por sus puertos y un inversor PI30 de 5 kW por RS232, ha servido Wi-Fi, MQTT y el panel web, ha funcionado en la placa ESP32-S3-ETH y se ha actualizado por red, y las baterías se ven con todas sus celdas en ARMOR-STUDIO y en la app del móvil.** Salvo el reinicio de los contadores de una batería, ordenado desde la pantalla solar, no se ha escrito nada en ninguna batería; el resto no está confirmado en hardware. Las tramas ANT-BMS de sus tests las capturaron otras personas en sus propias unidades: este proyecto no ha leído ninguna por sí mismo.",
    "glance": [
      [
        "Función",
        "Nodo de campo solar para ESP32-S3: inversores y baterías (familia: Field Nodes, padre: ARMOR-COMMON)",
      ],
      [
        "Tecnología",
        "C++17, ESP-IDF 5.5.5, ESP32-S3",
      ],
      [
        "Pruebas",
        "{{fact:ctest_cpp:ARMOR-NODE-SOLAR}} programas de host y {{fact:ctest_python:ARMOR-NODE-SOLAR}} de Python (`ctest`)",
      ],
      [
        "Equipos",
        "Inversores Voltronic / MPP Solar, baterías Pylontech, ANT-BMS; 10 puertos serie",
      ],
      [
        "Funciona en",
        "ESP32-S3-WROOM-1 N16R8 o Waveshare ESP32-S3-ETH; pruebas de host en cualquier ordenador",
      ],
      [
        "En hardware real",
        "Lectura de baterías Pylontech y de un inversor PI30 de 5 kW, Wi-Fi, la placa ESP32-S3-ETH, MQTT, el panel web y una actualización por red. Escritura en baterías: solo el reinicio de contadores. Nivel de evidencia: solo banco (una placa en el banco del autor); no probado en campo",
      ],
      [
        "Licencia",
        "GPL-3.0-or-later",
      ],
    ],
    "status": {
      "software": "El firmware compila en el contenedor ESP-IDF 5.5.5 para las dos placas (Wi-Fi y Ethernet).",
      "tests": "Pasan 33.000+ comprobaciones en {{fact:ctest_cpp:ARMOR-NODE-SOLAR}} programas de host (`ctest`): los ajustes, el intercambio con cada tipo de equipo, la UART emulada, el canal Bluetooth y las comprobaciones de versión.",
      "protocols": "Las tramas, sumas de comprobación y lecturas Voltronic, Pylontech y ANT-BMS se comprueban contra las tramas documentadas y muestras grabadas; en una placa se han leído baterías Pylontech y un inversor.",
      "ui": "El panel web se ha usado en una placa y además se ejercita en un navegador contra una simulación del nodo.",
      "hardware": "Probado en una placa: lectura de baterías Pylontech y de un inversor PI30 de 5 kW por RS232, Wi-Fi, la placa ESP32-S3-ETH, MQTT, el panel web, la detección de puerto mudo y una actualización por red. La única escritura probada en una batería es el reinicio de contadores.",
      "security": "El código de configuración, el acceso con límite de contraseñas erróneas, el PIN Bluetooth y las actualizaciones firmadas están probados en el host; no ha habido una revisión independiente.",
      "updates": "Las comprobaciones de hash y firma Ed25519 y la lógica de vuelta atrás pasan en el ordenador; se ha hecho una actualización por red en una placa.",
      "writing": "La escritura en baterías Pylontech está desactivada por defecto; en una batería real solo se ha probado el reinicio de sus contadores, el resto solo contra un simulador.",
      "integration": "Los mensajes del nodo se validan contra los esquemas compartidos y los vectores de conformidad de ARMOR-COMMON. Su cliente MQTT se prueba contra un Mosquitto real en los tests, y MQTT se ha probado en una placa.",
      "docs": "Ocho idiomas, la guía del firmware, las notas de cableado y el historial de cambios están al día.",
    },
    "docs": [
      "[Firmware del nodo](docs/NODE_FIRMWARE.md): la placa, los puertos, el primer arranque y la lista de banco",
      "[Cableado](docs/NODE_HARDWARE.md), [protocolos](docs/PROTOCOLS.md) y [mensajes](docs/SOLAR_MESSAGES.md)",
      "[Mantenimiento de baterías](docs/BATTERY_MAINTENANCE.md) y su [plan de pruebas de banco](docs/BATTERY_BENCH_TEST_PLAN.md)",
      "[Menús de Studio](docs/STUDIO_MENUS.md), [pruebas de banco](docs/BENCH_TESTS.md), [tabla de compatibilidad](docs/COMPATIBILITY.md), [código de puesta en marcha](docs/SETUP_CODE.md) y [alta por Bluetooth](docs/BLE_PROVISIONING.md)",
    ],
    "contributing_first": "Antes de un pull request ejecuta `ctest --test-dir build/host` and `python -I tools/armor_ci_validate.py`: debe pasar. Consulta [CONTRIBUTING.md](CONTRIBUTING.md) y el [código de conducta](CODE_OF_CONDUCT.md).",
    "languages_extra": "",
    "body": {
      "overview": r"""* **Dos placas, un firmware:** una ESP32-S3-WROOM-1 N16R8 por Wi-Fi (la de serie) y la Waveshare ESP32-S3-ETH por su cable Ethernet (DHCP o una dirección fija; conserva su propia red Wi-Fi para llegar a ella desde un móvil). La imagen se elige al compilar (`tools/build_node.sh generic s3-wifi` o `generic s3-eth`); la tabla de pines, los pines por defecto de los puertos y la forma de acceso siguen a la placa, y una imagen es solo para su placa. Ambas compilan y tienen tests en el ordenador; la de Wi-Fi ha funcionado en una placa, la de Ethernet no se ha probado.
* **El firmware del nodo** (ESP32-S3-WROOM-1 N16R8 por Wi-Fi, o Waveshare ESP32-S3-ETH por cable): diez puertos serie, tres UART de hardware y siete emuladas (hasta 19200 baudios), cada una independiente y cada una lee un inversor, una batería o un monitor en crudo, de modo que un nodo puede leer solo inversores, solo baterías o una mezcla.
* **El panel web del nodo,** el mismo de los nodos radar: configuración con un código que se muestra en la consola USB, acceso y usuarios, Wi-Fi (estación y punto de acceso), broker, actualización por aire con vuelta atrás, registro, HTTPS, y las páginas de los puertos (con lo que oye cada uno, para protocolos aún sin decodificar) y de las lecturas, en ocho idiomas.
* **Página de Lecturas del panel:** todo el sistema sumado, una sección por puerto y una tarjeta por batería con sus 15 o 16 celdas como barras coloreadas según la tensión, estado de carga, corriente, temperaturas, salud y un parpadeo suave ante una alarma. Las lecturas se piden puerto a puerto y los datos de los puertos se guardan en la memoria externa, para que cuatro pilas de baterías dejen libre la memoria interna (comprobado solo en el host).
* **Inversores Voltronic / MPP Solar** (Axpert, PIP, InfiniSolar y clones), RS232 a 2400 baudios: las tramas y su CRC, y las lecturas `QPIGS` (red, salida, batería, FV, bits de estado), `QMOD` (modo), `QPIWS` (avisos y averías por nombre) y `QPIRI` (valores nominales). Solo se pueden construir comandos de lectura: un ajuste cambia cómo se alimenta la casa. Tres dialectos, elegidos en el puerto o encontrados por él (*auto*): PI30, REVO (otro `QPIGS`, respuestas con suma de comprobación) y PI18 (`^P005GS`: InfiniSolar V, LV5048, SunGoldPower), solo lectura.
* **Otros protocolos, un solo catálogo:** inversores y cargadores Modbus (EASun SMG II, SRNE), placas de batería DALY, JBD y JK, Victron VE.Direct y las variantes PI41 y PI34 de la familia Voltronic, cada uno con su tipo de puerto ([protocolos](docs/PROTOCOLS.md)). Escritos a partir de los documentos públicos y probados solo en un ordenador. Un inversor que nunca responde el modo o los avisos se lee igualmente, y la vista en crudo de un puerto muestra lo enviado y el último error. Un puerto Modbus también puede leer un regulador de carga a partir de una tabla de registros («SRNE MPPT (register table)», apagado por defecto; no probado en un regulador).
* **Baterías por Modbus RTU, Seplos y Growatt:** baterías PACE, DALY, JK y Seplos V3 (solo funciones 03 y 04, registros de documentos públicos), telemetría Seplos 2.0 e inversores Growatt (registros de entrada). El nodo solo los lee; no se ha conectado ninguno de estos equipos (solo simulador).
* **Sondeo de un puerto mudo:** un diagnóstico lanzado desde el panel que recorre velocidades, formatos y polaridades solo con consultas de lectura (nunca una orden que escriba), guarda cada byte enviado y recibido y distingue un eco de una respuesta y del silencio. La detección de puerto mudo se ha probado en una placa.
* **Dyness B4850 / Turbo Energy en su modo Growatt (solo lectura):** una batería con sus interruptores DIP en el modo "Growatt SPF over RS485" ignora toda pregunta Pylontech, así que el nodo tiene un controlador propio, `growatt-bms` (una variante del puerto Pylontech: 9600 baudios 8N1, direcciones de 1 a 16, solo la función `0x03` de Modbus RTU; la función `0x10` nunca se construye). Lee los registros `0x0010` a `0x001F` y, si la batería los responde, `0x0020` a `0x002F`: estado de carga, tensión, corriente, temperatura, límites de carga y descarga, capacidad, ciclos, estado de salud, estado, palabras de error, aviso y error ampliado por su nombre y los extremos de las celdas, que van al servidor, a Studio y a la pantalla en el mismo mensaje de batería que las demás baterías Pylontech. El panel lo ofrece como "Dyness B4850 / Turbo Energy (RS485, modo Growatt)" en la lista de marcas y en el perfil RS-485 (dirección 1, 9600 baudios), y el sondeo de puerto también hace las preguntas del BMS Growatt (esclavos 0 a 16, a 9600 y 19200 baudios). La unidad de la corriente máxima de carga, el signo de la corriente y los bits del estado de salud son lecturas del documento público, que no las aclara. Probado solo con el simulador, no en una batería: la prueba con una batería real queda pendiente de banco.
* **El silencio total dice primero que se intercambien A y B:** cuando no vuelve ni un byte en ninguna combinación (y sin error de trama), el sondeo no distingue una línea RS-485 con A y B cambiadas de una muerta, así que su veredicto ("Esto es cableado, no un protocolo") lista las comprobaciones en este orden: intercambiar A y B (la causa más frecuente), los pines RJ45 de la batería (Pylontech y Dyness: pin 1 = 485A, pin 2 = GND, pin 3 = 485B, como en el manual del fabricante), los interruptores DIP de dirección, que el cable esté en el puerto RS-485 de la batería (no en el CAN ni en el de enlace), una sola batería al principio y reiniciar la batería tras cada cambio. El mismo texto está en el registro del sondeo del firmware, en el panel (ocho idiomas) y en [docs/NODE_FIRMWARE.md](docs/NODE_FIRMWARE.md); no cambia ningún protocolo. Probado en un ordenador, no en una placa.
* **Un puerto ilegible dice por qué:** la página *Puertos* indica si solo llegan ceros, si vuelve la propia pregunta del nodo, si los bytes son ilegibles (velocidad, nivel o polaridad), si otro equipo escribe texto legible o si nunca llega una trama entera, con la velocidad, los pines, la polaridad, el número de bytes y los últimos; se dice cuando es la consola de una batería Pylontech esclava, y un módulo que no responde a su ficha queda marcado en la página *Lecturas*. Probado en un ordenador; no en una placa.
* **Una petición web que no termina se dice:** tras 20 segundos en la misma petición, el registro la nombra, con la memoria interna de ese momento, y el informe de salud lo lleva al servidor aunque el panel no responda; una petición de 5 segundos o más es un aviso. Probado en un ordenador; no en una placa.
* **Límites de batería y carga del sistema:** los límites que marcan una celda, la diferencia entre celdas y la temperatura son ajustes del nodo (por defecto 2,80 / 3,00 / 3,55 / 3,65 V, 50 / 100 mV, 0 / 50 °C), y el estado de carga de todo el sistema se pondera por capacidad, sin cifra cuando una batería no dice la suya.
* **Baterías Pylontech** (US2000, US3000, US5000): la tabla `pwr` de la consola (tensión, corriente, temperaturas y estado de carga de cada módulo), `bat <n>` (tensión y temperatura de cada celda) e `info <n>` (modelo, capacidad restante y total, ciclos), resumidas como una pila con su capacidad y energía totales, y la trama RS485 con sus dos comprobaciones. Los formatos están escritos de memoria de la consola pública y pueden variar entre firmwares. Las columnas se encuentran por los nombres de la cabecera (incluido el formato de la US5000 V2.3 con sus columnas Id, MosTempr y SysAlarm.St), la carga restante y el equilibrado salen de `bat`, y el modelo, la capacidad nominal y los ciclos de `info` y `stat`, que se piden una vez y se guardan media hora. Con el puerto en «RS485 frames» (apagado por defecto), los valores analógicos de toda la pila y los límites de carga del maestro se leen por RS485, solo lectura; no probado en una batería ni en una placa.
* **Lo que dice de sí mismo un módulo Pylontech:** su modelo y las versiones de su placa y su software, sus celdas y la corriente que admite, los contadores de su vida (`stat`), la salud de cada celda (`soh`, marcando la anormal) y la entrada más reciente de su registro de eventos, con los nombres de las protecciones tal como los imprime la consola. La consola solo lee, y un administrador puede descargar como archivo de texto lo que oyó un puerto.
* **Los mensajes del nodo** (`armor/solar/<nodo>/<dispositivo>/state`, uno por inversor o pila de baterías), definidos en ARMOR-COMMON con esquemas y vectores de conformidad; lo que producen los puertos se comprueba contra ellos.
* **Baterías con ANT-BMS** (las placas negras de los packs caseros, de 7S a 32S), UART de 3,3 V a 19200 baudios: los dos protocolos de su firmware (el nodo pregunta en uno y luego en el otro y se queda con el que responde), con las celdas, temperaturas, estado de carga, corriente, capacidades y los estados de los MOSFET y del equilibrador, comprobados con tramas capturadas en cuatro modelos reales. Solo lectura: sus comandos de escritura pueden desconectar una batería en carga. Un botón de la página de puertos lee además el modelo, la versión y los 56 ajustes de protección y equilibrado de la BMS (protocolo nuevo), solo lectura.
* **Configuración desde el móvil por Bluetooth,** el mismo canal que el del nodo radar: la app ARMOR encuentra el nodo como `ARMOR-XXXXXX` y ajusta su nombre, Wi-Fi, dirección, broker y modo de Bluetooth con los usuarios y el código de puesta en marcha del panel ([el protocolo](docs/BLE_PROVISIONING.md)). Solo escucha mientras el nodo no tiene usuarios, salvo que se indique otra cosa. La parte de radio nunca ha corrido en una placa.
* **La placa base con multiplexores (perfil *mux*):** tres UART de hardware, cada una detrás de un 74HC4052, atienden hasta ocho puertos en grupos de 4, 2 y 2 que se turnan en su línea, cada puerto con su propia velocidad y polaridad, y un LED por puerto a través de un 74HC595; las celdas de una pila Pylontech alta pueden leerse por turnos. Para un inversor en el dialecto estándar, la **segunda entrada fotovoltaica** (`QPIGS2`) y las **unidades de un sistema en paralelo** (`QPGS`) son lecturas opcionales. Nada de esto ha corrido en una placa.
* **Actualizaciones por aire firmadas:** el nodo solo instala desde GitHub una imagen cuyo SHA-256 coincide y que lleva una firma Ed25519 válida del responsable (la clave pública está en el firmware, la privada nunca sale del responsable); un archivo subido a mano por un administrador en el panel se sigue aceptando. Las páginas y mensajes del panel están en ocho idiomas.
* **Emparejamiento Bluetooth con PIN:** el PIN de seis cifras se deriva del código de configuración, se imprime en la consola USB y se muestra a un administrador en el panel; el móvil tiene que escribirlo antes de poder cambiar los ajustes del nodo.
* **Todavía no:** el enlace Bluetooth del ANT-BMS (el nodo usa el cable, el más estable de los dos) y escrituras en una batería real distintas del reinicio de contadores.
* **Solo la casa puede usar el panel:** el panel responde por defecto a la red privada (o a las redes que su dueño indique, como una VPN), rechaza una lista que dejaría fuera a quien la guarda, cuenta las contraseñas erróneas por persona y por dirección, y funciona detrás del proxy del servidor para llegar a él desde fuera de casa sin publicar el nodo.
* **Desconocido no es ninguno:** un inversor REVO no tiene consulta de avisos, así que su mensaje lleva `warnings_known: false` y Studio muestra los avisos como desconocidos en vez de "ninguno".
* **Enlace cifrado opcional con el broker (TLS):** desactivado por defecto, así que el nodo habla MQTT sin cifrar como antes. Un interruptor y una caja para el certificado de la autoridad propia de la instalación (PEM, 2 KB como máximo) en la página Broker hacen que se conecte con `mqtts://`, confíe solo en esa autoridad y compruebe que el certificado del broker se hizo para la dirección a la que llegó; lo que no sea un único certificado PEM se rechaza. Cubierto con pruebas en el ordenador; el handshake aún no se ha ejecutado en una placa.
* **Informe de salud:** cada minuto más o menos el nodo publica cuánto lleva encendido y por qué se reinició la última vez, su memoria libre, su enlace y su señal Wi-Fi, cuántas veces se conectó al broker y el último error que anotó (`armor/health/<nodo>`, el contrato `node_health` de ARMOR-COMMON). El código que lo construye lo comparten todos los nodos y está probado en un ordenador; no se ha ejecutado en una placa.
* **Escritura en baterías Pylontech (desactivada por defecto):** solo operaciones tipadas - reloj, contadores y registros, reinicio, capacidad, el reinicio del nivel de carga, límites y protecciones, salidas, número de serie, memoria externa y una consola de experto con lista de bloqueo - en dos pasos (preparar y ejecutar con un token de un solo uso), leyendo la batería antes y después, con la contraseña de servicio guardada solo en el nodo y una consola simulada para las pruebas. Sin probar en una batería real: mira el [plan de pruebas de banco](docs/BATTERY_BENCH_TEST_PLAN.md).
* **Control desde el servidor:** Studio puede reiniciar el nodo limpiamente, pausarlo hasta una hora (se reanuda solo), poner su trabajo en espera (sin fin, se conserva al reiniciar, el nodo sigue conectado y respondiendo), hacer que se muestre, pedirle una instantánea de diagnóstico y marcarlo en mantenimiento (`armor/control/<nodo>/...`, el contrato `node_control` de ARMOR-COMMON). Cada orden son dos pasos con un token de un solo uso que pertenece a esa operación, solo el servidor puede escribirlas en el broker, y no existe restablecimiento de fábrica, borrado ni sueño profundo. Mientras el nodo está en pausa o en espera no escribe ninguna batería (una operación en curso aún se puede cancelar) y sigue leyendo inversores y baterías. El código es compartido por todos los nodos y se prueba en un ordenador; no ha funcionado en una placa.
* **Los valores absurdos se nombran, no se esconden:** cuando un inversor envía un número imposible, el nodo lo mantiene en el límite del contrato y lo nombra en `clamped`, así que el servidor lo muestra como no real; y el volcado en bruto de un puerto solo se genera mientras el panel lo está mirando.
* **Diagnóstico sin cable:** tras un arranque que no fue limpio (un cuelgue, un watchdog, una caída de la alimentación, una reserva de memoria fallida) el informe de salud dice el motivo durante diez minutos; un fallo deja su volcado de núcleo (core dump) para verlo, descargarlo o borrarlo desde el panel; los ajustes guardados se copian antes de cada instalación de firmware y se recuperan si una actualización los daña; y un administrador puede pedir al nodo, a través del servidor, un paquete de diagnóstico o su registro con un token de un solo uso.
* **Sellado opcional de los secretos guardados:** desactivado por defecto (`security.seal_secrets`, o `nodes.nvs_encryption` del servidor). Activado, las contraseñas, tokens, claves, PIN y hashes de contraseña que guarda el nodo quedan sellados con ChaCha20-Poly1305 y todo lo demás sigue legible; activarlo o desactivarlo los reescribe sin perder nada, aunque el nodo se pare a medias. No se quema ningún eFuse ni se cifra la flash: la clave está en una partición del mismo chip, así que **no** protege frente a quien tenga la placa, y un nodo instalado antes de esa partición conserva sus secretos como estaban hasta que se grabe con la nueva tabla de particiones.""",
      "role": r"""ARMOR-NODE-SOLAR es la pasarela entre el equipo solar de la casa y la familia. Lee inversores y baterías por hasta diez puertos serie y publica lo que lee para [ARMOR-SERVER](https://github.com/JuanenRac/ARMOR-SERVER), que guarda el historial, los totales y las alarmas; los menús *Inversores* y *Baterías* de [ARMOR-STUDIO](https://github.com/JuanenRac/ARMOR-STUDIO) y la pantalla Solar de [ARMOR-ANDROID-CONTROL](https://github.com/JuanenRac/ARMOR-ANDROID-CONTROL) lo muestran. Solo lee: nunca escribe un ajuste en ningún equipo.

| Nombre | Cómo | Para qué |
|---|---|---|
| ARMOR-SERVER | MQTT `armor/solar/<node>/<device>/state` | Recibe un mensaje por inversor o pila de baterías; ordena el mantenimiento de una batería |
| ARMOR-STUDIO | menús, enlace al panel | Muestra inversores y baterías y abre el panel del nodo |
| ARMOR-ANDROID-CONTROL | Bluetooth | Configura el nodo en el campo y muestra las pantallas de energía |
| ARMOR-COMMON | contrato solar | Los mensajes se comprueban con sus esquemas; el firmware común se copia de él |""",
      "architecture": r"""<p align="center">
  <img src="images/architecture.svg" alt="Arquitectura de ARMOR-NODE-SOLAR: quién lo llama, qué contiene y de qué depende" width="100%">
</p>""",
      "security": r"""| Amenaza | Defensa |
|---|---|
| Contraseñas en claro o compiladas | PBKDF2-HMAC-SHA256 con 10 000 rondas; ninguna contraseña en el firmware (un nodo sin usuario entra en puesta en marcha); máximo 4 usuarios (admin o visor) y de 8 a 64 caracteres; máximo 6 sesiones, 30 minutos de inactividad |
| Tomar un nodo recién grabado | La puesta en marcha exige un código: el de la compilación (`CONFIG_ARMOR_SETUP_CODE`) o uno aleatorio guardado en flash y mostrado en la consola USB; con secreto de flota es `HMAC-SHA256(secreto, MAC)`; también es la clave del Wi-Fi de configuración (WPA2, nunca puenteado) |
| El panel alcanzado desde internet | Responde por defecto a las redes privadas de una casa (10/8, 172.16/12, 192.168/16, 169.254/16, 127/8 y 100.64/10 donde viven algunas VPN); el ajuste `web.admin_sources` lista otras direcciones y redes IPv4 (8 entradas, 120 caracteres); lo de fuera se rechaza salvo la identidad pública `GET /api/v1/session`; se rechaza una lista que dejaría fuera a quien la guarda |
| El panel en claro por HTTP | HTTPS en el 443 con un certificado que el nodo hace él mismo (autofirmado, en flash, huella SHA-256 visible para comparar); el panel puede ser http, https o ambos; la cookie de sesión es siempre HttpOnly y SameSite=Strict (y Secure por TLS) |
| Un firmware falso desde GitHub | Una imagen solo se instala con un SHA-256 que coincide y una firma Ed25519 válida hecha con la clave del mantenedor (`no_checksum`, `no_signature`, `bad_signature`, `checksum_mismatch`, `wrong_firmware`, `not_newer`, `version_mismatch` la rechazan); una subida manual de un administrador no se comprueba: es un límite explícito |
| Secuestro de la puesta en marcha por Bluetooth | Un PIN de 6 dígitos derivado del código de puesta en marcha, visible en la consola USB y para el administrador; el móvil debe introducirlo antes de escribir ajustes; la ventana dura `CONFIG_ARMOR_BLE_SETUP_MINUTES` (10 por defecto, de 1 a 120) |
| Una orden remota que hace daño | Dos pasos con un token de un solo uso ligado a esa operación; solo el servidor puede escribir esos topics en el broker; la pausa dura una hora como máximo; no hay restablecimiento de fábrica, borrado ni sueño profundo por orden remota |
| Secretos guardados leídos por quien tiene la placa | Opcional (apagado por defecto, interruptor `security.seal_secrets` o `nodes.nvs_encryption` del servidor): ChaCha20-Poly1305 para contraseñas, tokens, claves, PIN y hashes. No cifra la flash ni quema un eFuse: la clave está en una partición del mismo chip, así que no protege frente a quien tenga la placa |
| El enlace con el broker en claro | TLS opcional (`mqtts://`) con la autoridad propia del dueño (PEM de hasta 2 KB) y comprobación del nombre; apagado por defecto. El handshake solo se ha ejecutado en pruebas de host, no en una placa |
| Una batería escrita por error o por un atacante | Tres cerrojos: el ajuste del nodo `battery.write_enabled` (administradores) con la contraseña de servicio de la batería, `ARMOR_BATTERY_WRITE=1` del servidor, y la lista de acceso del broker para `armor/solar/<nodo>/maintenance/command` y `.../result` |
| Una orden de escritura repetida o robada | Dos pasos (armar y ejecutar con un token de un solo uso), ventana de armado de 120 s, 30 s de enfriamiento entre escrituras a un puerto, 3 fallos en 10 minutos lo bloquean 5; se vuelve a teclear el número de serie de la batería, la batería debe estar en reposo y sin alarma crítica, y la imagen de firmware se conserva 30 minutos y se comprueba |
| Escribir en un inversor o un ANT-BMS | Los comandos de escritura de un inversor (un ajuste cambia cómo se alimenta la casa) y de un ANT-BMS (puede desconectar una batería bajo carga) ni siquiera se pueden construir |
| Números absurdos mostrados como reales | Un valor imposible se retiene en el límite del contrato y se nombra en `clamped`, para que el servidor lo muestre como no real; un inversor REVO no tiene consulta de avisos, así que su mensaje dice `warnings_known: false` en vez de afirmar que no hay avisos |

En una placa se han leído un inversor PI30 de 5 kW y baterías Pylontech; los demás dialectos de inversor no; los formatos están escritos de documentos públicos y de memoria, y las tramas ANT-BMS de las pruebas las capturaron otras personas. Lee [docs/BATTERY_MAINTENANCE.md](docs/BATTERY_MAINTENANCE.md) y [SECURITY.md](SECURITY.md).""",
      "interfaces": r"""| Parte | Qué define |
|---|---|
| MQTT | `armor/solar/<nodo>/<dispositivo>/state` (un mensaje por inversor o pila de baterías, tipo `inverter` o `battery` del contrato de ARMOR-COMMON), `armor/solar/<nodo>/maintenance/{command,result}`, `armor/health/<nodo>` (última voluntad), `armor/control/<id>/{command,result,maintenance}` y `armor/control/all/command` |
| Puertos | 10 puertos serie (3 UART de hardware y 7 emuladas, hasta 19200 baudios si son emuladas); por puerto un tipo: `voltronic` (2400 baudios, cada 5 s), `pylontech` (115200, cada 10 s), `ant` (19200, cada 5 s) o `raw` (9600, solo escucha, no publica); dialectos de inversor `auto`, `pi30`, `revo`, `pi18`; el perfil mux tiene 3 grupos de puertos |
| Consultas | Voltronic: `QPIGS`, `QMOD`, `QPIWS`, `QPIRI` (y `QPIGS2`, `QPGS` en un inversor estándar con el mux); consola Pylontech: `pwr`, `bat <n>`, `info <n>`, `stat`, `soh`, registro de eventos, hasta 16 módulos pedidos celda a celda |
| Panel | Las rutas de la familia (`tests/check_routes.py` comprueba que toda ruta que llama el panel existe) más las páginas de puertos y lecturas; 52 códigos de error con texto en ocho idiomas (891 filas en `panel/text.js`); los menús de Studio, en [docs/STUDIO_MENUS.md](docs/STUDIO_MENUS.md) |

**Hasta dónde está probado cada protocolo** (la tabla de protocolos de ARMOR-COMMON; solo el primer nivel cuenta como leído en un equipo real):

| Prueba | Protocolos |
|---|---|
| Leído en un equipo real por este proyecto | `pylontech-console` |
| Descifra una captura de un equipo real publicada por otra persona; este proyecto no lo ha conectado | `pylontech-rs485`, `ant-bms`, `seplos-rs485` |
| Escrito a partir de documentos públicos, probado solo con tramas de prueba | `pi30`, `pi00`, `pi17`, `pi30-revo`, `pi18`, `pi41`, `pi34`, `modbus-smg2`, `modbus-srne-hybrid`, `modbus-srne-mppt`, `modbus-srne-mppt-table`, `vedirect-mppt`, `vedirect-inverter`, `vedirect-monitor`, `vedirect-monitor-hex`, `pylontech-rs485-system`, `daly-uart`, `jbd`, `jk-rs485`, `modbus-growatt`, `growatt-bms`, `pace-rs485` , `pace-modbus`, `daly-modbus`, `jk-modbus`, `seplos-v3` |""",
      "configuration": r"""| Variable | Por defecto | Qué define |
|---|---|---|
| `enabled`, `kind`, `name`, `baud`, `rx`, `tx`, `de`, `poll_s`, `modules`, `dialect` | - | Los ajustes de cada puerto: activado o no, el tipo, el nombre del dispositivo en el topic, la velocidad (0 = la del tipo), los pines (y el pin DE/RE de un RS485), el periodo de sondeo (0 = el del tipo), el número de módulos y el dialecto del inversor; como máximo 3 redes de reserva y 2 brokers de reserva |
| `battery.write_enabled` | off | El cerrojo del nodo para escribir en una batería Pylontech (administradores, con la contraseña de servicio de la batería, que nunca sale del nodo) |
| `CONFIG_ARMOR_BOARD_S3_WIFI` / `_S3_ETH` | wifi | La placa: ESP32-S3-WROOM-1 N16R8 por Wi-Fi (por defecto) o la Waveshare ESP32-S3-ETH |
| `CONFIG_ARMOR_NODE_ID`, `_SETUP_CODE`, `_FLEET_SECRET`, `_MQTT_*`, `_HEARTBEAT_S`, `_BLE_SETUP_MINUTES`, `_BOOT_FACTORY_RESET` | - | Los ajustes que comparten todos los nodos: el nombre (vacío da `armor-` y los últimos bytes de la MAC), el código de puesta en marcha (vacío: aleatorio), el secreto de flota (16+ caracteres, nunca en el repositorio), los primeros ajustes del broker, el latido (de 2 a 300 s), los minutos de puesta en marcha por Bluetooth (de 1 a 120) y el reinicio con BOOT (8 s en los primeros 30 s) |
| `system.login_limit_per_minute` | 30 (0-120) | Contraseñas erróneas por minuto antes de que el panel bloquee el acceso a todos (0 = sin límite global); se lee y se cambia desde Studio (un botón en cada nodo) o con `POST /api/v1/admin/nodes/settings`, donde el acceso al panel se usa una vez y nunca se guarda |
| `system.gateway_rescue` | on | Con dirección fija y sin nada que responda en la red, abrir la red Wi-Fi de rescate tras `system.gateway_rescue_after_s` segundos (300, de 120 a 3600) para poder corregir la dirección; se cierra cuando la puerta de enlace vuelve a responder |
| `security.ota_check_board` | on | Rechazar un firmware subido hecho para la otra placa (Wi-Fi o Ethernet); la imagen lleva una marca de su placa que el nodo lee mientras llega |
| `security.ota_require_board_mark` | on | Rechazar también una imagen sin marca de placa (un firmware antiguo); desactívelo para volver a una versión hecha antes de las marcas |""",
      "quickstart": r"""**Requisitos:** un compilador C++17 para las pruebas de host; el contenedor ESP-IDF 5.5.5 para compilar la imagen; una ESP32-S3-WROOM-1 N16R8 o una Waveshare ESP32-S3-ETH.

```bash
cmake -S tests -B build/host && cmake --build build/host && ctest --test-dir build/host   # host tests, -Werror
build/host/emit_poller_samples | python tests/check_samples.py   # what the ports make is accepted by ARMOR-COMMON
tools/build_node.sh generic                       # the image for the N16R8 board in the ESP-IDF container: dist/generic-s3-wifi.bin
tools/build_node.sh generic s3-eth               # the same firmware for the Waveshare ESP32-S3-ETH (Ethernet): dist/generic-s3-eth.bin
node tools/panel_mock.mjs --user admin:adminpass123   # the panel without a board
```

Véase la [guía del firmware](docs/NODE_FIRMWARE.md) (la placa, los puertos, el primer arranque y la lista de pruebas en banco) y las [notas de cableado](docs/NODE_HARDWARE.md).""",
      "testing": r"""```bash
cmake -S tests -B build/host && cmake --build build/host && ctest --test-dir build/host
python -I tools/armor_ci_validate.py
```

{{fact:ctest_cpp:ARMOR-NODE-SOLAR}} programas de prueba de host y {{fact:ctest_python:ARMOR-NODE-SOLAR}} comprobaciones en Python se ejecutan con `ctest`, compilados con `-Werror`.

Comprobaciones Python: los textos del panel en ocho idiomas, las tareas, las rutas de guardado, la sesión Bluetooth bajo su bloqueo y las rutas que llama el panel (y, en algunos nodos, los códigos HTTP o los glifos de las fuentes)

Las pruebas de host necesitan cualquier compilador C++17 (Linux, WSL, MSYS2); el panel web también se ejercita en un navegador real contra un nodo de pruebas (`tools/panel_mock.mjs`, `tools/panel_browser_test.mjs`).

`test_clock` solo imprime `ok` y no tiene contador; los demás programas informan de sus comprobaciones. Las tramas reales de las pruebas están en `tests/pylontech_real.hpp`, `pylontech_us2000_real.hpp`, `pylontech_logs_real.hpp`, `ant_frames.hpp` y `battery_bench.hpp`.""",
      "build": "`tools/build_node.sh` compila la imagen en el contenedor ESP-IDF 5.5.5 y la versión lleva la imagen, su SHA-256 y su firma Ed25519, una por placa; la imagen se graba por USB-C la primera vez y después se actualiza desde el panel.",
      "troubleshooting": r"""| Ves | Porque | Haz |
|---|---|---|
| Perdiste la contraseña o el nodo ya no se une a la red | Un nodo con puesta en marcha y sin dirección tras 90 s abre su propio Wi-Fi `ARMOR-SETUP-xxxxxx` (abre `http://192.168.4.1/`) | Para empezar de cero mantén BOOT 8 segundos en los primeros 30 segundos tras encender (borra ajustes y usuarios), o usa *Restablecer de fábrica* en el panel |
| Hace falta una dirección fija, o se puso una mala | DHCP o dirección fija (máscara, puerta de enlace, DNS) se elige en la página *Red* o en la primera pantalla, en todas las placas; se aplica al reiniciar, y una dirección mala no se corrige sola | Conéctate a la red Wi-Fi propia del nodo si está activada, o espera unos minutos a la red de rescate `ARMOR-SETUP-xxxxxx` (el código de configuración es la contraseña; no se borra nada), abre `http://192.168.4.1/` y corrígela; como último recurso, mantén BOOT (ver la fila de arriba) |
| Se rechaza una actualización desde GitHub | La versión no trae suma de comprobación ni firma, no coinciden (`e_no_checksum`, `e_no_signature`, `e_checksum_mismatch`, `e_bad_signature`), no trae imagen para esta placa (`e_no_asset_for_board`) o es de otro proyecto (`e_wrong_firmware`) | El nodo no cambió; reintenta o deja que un administrador suba el fichero a mano |
| Se rechaza una escritura a una batería con un código | `serial_mismatch`, `not_pylontech`, `no_battery`, `unknown_model`, `not_idle`, `critical_alarm`, `busy`, `cooldown`, `locked`, `not_armed`, `bad_token`, `expired`, `disabled`, `image_missing`, `image_mismatch`...: el nodo rechaza lo que no es exactamente la operación armada | Lee el código del resultado, corrige la causa y arma la operación otra vez (mira [docs/BATTERY_MAINTENANCE.md](docs/BATTERY_MAINTENANCE.md)) |
| Un puerto no publica nada | El puerto está apagado, su tipo es `raw` (solo escucha), la velocidad o los pines no coinciden con el equipo, o el equipo no contesta | Revisa los ajustes del puerto y el cableado en [docs/NODE_HARDWARE.md](docs/NODE_HARDWARE.md); el panel muestra el volcado crudo de un puerto mientras lo mira |""",
      "structure": structure("es", "ARMOR-NODE-SOLAR"),
      "roadmap": r"""**Límites conocidos hoy**

* Las tramas, sumas de comprobación y lecturas Voltronic, Pylontech y ANT-BMS se comprueban contra las tramas documentadas y muestras grabadas; en una placa se han leído baterías Pylontech y un inversor.
* El panel web se ha usado en una placa y además se ejercita en un navegador contra una simulación del nodo.
* Probado en una placa: lectura de baterías Pylontech y de un inversor PI30 de 5 kW por RS232, Wi-Fi, la placa ESP32-S3-ETH, MQTT, el panel web, la detección de puerto mudo y una actualización por red. La única escritura probada en una batería es el reinicio de contadores.
* El código de configuración, el acceso con límite de contraseñas erróneas, el PIN Bluetooth y las actualizaciones firmadas están probados en el host; no ha habido una revisión independiente.
* Las comprobaciones de hash y firma Ed25519 y la lógica de vuelta atrás pasan en el ordenador; se ha hecho una actualización por red en una placa.
* La escritura en baterías Pylontech está desactivada por defecto; en una batería real solo se ha probado el reinicio de sus contadores, el resto solo contra un simulador.

**Lo siguiente**

* Probar los demás dialectos de inversor, el enlace Bluetooth del ANT-BMS (hoy se usa el cable), bancos de tres o cuatro packs y las demás escrituras a una batería.""",
    },
  },
  "de": {
    "tagline": "Solar-Gateway-Knoten: liest Wechselrichter und Batterien über bis zu zehn serielle Ports (ESP32-S3-Firmware, sein Web-Panel und die Protokollbibliothek)",
    "honest": "Die Firmware baut im ESP-IDF-5.5.5-Container, ihr Kern (die Einstellungen, der Austausch mit jeder Geräteart, die Arithmetik der emulierten UART, der Bluetooth-Kanal, die Versions- und Signaturprüfungen: 33.000+ Prüfungen in {{fact:ctest_cpp:ARMOR-NODE-SOLAR}} Testprogrammen) wird auf einem Computer mit Ersatzgeräten getestet, die von ihr erzeugten Nachrichten akzeptiert ARMOR-COMMON, und das Panel wurde in einem Browser gegen einen Ersatzknoten geprüft. **Auf einer echten Platine hat er Pylontech-Batterien über seine Anschlüsse und einen 5-kW-PI30-Wechselrichter über RS232 gelesen, WLAN, MQTT und das Web-Panel bedient, lief auf der ESP32-S3-ETH-Platine und wurde über das Netz aktualisiert, und die Batterien sind mit allen Zellen in ARMOR-STUDIO und in der Handy-App zu sehen.** Abgesehen vom Zurücksetzen der Zähler einer Batterie, vom Solarbildschirm aus befohlen, wurde in keine Batterie etwas geschrieben; der Rest ist nicht auf Hardware bestätigt. Die ANT-BMS-Rahmen in den Tests wurden von anderen Personen an ihren eigenen Geräten aufgezeichnet: dieses Projekt hat selbst noch keinen gelesen.",
    "glance": [
      [
        "Rolle",
        "Solar-Feldknoten für ESP32-S3: Wechselrichter und Batterien (Familie: Field Nodes, übergeordnet: ARMOR-COMMON)",
      ],
      [
        "Technik",
        "C++17, ESP-IDF 5.5.5, ESP32-S3",
      ],
      [
        "Tests",
        "{{fact:ctest_cpp:ARMOR-NODE-SOLAR}} Host-Programmen und {{fact:ctest_python:ARMOR-NODE-SOLAR}} Python-Prüfungen (`ctest`)",
      ],
      [
        "Geräte",
        "Voltronic- / MPP-Solar-Wechselrichter, Pylontech-Batterien, ANT-BMS; 10 serielle Ports",
      ],
      [
        "Läuft auf",
        "ESP32-S3-WROOM-1 N16R8 oder Waveshare ESP32-S3-ETH; Host-Tests auf jedem Computer",
      ],
      [
        "Auf echter Hardware",
        "Lesen von Pylontech-Batterien und eines 5-kW-PI30-Wechselrichters, WLAN, die ESP32-S3-ETH-Platine, MQTT, Web-Panel und ein Update über das Netz. Schreiben in Batterien: nur das Zurücksetzen der Zähler. Nachweisstufe: nur Prüfstand (eine Platine auf dem Tisch des Autors); im Feld nicht belegt",
      ],
      [
        "Lizenz",
        "GPL-3.0-or-later",
      ],
    ],
    "status": {
      "software": "Die Firmware wird im ESP-IDF-5.5.5-Container für beide Platinen (WLAN und Ethernet) gebaut.",
      "tests": "33.000+ Prüfungen in {{fact:ctest_cpp:ARMOR-NODE-SOLAR}} Host-Programmen bestehen (`ctest`): die Einstellungen, der Austausch mit jeder Geräteart, die emulierte UART, der Bluetooth-Kanal und die Versionsprüfungen.",
      "protocols": "Rahmen, Prüfsummen und Messwerte von Voltronic, Pylontech und ANT-BMS werden gegen die dokumentierten Rahmen und aufgezeichneten Beispiele geprüft; auf einer Platine wurden Pylontech-Batterien und ein Wechselrichter gelesen.",
      "ui": "Das Web-Panel wurde auf einer Platine benutzt und wird außerdem in einem Browser gegen eine Nachbildung des Knotens erprobt.",
      "hardware": "Auf einer Platine erprobt: Lesen von Pylontech-Batterien und eines 5-kW-PI30-Wechselrichters über RS232, WLAN, die ESP32-S3-ETH-Platine, MQTT, Web-Panel, das Erkennen eines stummen Ports und ein Update über das Netz. Der einzige erprobte Schreibzugriff auf eine Batterie ist das Zurücksetzen der Zähler.",
      "security": "Der Einrichtungscode, die Anmeldung mit Begrenzung falscher Passwörter, die Bluetooth-PIN und die signierten Aktualisierungen sind auf dem Host getestet; es gab keine unabhängige Prüfung.",
      "updates": "Hash- und Ed25519-Signaturprüfung sowie die Rückfalllogik bestehen auf dem Host; auf einer Platine wurde ein Update über das Netz durchgeführt.",
      "writing": "Das Schreiben auf Pylontech-Batterien ist standardmäßig aus; an einer echten Batterie wurde nur das Zurücksetzen ihrer Zähler erprobt, alles andere nur gegen einen Simulator.",
      "integration": "Die Nachrichten des Knotens werden gegen die gemeinsamen Schemas und Konformitätsvektoren von ARMOR-COMMON geprüft. Sein MQTT-Client wird in den Tests gegen einen echten Mosquitto gespielt, und MQTT wurde auf einer Platine erprobt.",
      "docs": "Acht Sprachen, die Firmware-Anleitung, die Verdrahtungshinweise und das Änderungsprotokoll sind aktuell.",
    },
    "docs": [
      "[Knoten-Firmware](docs/NODE_FIRMWARE.md): die Platine, die Ports, der erste Start und die Prüfstand-Checkliste",
      "[Verdrahtung](docs/NODE_HARDWARE.md), [Protokolle](docs/PROTOCOLS.md) und [Nachrichten](docs/SOLAR_MESSAGES.md)",
      "[Batteriewartung](docs/BATTERY_MAINTENANCE.md) und ihr [Prüfstandsplan](docs/BATTERY_BENCH_TEST_PLAN.md)",
      "[Studio-Menüs](docs/STUDIO_MENUS.md), [Prüfstandtests](docs/BENCH_TESTS.md), [Kompatibilitätstabelle](docs/COMPATIBILITY.md), [Einrichtungscode](docs/SETUP_CODE.md) und [Bluetooth-Einrichtung](docs/BLE_PROVISIONING.md)",
    ],
    "contributing_first": "Führe vor einem Pull Request `ctest --test-dir build/host` and `python -I tools/armor_ci_validate.py` aus: Es muss bestehen. Siehe [CONTRIBUTING.md](CONTRIBUTING.md) und den [Verhaltenskodex](CODE_OF_CONDUCT.md).",
    "languages_extra": "",
    "body": {
      "overview": r"""* **Zwei Platinen, eine Firmware:** ein ESP32-S3-WROOM-1 N16R8 per WLAN (Standard) und die Waveshare ESP32-S3-ETH am Ethernet-Kabel (DHCP oder feste Adresse; ihr eigenes WLAN bleibt, um sie vom Handy aus zu erreichen). Das Image wird beim Bauen gewählt (`tools/build_node.sh generic s3-wifi` oder `generic s3-eth`); Pin-Tabelle, Standard-Pins der Ports und Zugangsweg folgen der Platine, und ein Image gilt nur für seine Platine. Beide bauen und sind am Rechner getestet; die WLAN-Variante lief auf einer Platine, die Ethernet-Variante ist nicht erprobt.
* **Die Firmware des Knotens** (ESP32-S3-WROOM-1 N16R8 per WLAN oder Waveshare ESP32-S3-ETH am Kabel): zehn serielle Ports, drei Hardware-UARTs und sieben emulierte (bis 19200 Baud), jeder unabhängig und jeder liest einen Wechselrichter, eine Batterie oder einen Rohmonitor, sodass ein Knoten nur Wechselrichter, nur Batterien oder eine Mischung lesen kann.
* **Das Web-Panel des Knotens,** auch das der Radarknoten: Einrichtung mit einem Code, der auf der USB-Konsole erscheint, Anmeldung und Benutzer, WLAN (Station und Access Point), Broker, Update per Funk mit Rollback, Protokoll, HTTPS und die Seiten der Ports (mit dem, was jeder hört, für noch nicht dekodierte Protokolle) und der Messwerte, in acht Sprachen.
* **Messwertseite des Panels:** das gesamte System addiert, ein Abschnitt je Port und eine Karte je Batterie mit ihren 15 oder 16 Zellen als nach Spannung eingefärbte Balken, Ladezustand, Strom, Temperaturen, Zustand und ein sanftes Blinken bei einem Alarm. Die Messwerte werden Port für Port abgefragt, und die Daten der Ports liegen im externen Speicher, damit vier Batteriestapel den internen Speicher frei lassen (nur auf dem Host geprüft).
* **Voltronic- / MPP-Solar-Wechselrichter** (Axpert, PIP, InfiniSolar und Klone), RS232 mit 2400 Baud: die Rahmen und ihre CRC sowie die Messwerte `QPIGS` (Netz, Ausgang, Batterie, PV, Statusbits), `QMOD` (Modus), `QPIWS` (Warnungen und Störungen mit Namen) und `QPIRI` (Nennwerte). Nur lesende Befehle lassen sich bauen: eine Einstellung ändert, wie das Haus versorgt wird. Drei Dialekte, am Port gewählt oder von ihm gefunden (*auto*): PI30, REVO (ein anderes `QPIGS`, Antworten mit Prüfsumme) und PI18 (`^P005GS`: InfiniSolar V, LV5048, SunGoldPower), nur lesend.
* **Weitere Protokolle, ein Katalog:** Modbus-Wechselrichter und -Laderegler (EASun SMG II, SRNE), DALY-, JBD- und JK-Batterieplatinen, Victron VE.Direct und die Varianten PI41 und PI34 der Voltronic-Familie, jedes mit eigenem Porttyp ([Protokolle](docs/PROTOCOLS.md)). Nach den öffentlichen Dokumenten geschrieben und nur auf einem Rechner erprobt. Ein Wechselrichter, der Modus oder Warnungen nie beantwortet, wird trotzdem gelesen, und die Rohansicht eines Ports zeigt das Gesendete und den letzten Fehler. Ein Modbus-Port kann auch einen Laderegler aus einer Registertabelle lesen („SRNE MPPT (register table)“, standardmäßig aus; nicht an einem Regler erprobt).
* **Batterien über Modbus RTU, Seplos und Growatt:** PACE-, DALY-, JK- und Seplos-V3-Batterien (nur Funktionen 03 und 04, Register aus öffentlichen Dokumenten), Seplos-2.0-Telemetrie und Growatt-Wechselrichter (Eingangsregister). Der Knoten liest sie nur; keines dieser Geräte wurde angeschlossen (nur Simulator).
* **Einen stummen Port sondieren:** eine im Panel gestartete Diagnose, die Geschwindigkeiten, Formate und Polaritäten nur mit lesenden Anfragen durchgeht (nie ein schreibender Befehl), jedes gesendete und empfangene Byte festhält und Echo, Antwort und Stille unterscheidet. Das Erkennen eines stummen Ports wurde auf einer Platine erprobt.
* **Dyness B4850 / Turbo Energy im Growatt-Modus (nur Lesen):** Eine Batterie mit den DIP-Schaltern im Modus "Growatt SPF over RS485" ignoriert jede Pylontech-Frage; der Knoten hat dafür einen eigenen Treiber, `growatt-bms` (eine Variante des Pylontech-Ports: 9600 Baud 8N1, Adressen 1 bis 16, nur Modbus-RTU-Funktion `0x03`; die Funktion `0x10` wird nie gebaut). Er liest die Register `0x0010` bis `0x001F` und, wenn die Batterie sie beantwortet, `0x0020` bis `0x002F`: Ladezustand, Spannung, Strom, Temperatur, Lade- und Entladegrenzen, Kapazität, Zyklen, Gesundheitszustand, Status, Fehler-, Warn- und erweitertes Fehlerwort mit Namen und die Zellextrema, die in derselben Batterienachricht wie bei den anderen Pylontech-Batterien an Server, Studio und Bildschirm gehen. Das Panel bietet ihn als "Dyness B4850 / Turbo Energy (RS485, Growatt-Modus)" in der Markenliste und im RS-485-Profil an (Adresse 1, 9600 Baud), und die Port-Sonde stellt auch die Fragen des Growatt-BMS (Slaves 0 bis 16, bei 9600 und 19200 Baud). Die Einheit des maximalen Ladestroms, das Vorzeichen des Stroms und die Bits des Gesundheitszustands sind Lesarten des öffentlichen Dokuments, das sie nicht klärt. Nur mit dem Simulator erprobt, nicht an einer Batterie: Der Test an einer echten Batterie steht noch am Prüfstand aus.
* **Totale Stille sagt zuerst: A und B vertauschen:** Kommt in keiner Kombination auch nur ein Byte zurück (und kein Rahmenfehler), kann die Sonde eine RS-485-Leitung mit vertauschten A und B nicht von einer toten unterscheiden; ihr Urteil ("Das ist Verkabelung, kein Protokoll") listet die Prüfungen deshalb in dieser Reihenfolge: A und B vertauschen (die häufigste Ursache), die RJ45-Pins der Batterie (Pylontech und Dyness: Pin 1 = 485A, Pin 2 = GND, Pin 3 = 485B, wie im Handbuch des Herstellers), die DIP-Schalter der Adresse, dass das Kabel am RS-485-Port der Batterie steckt (nicht an CAN oder am Link-Port), zuerst nur eine Batterie und ein Neustart der Batterie nach jeder Änderung. Derselbe Text steht im Sondenprotokoll der Firmware, im Panel (acht Sprachen) und in [docs/NODE_FIRMWARE.md](docs/NODE_FIRMWARE.md); kein Protokoll ändert sich. Am Rechner getestet, nicht auf einer Platine.
* **Ein unlesbarer Port sagt, warum:** Die Seite *Anschlüsse* zeigt, ob nur Nullen ankommen, die eigene Anfrage des Knotens zurückkommt, die Bytes unlesbar sind (Geschwindigkeit, Pegel oder Polarität), ein anderes Gerät lesbaren Text schreibt oder nie ein ganzer Rahmen ankommt, mit Geschwindigkeit, Pins, Polarität, Anzahl und letzten Bytes; die Konsole einer Pylontech-Slave-Batterie wird als solche benannt, und ein Modul, das sein Datenblatt nicht beantwortet, ist auf der Seite *Messwerte* markiert. Am Computer getestet, nicht auf einer Platine.
* **Eine Web-Anfrage, die nicht endet, wird gemeldet:** nach 20 Sekunden an derselben Anfrage nennt das Protokoll sie samt dem internen Speicher in diesem Moment, und der Zustandsbericht bringt dies zum Server, obwohl das Panel nicht antwortet; eine Anfrage ab 5 Sekunden ist eine Warnung. Am Computer getestet, nicht auf einer Platine.
* **Batteriegrenzen und Systemladung:** die Grenzen für Zellspannung, Zellenspreizung und Temperatur sind Einstellungen des Knotens (Vorgaben 2,80 / 3,00 / 3,55 / 3,65 V, 50 / 100 mV, 0 / 50 °C), und der Ladezustand des Gesamtsystems wird nach Kapazität gewichtet, ohne Zahl, wenn ein Stapel seine nicht nennt.
* **Pylontech-Batterien** (US2000, US3000, US5000): die `pwr`-Tabelle der Konsole (Spannung, Strom, Temperaturen und Ladezustand jedes Moduls), `bat <n>` (Spannung und Temperatur jeder Zelle) und `info <n>` (Modell, Rest- und Gesamtkapazität, Zyklen), zusammengefasst als ein Stapel mit Gesamtkapazität und -energie, und der RS485-Rahmen mit seinen zwei Prüfungen. Die Formate sind aus dem Gedächtnis der öffentlichen Konsole geschrieben und können sich je nach Firmware unterscheiden. Die Spalten werden über die Namen der Kopfzeile gefunden (auch das Format der US5000 V2.3 mit Id-Spalten, MosTempr und SysAlarm.St), die Restladung und das Balancing kommen aus `bat`, Modell, Nennkapazität und Zyklen aus `info` und `stat`, die einmal abgefragt und eine halbe Stunde behalten werden. Steht der Port auf „RS485 frames“ (standardmäßig aus), werden die Analogwerte des ganzen Stapels und die Ladegrenzen des Masters über RS485 gelesen, nur lesend; nicht an Batterie oder Platine erprobt.
* **Was ein Pylontech-Modul über sich sagt:** sein Modell und die Versionen von Platine und Software, seine Zellen und der zulässige Strom, die Zähler seines Lebens (`stat`), der Zustand jeder Zelle (`soh`, die auffällige markiert) und der neueste Eintrag seines Ereignisprotokolls, mit den Schutznamen genau so, wie die Konsole sie ausgibt. Die Konsole liest nur, und ein Administrator kann herunterladen, was ein Anschluss gehört hat, als Textdatei.
* **Die Nachrichten des Knotens** (`armor/solar/<Knoten>/<Gerät>/state`, eine je Wechselrichter oder Batteriestapel), in ARMOR-COMMON mit Schemas und Konformitätsvektoren definiert; was die Ports erzeugen, wird dagegen geprüft.
* **ANT-BMS-Batterien** (die schwarzen Platinen selbstgebauter Akkus, 7S bis 32S), 3,3-V-UART mit 19200 Baud: beide Protokolle seiner Firmware (der Knoten fragt im einen und dann im anderen und bleibt bei dem, das antwortet), mit Zellen, Temperaturen, Ladezustand, Strom, Kapazitäten sowie den Zuständen der MOSFETs und des Balancers, geprüft an Frames, die an vier echten Modellen aufgezeichnet wurden. Nur Lesen: seine Schreibbefehle können eine Batterie unter Last trennen. Eine Schaltfläche auf der Port-Seite liest außerdem Modell, Version und 56 Schutz- und Balancing-Einstellungen des BMS (neueres Protokoll), nur lesend.
* **Konfiguration vom Handy über Bluetooth,** derselbe Kanal wie beim Radarknoten: Die ARMOR-App findet den Knoten als `ARMOR-XXXXXX` und stellt Name, WLAN, Adresse, Broker und Bluetooth-Modus mit den Benutzern und dem Einrichtungscode des Panels ein ([das Protokoll](docs/BLE_PROVISIONING.md)). Er lauscht nur, solange der Knoten keinen Benutzer hat, sofern nichts anderes eingestellt ist. Der Funkteil lief noch nie auf einer Platine.
* **Die Basisplatine mit Multiplexern (das *mux*-Profil):** drei Hardware-UARTs, je eines hinter einem 74HC4052, bedienen bis zu acht Ports in Gruppen zu 4, 2 und 2, die sich auf ihrer Leitung abwechseln, jeder Port mit eigener Geschwindigkeit und Polarität, und eine LED pro Port über ein 74HC595; die Zellen eines hohen Pylontech-Stapels lassen sich im Wechsel lesen. Für einen Wechselrichter im Standarddialekt sind der **zweite PV-Eingang** (`QPIGS2`) und die **Einheiten eines Parallelsystems** (`QPGS`) optionale Messungen. Nichts davon lief bisher auf einer Platine.
* **Signierte Over-the-Air-Updates:** der Knoten installiert von GitHub nur ein Abbild, dessen SHA-256 stimmt und das eine gültige Ed25519-Signatur des Betreuers trägt (der öffentliche Schlüssel steckt in der Firmware, der private verlässt den Betreuer nie); eine von einem Administrator im Panel von Hand hochgeladene Datei wird weiterhin akzeptiert. Seiten und Meldungen des Panels sind in acht Sprachen.
* **Bluetooth-Kopplung mit PIN:** die sechsstellige PIN wird aus dem Einrichtungscode abgeleitet, auf der USB-Konsole ausgegeben und einem Administrator im Panel angezeigt; das Telefon muss sie eingeben, bevor es die Einstellungen des Knotens schreiben darf.
* **Noch nicht:** die Bluetooth-Verbindung des ANT-BMS (der Knoten nutzt das Kabel, das stabilere von beiden) und Schreibzugriffe auf eine echte Batterie außer dem Zurücksetzen der Zähler.
* **Nur das Haus darf das Panel nutzen:** Das Panel antwortet standardmäßig dem privaten Netz (oder den Netzen, die der Besitzer nennt, etwa einem VPN), lehnt eine Liste ab, die den Speichernden aussperren würde, zählt falsche Passwörter je Person und je Adresse und funktioniert hinter dem Proxy des Servers, sodass man es von außerhalb des Hauses erreicht, ohne den Knoten zu veröffentlichen.
* **Unbekannt ist nicht keine:** ein REVO-Wechselrichter hat keine Warnungsabfrage, deshalb trägt seine Nachricht `warnings_known: false` und Studio zeigt die Warnungen als unbekannt statt als "keine".
* **Optionale verschlüsselte Verbindung zum Broker (TLS):** standardmäßig aus, der Knoten spricht also wie bisher unverschlüsseltes MQTT. Ein Schalter und ein Feld für das Zertifikat der eigenen Zertifizierungsstelle der Anlage (PEM, höchstens 2 KB) auf der Broker-Seite sorgen dafür, dass er sich mit `mqtts://` verbindet, nur dieser Stelle vertraut und prüft, ob das Zertifikat des Brokers für die erreichte Adresse ausgestellt wurde; alles, was nicht genau ein PEM-Zertifikat ist, wird abgelehnt. Durch Host-Tests abgedeckt; der Handshake wurde auf einer Platine noch nicht ausgeführt.
* **Zustandsbericht:** etwa einmal pro Minute veröffentlicht der Knoten, wie lange er läuft und warum er zuletzt neu gestartet ist, seinen freien Speicher, seine Verbindung und sein WLAN-Signal, wie oft er sich mit dem Broker verbunden hat und den letzten protokollierten Fehler (`armor/health/<Knoten>`, der Vertrag `node_health` von ARMOR-COMMON). Der Code, der ihn erzeugt, wird von allen Knoten geteilt und auf einem Computer getestet; auf einer Platine ist er noch nicht gelaufen.
* **Schreiben auf Pylontech-Batterien (standardmäßig aus):** nur typisierte Operationen - Uhr, Zähler und Protokolle, Neustart, Kapazität, das Zurücksetzen des Ladezustands, Grenzwerte und Schutzfunktionen, Ausgänge, Seriennummer, externer Speicher und eine Expertenkonsole mit Sperrliste - in zwei Schritten (vorbereiten, dann mit einem Einmal-Token ausführen), die Batterie wird davor und danach gelesen, das Service-Passwort liegt nur im Knoten, und die Tests laufen gegen eine simulierte Konsole. An einer echten Batterie nicht erprobt: siehe den [Prüfstandsplan](docs/BATTERY_BENCH_TEST_PLAN.md).
* **Steuerung vom Server aus:** Studio kann den Knoten sauber neu starten, bis zu einer Stunde pausieren (er läuft von selbst weiter), seine Arbeit in den Standby setzen (ohne Ende, über Neustarts hinweg gespeichert, der Knoten bleibt verbunden und antwortet weiter), ihn sich zeigen lassen, einen Diagnose-Schnappschuss anfordern und ihn als in Wartung markieren (`armor/control/<Knoten>/...`, der Vertrag `node_control` von ARMOR-COMMON). Jeder Befehl besteht aus zwei Schritten mit einem Einmal-Token, das zu dieser Operation gehört; nur der Server darf sie am Broker schreiben, und es gibt kein Zurücksetzen auf Werkseinstellungen, kein Löschen und keinen Tiefschlaf. Solange der Knoten pausiert oder im Standby ist, beschreibt er keine Batterie (eine laufende Operation lässt sich noch abbrechen) und liest weiter Wechselrichter und Batterien. Der Code wird von allen Knoten geteilt und auf einem Rechner getestet; auf einer Platine ist er noch nicht gelaufen.
* **Absurde Werte werden benannt, nicht versteckt:** Sendet ein Wechselrichter eine unmögliche Zahl, hält der Knoten sie am Grenzwert des Vertrags fest und nennt sie in `clamped`, sodass der Server sie als nicht echt anzeigt; und der Rohdaten-Dump eines Ports wird nur erzeugt, solange das Panel ihn ansieht.
* **Diagnose ohne Kabel:** Nach einem unsauberen Start (Absturz, Watchdog, Spannungseinbruch, fehlgeschlagene Speicherreservierung) nennt der Gesundheitsbericht zehn Minuten lang den Grund; ein Absturz hinterlässt sein Core-Dump, das man im Panel ansehen, herunterladen oder löschen kann; die gespeicherten Einstellungen werden vor jeder Firmware-Installation kopiert und wiederhergestellt, falls ein Update sie beschädigt; und ein Administrator kann den Knoten über den Server mit einem Einmal-Token nach einem Diagnosepaket oder seinem Protokoll fragen.
* **Optionales Versiegeln gespeicherter Geheimnisse:** standardmäßig aus (`security.seal_secrets` oder `nodes.nvs_encryption` des Servers). Eingeschaltet werden die Passwörter, Token, Schlüssel, PINs und Passwort-Hashes, die der Knoten speichert, mit ChaCha20-Poly1305 versiegelt, alles andere bleibt lesbar; Ein- und Ausschalten schreibt sie ohne Verlust um, auch wenn der Knoten mittendrin stehen bleibt. Es wird kein eFuse gebrannt und der Flash nicht verschlüsselt: Der Schlüssel liegt in einer Partition desselben Chips und schützt daher **nicht** vor jemandem, der die Platine hat; ein Knoten, der vor dieser Partition installiert wurde, behält seine Geheimnisse unverändert, bis er mit der neuen Partitionstabelle geflasht wird.""",
      "role": r"""ARMOR-NODE-SOLAR ist das Gateway zwischen den Solargeräten des Hauses und der Familie. Es liest Wechselrichter und Batterien über bis zu zehn serielle Ports und veröffentlicht, was es liest, für [ARMOR-SERVER](https://github.com/JuanenRac/ARMOR-SERVER), der Verlauf, Summen und Alarme führt; die Menüs *Wechselrichter* und *Batterien* von [ARMOR-STUDIO](https://github.com/JuanenRac/ARMOR-STUDIO) und der Solar-Bildschirm von [ARMOR-ANDROID-CONTROL](https://github.com/JuanenRac/ARMOR-ANDROID-CONTROL) zeigen es. Es liest nur: Es schreibt nie eine Einstellung in ein Gerät.

| Name | Wie | Wozu |
|---|---|---|
| ARMOR-SERVER | MQTT `armor/solar/<node>/<device>/state` | Empfängt eine Nachricht je Wechselrichter oder Batteriestapel; ordnet die Wartung einer Batterie an |
| ARMOR-STUDIO | Menüs, Link zum Panel | Zeigt Wechselrichter und Batterien und öffnet das Panel des Knotens |
| ARMOR-ANDROID-CONTROL | Bluetooth | Richtet den Knoten vor Ort ein und zeigt die Energie-Bildschirme |
| ARMOR-COMMON | Solar-Vertrag | Die Nachrichten werden gegen seine Schemas geprüft; die gemeinsame Firmware stammt daraus |""",
      "architecture": r"""<p align="center">
  <img src="images/architecture.svg" alt="Architektur von ARMOR-NODE-SOLAR: wer es aufruft, was es enthält und wovon es abhängt" width="100%">
</p>""",
      "security": r"""| Bedrohung | Abwehr |
|---|---|
| Passwörter im Klartext oder einkompiliert | PBKDF2-HMAC-SHA256 mit 10 000 Runden; kein Passwort in der Firmware (ein Knoten ohne Benutzer geht in die Einrichtung); höchstens 4 Benutzer (Admin oder Betrachter) und 8 bis 64 Zeichen; höchstens 6 Sitzungen, 30 Minuten Leerlauf |
| Einen frisch geflashten Knoten übernehmen | Die Einrichtung braucht einen Startcode: den des Builds (`CONFIG_ARMOR_SETUP_CODE`) oder einen zufälligen im Flash, der auf der USB-Konsole erscheint; mit Flottengeheimnis ist er `HMAC-SHA256(Geheimnis, MAC)`; er ist auch der Schlüssel des Einrichtungs-WLANs (WPA2, nie überbrückt) |
| Das Panel aus dem Internet erreicht | Es antwortet standardmäßig den privaten Netzen eines Hauses (10/8, 172.16/12, 192.168/16, 169.254/16, 127/8 und 100.64/10, wo manche VPNs liegen); die Einstellung `web.admin_sources` listet weitere IPv4-Adressen und Netze (8 Einträge, 120 Zeichen); alles außerhalb wird abgewiesen außer der öffentlichen Identität `GET /api/v1/session`; eine Liste, die den Speichernden aussperren würde, wird abgelehnt |
| Das Panel im Klartext über HTTP | HTTPS auf 443 mit einem vom Knoten selbst erzeugten Zertifikat (selbstsigniert, im Flash, SHA-256-Fingerabdruck zum Vergleichen sichtbar); das Panel kann http, https oder beides sein; das Sitzungscookie ist immer HttpOnly und SameSite=Strict (und Secure über TLS) |
| Eine gefälschte Firmware von GitHub | Ein Image wird nur mit passendem SHA-256 und gültiger Ed25519-Signatur mit dem Schlüssel des Maintainers installiert (`no_checksum`, `no_signature`, `bad_signature`, `checksum_mismatch`, `wrong_firmware`, `not_newer`, `version_mismatch` lehnen es ab); ein manueller Upload durch einen Administrator wird nicht geprüft: eine ausdrückliche Grenze |
| Kapern der Bluetooth-Einrichtung | Eine 6-stellige PIN, abgeleitet vom Einrichtungscode, auf der USB-Konsole und für einen Administrator sichtbar; das Telefon muss sie vor dem Schreiben von Einstellungen eingeben; das Einrichtungsfenster dauert `CONFIG_ARMOR_BLE_SETUP_MINUTES` (standardmäßig 10, 1 bis 120) |
| Ein ferner Befehl, der Schaden anrichtet | Zwei Schritte mit einem Einmal-Token, das an diese Operation gebunden ist; nur der Server darf diese Topics im Broker schreiben; eine Pause dauert höchstens eine Stunde; es gibt weder Werksreset noch Löschen noch Tiefschlaf per Fernbefehl |
| Gespeicherte Geheimnisse, gelesen von jemandem mit der Platine | On a new node (standardmäßig aus, Schalter `security.seal_secrets` oder `nodes.nvs_encryption` des Servers): ChaCha20-Poly1305 für Passwörter, Token, Schlüssel, PINs und Hashes. Es verschlüsselt nicht den Flash und brennt kein eFuse: Der Schlüssel liegt in einer Partition desselben Chips und schützt daher nicht vor dem, der die Platine hat |
| Die Broker-Verbindung im Klartext | Optionales TLS (`mqtts://`) mit der eigenen Zertifizierungsstelle des Besitzers (PEM bis 2 KB) und Namensprüfung; standardmäßig aus. Der Handshake lief nur in Host-Tests, nicht auf einer Platine |
| Eine Batterie, die versehentlich oder von einem Angreifer beschrieben wird | Drei Riegel: die Knoteneinstellung `battery.write_enabled` (Administratoren) mit dem Servicepasswort der Batterie, `ARMOR_BATTERY_WRITE=1` des Servers und die Zugriffsliste des Brokers für `armor/solar/<Knoten>/maintenance/command` und `.../result` |
| Ein wiederholter oder gestohlener Schreibbefehl | Zwei Schritte (Scharfmachen, dann Ausführen mit einem Einmal-Token), ein Scharfmachfenster von 120 s, 30 s Abkühlzeit zwischen Schreibzugriffen auf einen Port, 3 Fehler in 10 Minuten sperren ihn für 5; die Seriennummer der Batterie wird erneut eingetippt, die Batterie muss im Leerlauf und ohne kritischen Alarm sein, und ein Firmware-Image wird 30 Minuten behalten und geprüft |
| Schreiben auf einen Wechselrichter oder ein ANT-BMS | Die Schreibbefehle eines Wechselrichters (eine Einstellung ändert, wie das Haus versorgt wird) und eines ANT-BMS (es kann eine Batterie unter Last trennen) lassen sich nicht einmal bauen |
| Absurde Zahlen als echt angezeigt | Ein unmöglicher Wert wird an der Grenze des Vertrags gehalten und in `clamped` benannt, damit der Server ihn als nicht echt zeigt; ein REVO-Wechselrichter hat keine Warnungsabfrage, daher sagt seine Nachricht `warnings_known: false`, statt keine Warnungen zu behaupten |

Ein 5-kW-PI30-Wechselrichter und Pylontech-Batterien wurden auf einer Platine gelesen, die anderen Wechselrichter-Dialekte nicht; die Formate sind aus öffentlichen Dokumenten und aus dem Gedächtnis geschrieben, und die ANT-BMS-Frames der Tests wurden von anderen aufgezeichnet. Lies [docs/BATTERY_MAINTENANCE.md](docs/BATTERY_MAINTENANCE.md) und [SECURITY.md](SECURITY.md).""",
      "interfaces": r"""| Teil | Was sie festlegt |
|---|---|
| MQTT | `armor/solar/<Knoten>/<Gerät>/state` (eine Nachricht je Wechselrichter oder Batteriestapel, Art `inverter` oder `battery` des ARMOR-COMMON-Vertrags), `armor/solar/<Knoten>/maintenance/{command,result}`, `armor/health/<Knoten>` (Last Will), `armor/control/<id>/{command,result,maintenance}` und `armor/control/all/command` |
| Ports | 10 serielle Ports (3 Hardware-UARTs und 7 emulierte, emuliert bis 19200 Baud); je Port ein Typ: `voltronic` (2400 Baud, alle 5 s), `pylontech` (115200, alle 10 s), `ant` (19200, alle 5 s) oder `raw` (9600, nur hören, veröffentlicht nichts); Wechselrichter-Dialekte `auto`, `pi30`, `revo`, `pi18`; das Mux-Profil hat 3 Portgruppen |
| Abfragen | Voltronic: `QPIGS`, `QMOD`, `QPIWS`, `QPIRI` (und `QPIGS2`, `QPGS` bei einem Standard-Wechselrichter mit dem Mux); Pylontech-Konsole: `pwr`, `bat <n>`, `info <n>`, `stat`, `soh`, Ereignisprotokoll, bis zu 16 Module zellenweise abgefragt |
| Panel | Die Familien-Routen (`tests/check_routes.py` prüft, dass jede vom Panel aufgerufene Route existiert) plus die Seiten für Ports und Messwerte; 52 Fehlercodes mit Text in acht Sprachen (891 Zeilen in `panel/text.js`); die Menüs von Studio stehen in [docs/STUDIO_MENUS.md](docs/STUDIO_MENUS.md) |

**Wie weit jedes Protokoll nachgewiesen ist** (die Protokolltabelle von ARMOR-COMMON; nur die erste Stufe gilt als an einem echten Gerät gelesen):

| Nachweis | Protokolle |
|---|---|
| Von diesem Projekt an einem echten Gerät gelesen | `pylontech-console` |
| Dekodiert eine von anderen veröffentlichte Aufzeichnung eines echten Geräts; dieses Projekt hat es nicht angeschlossen | `pylontech-rs485`, `ant-bms`, `seplos-rs485` |
| Nach öffentlichen Unterlagen geschrieben, nur mit Testdaten erprobt | `pi30`, `pi00`, `pi17`, `pi30-revo`, `pi18`, `pi41`, `pi34`, `modbus-smg2`, `modbus-srne-hybrid`, `modbus-srne-mppt`, `modbus-srne-mppt-table`, `vedirect-mppt`, `vedirect-inverter`, `vedirect-monitor`, `vedirect-monitor-hex`, `pylontech-rs485-system`, `daly-uart`, `jbd`, `jk-rs485`, `modbus-growatt`, `growatt-bms`, `pace-rs485` , `pace-modbus`, `daly-modbus`, `jk-modbus`, `seplos-v3` |""",
      "configuration": r"""| Variable | Standard | Was sie festlegt |
|---|---|---|
| `enabled`, `kind`, `name`, `baud`, `rx`, `tx`, `de`, `poll_s`, `modules`, `dialect` | - | Die Einstellungen jedes Ports: ein oder aus, der Typ, der Gerätename im Topic, die Geschwindigkeit (0 = die des Typs), die Pins (und der DE/RE-Pin eines RS485), die Abfrageperiode (0 = die des Typs), die Modulzahl und der Wechselrichter-Dialekt; höchstens 3 Ersatznetze und 2 Ersatz-Broker |
| `battery.write_enabled` | off | Der Riegel des Knotens für das Schreiben auf eine Pylontech-Batterie (Administratoren, mit dem Servicepasswort der Batterie, das den Knoten nie verlässt) |
| `CONFIG_ARMOR_BOARD_S3_WIFI` / `_S3_ETH` | wifi | Die Platine: ESP32-S3-WROOM-1 N16R8 per WLAN (Standard) oder die Waveshare ESP32-S3-ETH |
| `CONFIG_ARMOR_NODE_ID`, `_SETUP_CODE`, `_FLEET_SECRET`, `_MQTT_*`, `_HEARTBEAT_S`, `_BLE_SETUP_MINUTES`, `_BOOT_FACTORY_RESET` | - | Die Einstellungen, die alle Knoten teilen: der Name (leer ergibt `armor-` und die letzten Bytes der MAC), der Einrichtungscode (leer: zufällig), das Flottengeheimnis (16+ Zeichen, nie im Repository), die ersten Broker-Einstellungen, der Herzschlag (2 bis 300 s), die Minuten der Bluetooth-Einrichtung (1 bis 120) und der Reset mit BOOT (8 s in den ersten 30 s) |
| `system.login_limit_per_minute` | 30 (0-120) | Falsche Passwörter pro Minute, bevor das Panel die Anmeldung für alle sperrt (0 = kein globales Limit); in Studio (eine Schaltfläche an jedem Knoten) oder mit `POST /api/v1/admin/nodes/settings` lesen und ändern, wobei die Panel-Anmeldung einmal benutzt und nie gespeichert wird |
| `system.gateway_rescue` | on | Bei fester Adresse ohne Antwort im Netz nach `system.gateway_rescue_after_s` Sekunden (300, 120 bis 3600) das Rettungs-WLAN öffnen, damit die Adresse korrigiert werden kann; es schließt sich, sobald das Gateway wieder antwortet |
| `security.ota_check_board` | on | Eine hochgeladene Firmware für die andere Platine (WLAN oder Ethernet) abweisen; das Image trägt ein Kennzeichen seiner Platine, das der Knoten beim Empfang liest |
| `security.ota_require_board_mark` | on | Auch ein Image ohne Platinenkennzeichen (eine ältere Firmware) abweisen; zum Zurückgehen auf eine Version aus der Zeit vor den Kennzeichen ausschalten |""",
      "quickstart": r"""**Voraussetzungen:** ein C++17-Compiler für die Host-Tests; der ESP-IDF-5.5.5-Container zum Bauen des Images; ein ESP32-S3-WROOM-1 N16R8 oder ein Waveshare ESP32-S3-ETH.

```bash
cmake -S tests -B build/host && cmake --build build/host && ctest --test-dir build/host   # host tests, -Werror
build/host/emit_poller_samples | python tests/check_samples.py   # what the ports make is accepted by ARMOR-COMMON
tools/build_node.sh generic                       # the image for the N16R8 board in the ESP-IDF container: dist/generic-s3-wifi.bin
tools/build_node.sh generic s3-eth               # the same firmware for the Waveshare ESP32-S3-ETH (Ethernet): dist/generic-s3-eth.bin
node tools/panel_mock.mjs --user admin:adminpass123   # the panel without a board
```

Siehe die [Firmware-Anleitung](docs/NODE_FIRMWARE.md) (die Platine, die Ports, der erste Start und die Prüfliste am Prüfstand) und die [Verdrahtungshinweise](docs/NODE_HARDWARE.md).""",
      "testing": r"""```bash
cmake -S tests -B build/host && cmake --build build/host && ctest --test-dir build/host
python -I tools/armor_ci_validate.py
```

{{fact:ctest_cpp:ARMOR-NODE-SOLAR}} Host-Testprogramme und {{fact:ctest_python:ARMOR-NODE-SOLAR}} Python-Prüfungen laufen unter `ctest`, mit `-Werror` gebaut.

Python-Prüfungen: die Panel-Texte in acht Sprachen, die Tasks, die Speicherpfade, die Bluetooth-Sitzung unter ihrer Sperre und die vom Panel aufgerufenen Routen (und in manchen Knoten die HTTP-Codes oder die Glyphen der Schriften)

Die Host-Tests brauchen einen beliebigen C++17-Compiler (Linux, WSL, MSYS2); das Web-Panel wird außerdem in einem echten Browser gegen einen Ersatzknoten geprüft (`tools/panel_mock.mjs`, `tools/panel_browser_test.mjs`).

`test_clock` gibt nur `ok` aus und hat keinen Zähler; jedes andere Programm meldet seine Prüfungen. Die echten Frames der Tests liegen in `tests/pylontech_real.hpp`, `pylontech_us2000_real.hpp`, `pylontech_logs_real.hpp`, `ant_frames.hpp` und `battery_bench.hpp`.""",
      "build": "`tools/build_node.sh` baut das Image im ESP-IDF-5.5.5-Container, und die Version trägt das Image, sein SHA-256 und seine Ed25519-Signatur, je eines pro Platine; das Image wird beim ersten Mal per USB-C geschrieben und danach vom Panel aktualisiert.",
      "troubleshooting": r"""| Sie sehen | Weil | Tun Sie |
|---|---|---|
| Du hast das Passwort verloren oder der Knoten tritt dem Netz nicht mehr bei | Ein Knoten in der Einrichtung ohne Adresse nach 90 s öffnet ein eigenes WLAN `ARMOR-SETUP-xxxxxx` (öffne `http://192.168.4.1/`) | Zum Neustart BOOT 8 Sekunden in den ersten 30 Sekunden nach dem Einschalten halten (löscht Einstellungen und Benutzer) oder im Panel *Werksreset* nutzen |
| Eine feste Adresse wird gebraucht, oder eine falsche wurde eingetragen | DHCP oder feste Adresse (Maske, Gateway, DNS) wählt man auf der Seite *Netzwerk* oder auf dem ersten Bildschirm, auf jeder Platine; es gilt nach einem Neustart, und eine falsche Adresse korrigiert sich nicht von selbst | Mit dem eigenen WLAN des Knotens verbinden, falls es eingeschaltet ist, oder einige Minuten auf das Rettungsnetz `ARMOR-SETUP-xxxxxx` warten (Passwort ist der Einrichtungscode; nichts wird gelöscht), `http://192.168.4.1/` öffnen und korrigieren; als letzten Ausweg BOOT halten (siehe Zeile darüber) |
| Ein Update von GitHub wird abgelehnt | Die Version enthält keine Prüfsumme oder Signatur, sie passen nicht (`e_no_checksum`, `e_no_signature`, `e_checksum_mismatch`, `e_bad_signature`), hat kein Image für diese Platine (`e_no_asset_for_board`) oder gehört zu einem anderen Projekt (`e_wrong_firmware`) | Der Knoten blieb unverändert; erneut versuchen oder einen Administrator die Datei von Hand hochladen lassen |
| Ein Schreibzugriff auf eine Batterie wird mit einem Code abgelehnt | `serial_mismatch`, `not_pylontech`, `no_battery`, `unknown_model`, `not_idle`, `critical_alarm`, `busy`, `cooldown`, `locked`, `not_armed`, `bad_token`, `expired`, `disabled`, `image_missing`, `image_mismatch`...: Der Knoten lehnt ab, was nicht genau die scharf gemachte Operation ist | Lies den Code im Ergebnis, behebe die Ursache und mache die Operation erneut scharf (siehe [docs/BATTERY_MAINTENANCE.md](docs/BATTERY_MAINTENANCE.md)) |
| Ein Port veröffentlicht nichts | Der Port ist aus, sein Typ ist `raw` (nur hören), Geschwindigkeit oder Pins passen nicht zum Gerät, oder das Gerät antwortet nicht | Prüfe die Port-Einstellungen und die Verdrahtung in [docs/NODE_HARDWARE.md](docs/NODE_HARDWARE.md); das Panel zeigt den Rohdump eines Ports, solange es ihn ansieht |""",
      "structure": structure("de", "ARMOR-NODE-SOLAR"),
      "roadmap": r"""**Bekannte Grenzen heute**

* Rahmen, Prüfsummen und Messwerte von Voltronic, Pylontech und ANT-BMS werden gegen die dokumentierten Rahmen und aufgezeichneten Beispiele geprüft; auf einer Platine wurden Pylontech-Batterien und ein Wechselrichter gelesen.
* Das Web-Panel wurde auf einer Platine benutzt und wird außerdem in einem Browser gegen eine Nachbildung des Knotens erprobt.
* Auf einer Platine erprobt: Lesen von Pylontech-Batterien und eines 5-kW-PI30-Wechselrichters über RS232, WLAN, die ESP32-S3-ETH-Platine, MQTT, Web-Panel, das Erkennen eines stummen Ports und ein Update über das Netz. Der einzige erprobte Schreibzugriff auf eine Batterie ist das Zurücksetzen der Zähler.
* Der Einrichtungscode, die Anmeldung mit Begrenzung falscher Passwörter, die Bluetooth-PIN und die signierten Aktualisierungen sind auf dem Host getestet; es gab keine unabhängige Prüfung.
* Hash- und Ed25519-Signaturprüfung sowie die Rückfalllogik bestehen auf dem Host; auf einer Platine wurde ein Update über das Netz durchgeführt.
* Das Schreiben auf Pylontech-Batterien ist standardmäßig aus; an einer echten Batterie wurde nur das Zurücksetzen ihrer Zähler erprobt, alles andere nur gegen einen Simulator.

**Als Nächstes**

* Die anderen Wechselrichter-Dialekte, die Bluetooth-Verbindung des ANT-BMS (heute wird das Kabel genutzt), Verbünde aus drei oder vier Packs und die übrigen Schreibzugriffe auf eine Batterie erproben.""",
    },
  },
  "fr": {
    "tagline": "Nœud passerelle solaire : lit onduleurs et batteries par jusqu'à dix ports série (firmware ESP32-S3, son panneau web et la bibliothèque de protocoles)",
    "honest": "Le firmware se compile dans le conteneur ESP-IDF 5.5.5, son cœur (les réglages, l'échange avec chaque type d'équipement, l'arithmétique de l'UART émulée, le canal Bluetooth, les contrôles de version et de signature : 33 000+ vérifications dans {{fact:ctest_cpp:ARMOR-NODE-SOLAR}} programmes de test) est testé sur un ordinateur avec des équipements factices, les messages qu'il produit sont acceptés par ARMOR-COMMON et le panneau a été exercé dans un navigateur contre un nœud factice. **Sur une vraie carte, il a lu des batteries Pylontech par ses ports et un onduleur PI30 de 5 kW en RS232, servi le Wi-Fi, le MQTT et le panneau web, fonctionné sur la carte ESP32-S3-ETH et été mis à jour par le réseau, et les batteries se voient avec toutes leurs cellules dans ARMOR-STUDIO et dans l'application du téléphone.** À part la remise à zéro des compteurs d'une batterie, ordonnée depuis l'écran solaire, rien n'a été écrit dans une batterie ; le reste n'est pas confirmé sur du matériel. Les trames ANT-BMS de ses tests ont été capturées par d'autres personnes sur leurs propres unités : ce projet n'en a lu aucune lui-même.",
    "glance": [
      [
        "Rôle",
        "Nœud de terrain solaire pour ESP32-S3 : onduleurs et batteries (famille : Field Nodes, parent : ARMOR-COMMON)",
      ],
      [
        "Technologie",
        "C++17, ESP-IDF 5.5.5, ESP32-S3",
      ],
      [
        "Tests",
        "{{fact:ctest_cpp:ARMOR-NODE-SOLAR}} programmes hôte et {{fact:ctest_python:ARMOR-NODE-SOLAR}} contrôles Python (`ctest`)",
      ],
      [
        "Équipements",
        "Onduleurs Voltronic / MPP Solar, batteries Pylontech, ANT-BMS ; 10 ports série",
      ],
      [
        "Fonctionne sur",
        "ESP32-S3-WROOM-1 N16R8 ou Waveshare ESP32-S3-ETH ; tests sur hôte sur n'importe quel ordinateur",
      ],
      [
        "Sur matériel réel",
        "Lecture de batteries Pylontech et d'un onduleur PI30 de 5 kW, Wi-Fi, la carte ESP32-S3-ETH, MQTT, panneau web et une mise à jour par le réseau. Écriture dans les batteries : seulement la remise à zéro des compteurs. Niveau de preuve : banc seulement (une carte sur le banc de l'auteur) ; pas prouvé sur le terrain",
      ],
      [
        "Licence",
        "GPL-3.0-or-later",
      ],
    ],
    "status": {
      "software": "Le firmware compile dans le conteneur ESP-IDF 5.5.5 pour les deux cartes (Wi-Fi et Ethernet).",
      "tests": "33 000+ vérifications dans {{fact:ctest_cpp:ARMOR-NODE-SOLAR}} programmes d'hôte réussissent (`ctest`) : les réglages, l'échange avec chaque type d'équipement, l'UART émulée, le canal Bluetooth et les contrôles de version.",
      "protocols": "Les trames, sommes de contrôle et mesures Voltronic, Pylontech et ANT-BMS sont vérifiées contre les trames documentées et des échantillons enregistrés ; des batteries Pylontech et un onduleur ont été lus sur une carte.",
      "ui": "Le panneau web a été utilisé sur une carte, et il est aussi exercé dans un navigateur contre une simulation du nœud.",
      "hardware": "Essayé sur une carte : lecture de batteries Pylontech et d'un onduleur PI30 de 5 kW en RS232, Wi-Fi, la carte ESP32-S3-ETH, MQTT, panneau web, la détection d'un port muet et une mise à jour par le réseau. La seule écriture essayée sur une batterie est la remise à zéro des compteurs.",
      "security": "Le code de configuration, la connexion avec une limite de mots de passe erronés, le PIN Bluetooth et les mises à jour signées sont testés sur l'hôte ; il n'y a pas eu de revue indépendante.",
      "updates": "Les contrôles d'empreinte et de signature Ed25519 et la logique de retour arrière passent sur l'hôte ; une mise à jour par le réseau a été faite sur une carte.",
      "writing": "L'écriture sur les batteries Pylontech est désactivée par défaut ; sur une vraie batterie, seule la remise à zéro de ses compteurs a été essayée, le reste uniquement contre un simulateur.",
      "integration": "Les messages du nœud sont validés par rapport aux schémas partagés et aux vecteurs de conformité d'ARMOR-COMMON. Son client MQTT est joué contre un vrai Mosquitto dans les tests, et MQTT a été essayé sur une carte.",
      "docs": "Huit langues, le guide du firmware, les notes de câblage et le journal des modifications sont à jour.",
    },
    "docs": [
      "[Firmware du nœud](docs/NODE_FIRMWARE.md) : la carte, les ports, le premier démarrage et la liste de contrôle du banc",
      "[Câblage](docs/NODE_HARDWARE.md), [protocoles](docs/PROTOCOLS.md) et [messages](docs/SOLAR_MESSAGES.md)",
      "[Maintenance des batteries](docs/BATTERY_MAINTENANCE.md) et son [plan d'essais de banc](docs/BATTERY_BENCH_TEST_PLAN.md)",
      "[Menus de Studio](docs/STUDIO_MENUS.md), [essais de banc](docs/BENCH_TESTS.md), [table de compatibilité](docs/COMPATIBILITY.md), [code de configuration](docs/SETUP_CODE.md) et [mise en service Bluetooth](docs/BLE_PROVISIONING.md)",
    ],
    "contributing_first": "Avant une pull request, lancez `ctest --test-dir build/host` and `python -I tools/armor_ci_validate.py` : il doit réussir. Voir [CONTRIBUTING.md](CONTRIBUTING.md) et le [code de conduite](CODE_OF_CONDUCT.md).",
    "languages_extra": "",
    "body": {
      "overview": r"""* **Deux cartes, un firmware :** une ESP32-S3-WROOM-1 N16R8 en Wi-Fi (par défaut) et la Waveshare ESP32-S3-ETH sur son câble Ethernet (DHCP ou adresse fixe ; son propre réseau Wi-Fi est conservé pour la joindre depuis un téléphone). L'image se choisit à la compilation (`tools/build_node.sh generic s3-wifi` ou `generic s3-eth`) ; la table des broches, les broches par défaut des ports et l'accès suivent la carte, et une image ne vaut que pour sa carte. Les deux compilent et sont testées sur ordinateur ; celle en Wi-Fi a tourné sur une carte, celle en Ethernet n'a pas été essayée.
* **Le firmware du nœud** (ESP32-S3-WROOM-1 N16R8 en Wi-Fi, ou Waveshare ESP32-S3-ETH sur câble) : dix ports série, trois UART matériels et sept émulés (jusqu'à 19200 bauds), chacun indépendant et lisant un onduleur, une batterie ou un moniteur brut, si bien qu'un nœud peut lire seulement des onduleurs, seulement des batteries ou un mélange.
* **Le panneau web du nœud,** celui des nœuds radar aussi : configuration avec un code affiché sur la console USB, connexion et utilisateurs, Wi-Fi (station et point d'accès), broker, mise à jour par radio avec retour arrière, journal, HTTPS, et les pages des ports (avec ce que chacun entend, pour les protocoles pas encore décodés) et des relevés, en huit langues.
* **Page des mesures du panneau :** l'ensemble du système additionné, une section par port et une carte par batterie avec ses 15 ou 16 cellules en barres colorées selon la tension, état de charge, courant, températures, santé et un clignotement doux en cas d'alarme. Les relevés sont demandés port par port et les données des ports sont gardées dans la mémoire externe, pour que quatre piles de batteries laissent la mémoire interne libre (vérifié sur l'hôte seulement).
* **Onduleurs Voltronic / MPP Solar** (Axpert, PIP, InfiniSolar et clones), RS232 à 2400 bauds : les trames et leur CRC, et les relevés `QPIGS` (réseau, sortie, batterie, PV, bits d'état), `QMOD` (mode), `QPIWS` (avertissements et pannes par nom) et `QPIRI` (valeurs nominales). Seules les commandes de lecture peuvent être construites : un réglage change la façon dont la maison est alimentée. Trois dialectes, choisis sur le port ou trouvés par lui (*auto*) : PI30, REVO (un autre `QPIGS`, réponses avec somme de contrôle) et PI18 (`^P005GS` : InfiniSolar V, LV5048, SunGoldPower), en lecture seule.
* **Autres protocoles, un seul catalogue :** onduleurs et chargeurs Modbus (EASun SMG II, SRNE), cartes de batterie DALY, JBD et JK, Victron VE.Direct et les variantes PI41 et PI34 de la famille Voltronic, chacun avec son type de port ([protocoles](docs/PROTOCOLS.md)). Écrits d'après les documents publics et essayés seulement sur un ordinateur. Un onduleur qui ne répond jamais au mode ou aux avertissements est tout de même lu, et la vue brute d'un port montre ce qui a été envoyé et la dernière erreur. Un port Modbus peut aussi lire un régulateur de charge à partir d'une table de registres (« SRNE MPPT (register table) », désactivé par défaut ; non essayé sur un régulateur).
* **Batteries en Modbus RTU, Seplos et Growatt :** batteries PACE, DALY, JK et Seplos V3 (fonctions 03 et 04 uniquement, registres issus de documents publics), télémétrie Seplos 2.0 et onduleurs Growatt (registres d'entrée). Le nœud ne fait que les lire ; aucun de ces équipements n'a été branché (simulateur uniquement).
* **Sonder un port muet :** un diagnostic lancé depuis le panneau, qui parcourt vitesses, formats et polarités avec des questions de lecture seulement (jamais d'ordre d'écriture), garde chaque octet envoyé et reçu et distingue un écho d'une réponse et du silence. La détection d'un port muet a été essayée sur une carte.
* **Dyness B4850 / Turbo Energy dans son mode Growatt (lecture seule) :** une batterie dont les interrupteurs DIP sont sur le mode "Growatt SPF over RS485" ignore toute question Pylontech ; le nœud a donc un pilote à lui, `growatt-bms` (une variante du port Pylontech : 9600 bauds 8N1, adresses 1 à 16, seulement la fonction `0x03` de Modbus RTU ; la fonction `0x10` n'est jamais construite). Il lit les registres `0x0010` à `0x001F` et, si la batterie y répond, `0x0020` à `0x002F` : état de charge, tension, courant, température, limites de charge et de décharge, capacité, cycles, état de santé, état, mots d'erreur, d'avertissement et d'erreur étendue par leur nom et les extrêmes des cellules, envoyés au serveur, à Studio et à l'écran dans le même message de batterie que les autres batteries Pylontech. Le panneau la propose comme "Dyness B4850 / Turbo Energy (RS485, mode Growatt)" dans la liste des marques et dans le profil RS-485 (adresse 1, 9600 bauds), et la sonde de port pose aussi les questions du BMS Growatt (esclaves 0 à 16, à 9600 et 19200 bauds). L'unité du courant de charge maximal, le signe du courant et les bits de l'état de santé sont des lectures du document public, qui ne les tranche pas. Essayé seulement avec le simulateur, pas sur une batterie : l'essai sur une vraie batterie reste à faire au banc.
* **Le silence total dit d'abord d'inverser A et B :** quand pas un octet ne revient, quelle que soit la combinaison (et sans erreur de trame), la sonde ne peut pas distinguer une ligne RS-485 aux fils A et B inversés d'une ligne morte ; son verdict ("C'est du câblage, pas un protocole") liste donc les vérifications dans cet ordre : inverser A et B (la cause la plus fréquente), les broches RJ45 de la batterie (Pylontech et Dyness : broche 1 = 485A, broche 2 = GND, broche 3 = 485B, comme dans la notice du fabricant), les interrupteurs DIP d'adresse, que le câble soit sur le port RS-485 de la batterie (pas sur le CAN ni sur le port de liaison), une seule batterie au début, et un redémarrage de la batterie après chaque changement. Le même texte est dans le registre de la sonde du firmware, dans le panneau (huit langues) et dans [docs/NODE_FIRMWARE.md](docs/NODE_FIRMWARE.md) ; aucun protocole ne change. Testé sur ordinateur, pas sur une carte.
* **Un port illisible dit pourquoi :** la page *Ports* indique si seuls des zéros arrivent, si la question du nœud revient, si les octets sont illisibles (vitesse, niveau ou polarité), si un autre équipement écrit un texte lisible ou si aucune trame n'est jamais complète, avec la vitesse, les broches, la polarité, le nombre d'octets et les derniers ; la console d'une batterie Pylontech esclave est signalée comme telle, et un module qui ne répond pas à sa fiche est marqué sur la page *Lectures*. Testé sur ordinateur ; pas sur une carte.
* **Une requête web qui ne se termine pas est signalée :** après 20 secondes sur la même requête, le journal la nomme, avec la mémoire interne à ce moment, et le rapport d'état la porte au serveur même si le panneau ne répond pas ; une requête de 5 secondes ou plus est un avertissement. Testé sur ordinateur, pas sur une carte.
* **Seuils de batterie et charge du système :** les seuils de cellule, d'écart entre cellules et de température sont des réglages du nœud (par défaut 2,80 / 3,00 / 3,55 / 3,65 V, 50 / 100 mV, 0 / 50 °C), et l'état de charge de l'ensemble est pondéré par la capacité, sans valeur quand un pack ne dit pas la sienne.
* **Batteries Pylontech** (US2000, US3000, US5000) : le tableau `pwr` de la console (tension, courant, températures et état de charge de chaque module), `bat <n>` (tension et température de chaque cellule) et `info <n>` (modèle, capacité restante et totale, cycles), résumés en une pile avec sa capacité et son énergie totales, et la trame RS485 avec ses deux contrôles. Les formats sont écrits de mémoire de la console publique et peuvent varier selon les firmwares. Les colonnes sont trouvées par les noms de l'en-tête (y compris le format de l'US5000 V2.3 avec ses colonnes Id, MosTempr et SysAlarm.St), la charge restante et l'équilibrage viennent de `bat`, et le modèle, la capacité nominale et les cycles de `info` et `stat`, demandés une fois et gardés une demi-heure. Avec le port réglé sur « RS485 frames » (désactivé par défaut), les valeurs analogiques de toute la pile et les limites de charge du maître sont lues en RS485, en lecture seule ; non essayé sur une batterie ni une carte.
* **Ce qu'un module Pylontech dit de lui-même :** son modèle et les versions de sa carte et de son logiciel, ses cellules et le courant qu'il admet, les compteurs de sa vie (`stat`), la santé de chaque cellule (`soh`, l'anormale marquée) et l'entrée la plus récente de son journal d'événements, avec les noms des protections tels que la console les imprime. La console ne fait que lire, et un administrateur peut télécharger sous forme de fichier texte ce qu'un port a entendu.
* **Les messages du nœud** (`armor/solar/<nœud>/<appareil>/state`, un par onduleur ou pile de batteries), définis dans ARMOR-COMMON avec schémas et vecteurs de conformité ; ce que produisent les ports est vérifié contre eux.
* **Batteries ANT-BMS** (les cartes noires des packs faits maison, 7S à 32S), UART 3,3 V à 19200 bauds : les deux protocoles de son firmware (le nœud demande dans l'un puis dans l'autre et garde celui qui répond), avec les cellules, les températures, l'état de charge, le courant, les capacités et les états des MOSFET et de l'équilibreur, vérifiés sur des trames capturées sur quatre modèles réels. Lecture seule : ses commandes d'écriture peuvent déconnecter une batterie en charge. Un bouton de la page des ports lit aussi le modèle, la version et les 56 réglages de protection et d'équilibrage du BMS (protocole récent), en lecture seule.
* **Configuration depuis le téléphone en Bluetooth,** le même canal que celui du nœud radar : l'app ARMOR trouve le nœud sous le nom `ARMOR-XXXXXX` et règle son nom, son Wi-Fi, son adresse, son broker et son mode Bluetooth avec les utilisateurs et le code de mise en service du panneau ([le protocole](docs/BLE_PROVISIONING.md)). Il n'écoute que tant que le nœud n'a pas d'utilisateur, sauf réglage contraire. La partie radio n'a jamais tourné sur une carte.
* **La carte de base avec multiplexeurs (le profil *mux*) :** trois UART matériels, chacun derrière un 74HC4052, desservent jusqu'à huit ports en groupes de 4, 2 et 2 qui se relaient sur leur ligne, chaque port avec sa propre vitesse et sa propre polarité, et une LED par port via un 74HC595 ; les cellules d'une grande pile Pylontech peuvent être lues à tour de rôle. Pour un onduleur en dialecte standard, la **seconde entrée photovoltaïque** (`QPIGS2`) et les **unités d'un système en parallèle** (`QPGS`) sont des lectures facultatives. Rien de tout cela n'a tourné sur une carte.
* **Mises à jour par radio signées :** le nœud n'installe depuis GitHub qu'une image dont le SHA-256 correspond et qui porte une signature Ed25519 valide du responsable (la clé publique est dans le firmware, la privée ne quitte jamais le responsable) ; un fichier envoyé à la main par un administrateur dans le panneau reste accepté. Les pages et messages du panneau sont en huit langues.
* **Appairage Bluetooth avec un PIN :** le PIN à six chiffres est dérivé du code de configuration, imprimé sur la console USB et montré à un administrateur dans le panneau ; le téléphone doit le saisir avant de pouvoir écrire les réglages du nœud.
* **Pas encore :** la liaison Bluetooth de l'ANT-BMS (le nœud utilise le câble, le plus stable des deux) et des écritures sur une vraie batterie autres que la remise à zéro des compteurs.
* **Seule la maison peut utiliser le panneau :** le panneau répond par défaut au réseau privé (ou aux réseaux que son propriétaire indique, comme un VPN), refuse une liste qui exclurait celui qui l'enregistre, compte les mauvais mots de passe par personne et par adresse, et fonctionne derrière le proxy du serveur pour être atteint depuis l'extérieur sans publier le nœud.
* **Inconnu ne veut pas dire aucun :** un onduleur REVO n'a pas de requête d'avertissements, son message porte donc `warnings_known: false` et Studio affiche les avertissements comme inconnus et non comme "aucun".
* **Liaison chiffrée facultative avec le broker (TLS) :** désactivée par défaut, le nœud parle donc MQTT non chiffré comme avant. Un interrupteur et une zone pour le certificat de l'autorité propre à l'installation (PEM, 2 Ko au plus) dans la page Broker lui font se connecter en `mqtts://`, ne faire confiance qu'à cette autorité et vérifier que le certificat du broker a été établi pour l'adresse atteinte ; ce qui n'est pas un seul certificat PEM est refusé. Couvert par des tests sur ordinateur ; la poignée de main n'a pas encore été exécutée sur une carte.
* **Rapport de santé :** environ une fois par minute le nœud publie depuis combien de temps il tourne et pourquoi il a redémarré la dernière fois, sa mémoire libre, sa liaison et son signal Wi-Fi, combien de fois il s'est connecté au broker et la dernière erreur notée (`armor/health/<nœud>`, le contrat `node_health` d'ARMOR-COMMON). Le code qui le construit est partagé par tous les nœuds et testé sur un ordinateur ; il n'a pas tourné sur une carte.
* **Écriture sur les batteries Pylontech (désactivée par défaut) :** uniquement des opérations typées - horloge, compteurs et journaux, redémarrage, capacité, la réinitialisation du niveau de charge, limites et protections, sorties, numéro de série, mémoire externe et une console expert avec liste de blocage - en deux étapes (préparer, puis exécuter avec un jeton à usage unique), la batterie étant lue avant et après, le mot de passe de service gardé seulement dans le nœud et une console simulée pour les tests. Non essayé sur une vraie batterie : voir le [plan d'essais sur banc](docs/BATTERY_BENCH_TEST_PLAN.md).
* **Commande depuis le serveur :** Studio peut redémarrer le nœud proprement, le mettre en pause jusqu'à une heure (il reprend seul), mettre son travail en veille (sans fin, conservée aux redémarrages, le nœud reste connecté et continue de répondre), le faire se signaler, demander un instantané de diagnostic et le marquer en maintenance (`armor/control/<nœud>/...`, le contrat `node_control` d'ARMOR-COMMON). Chaque ordre se fait en deux temps avec un jeton à usage unique propre à cette opération, seul le serveur peut les écrire sur le broker, et il n'existe ni réinitialisation d'usine, ni effacement, ni sommeil profond. Tant que le nœud est en pause ou en veille, il n'écrit dans aucune batterie (une opération en cours peut encore être annulée) et continue de lire onduleurs et batteries. Le code est partagé par tous les nœuds et testé sur un ordinateur ; il n'a pas tourné sur une carte.
* **Les valeurs absurdes sont nommées, pas cachées :** quand un onduleur envoie un nombre impossible, le nœud le retient à la limite du contrat et le nomme dans `clamped`, si bien que le serveur l'affiche comme non réel ; et le vidage brut d'un port n'est produit que pendant que le panneau le regarde.
* **Diagnostic sans câble :** après un démarrage qui n'était pas propre (plantage, chien de garde, chute d'alimentation, allocation échouée), le rapport de santé en donne la raison pendant dix minutes ; un plantage laisse son vidage mémoire (core dump) à consulter, télécharger ou effacer depuis le panneau ; les réglages enregistrés sont copiés avant chaque installation de micrologiciel et récupérés si une mise à jour les abîme ; et un administrateur peut demander au nœud, via le serveur, un paquet de diagnostic ou son journal avec un jeton à usage unique.
* **Scellement facultatif des secrets enregistrés :** désactivé par défaut (`security.seal_secrets`, ou `nodes.nvs_encryption` du serveur). Activé, les mots de passe, jetons, clés, codes PIN et empreintes de mots de passe que le nœud enregistre sont scellés avec ChaCha20-Poly1305 et tout le reste reste lisible ; l'activer ou le désactiver les réécrit sans rien perdre, même si le nœud s'arrête en route. Aucun eFuse n'est brûlé et la flash n'est pas chiffrée : la clé est dans une partition de la même puce, donc cela ne protège **pas** contre quelqu'un qui tient la carte, et un nœud installé avant cette partition garde ses secrets tels quels jusqu'à ce qu'il soit flashé avec la nouvelle table de partitions.""",
      "role": r"""ARMOR-NODE-SOLAR est la passerelle entre le matériel solaire de la maison et la famille. Il lit onduleurs et batteries par jusqu'à dix ports série et publie ce qu'il lit pour [ARMOR-SERVER](https://github.com/JuanenRac/ARMOR-SERVER), qui garde l'historique, les totaux et les alarmes ; les menus *Onduleurs* et *Batteries* d'[ARMOR-STUDIO](https://github.com/JuanenRac/ARMOR-STUDIO) et l'écran Solaire d'[ARMOR-ANDROID-CONTROL](https://github.com/JuanenRac/ARMOR-ANDROID-CONTROL) le montrent. Il ne fait que lire : il n'écrit jamais un réglage dans un équipement.

| Nom | Comment | À quoi ça sert |
|---|---|---|
| ARMOR-SERVER | MQTT `armor/solar/<node>/<device>/state` | Reçoit un message par onduleur ou pile de batteries ; commande la maintenance d'une batterie |
| ARMOR-STUDIO | menus, lien vers le panneau | Montre onduleurs et batteries et ouvre le panneau du nœud |
| ARMOR-ANDROID-CONTROL | Bluetooth | Configure le nœud sur le terrain et montre les écrans d'énergie |
| ARMOR-COMMON | contrat solaire | Les messages sont vérifiés avec ses schémas ; le firmware commun en est copié |""",
      "architecture": r"""<p align="center">
  <img src="images/architecture.svg" alt="Architecture de ARMOR-NODE-SOLAR : qui l'appelle, ce qu'il contient et de quoi il dépend" width="100%">
</p>""",
      "security": r"""| Menace | Défense |
|---|---|
| Mots de passe en clair ou compilés | PBKDF2-HMAC-SHA256 avec 10 000 tours ; aucun mot de passe dans le firmware (un nœud sans utilisateur passe en configuration) ; au plus 4 utilisateurs (admin ou lecteur) et de 8 à 64 caractères ; au plus 6 sessions, 30 minutes d'inactivité |
| Prendre un nœud tout juste flashé | La configuration exige un code de démarrage : celui du build (`CONFIG_ARMOR_SETUP_CODE`) ou un code aléatoire gardé en flash et affiché sur la console USB ; avec un secret de flotte c'est `HMAC-SHA256(secret, MAC)` ; c'est aussi la clé du Wi-Fi de configuration (WPA2, jamais ponté) |
| Le panneau atteint depuis Internet | Il répond par défaut aux réseaux privés d'une maison (10/8, 172.16/12, 192.168/16, 169.254/16, 127/8 et 100.64/10 où vivent certains VPN) ; le réglage `web.admin_sources` liste d'autres adresses et réseaux IPv4 (8 entrées, 120 caractères) ; tout le reste est refusé sauf l'identité publique `GET /api/v1/session` ; une liste qui exclurait celui qui l'enregistre est rejetée |
| Le panneau en clair en HTTP | HTTPS sur le 443 avec un certificat que le nœud fabrique lui-même (autosigné, en flash, empreinte SHA-256 visible pour comparer) ; le panneau peut être http, https ou les deux ; le cookie de session est toujours HttpOnly et SameSite=Strict (et Secure en TLS) |
| Un faux firmware depuis GitHub | Une image n'est installée qu'avec un SHA-256 concordant et une signature Ed25519 valide faite avec la clé du mainteneur (`no_checksum`, `no_signature`, `bad_signature`, `checksum_mismatch`, `wrong_firmware`, `not_newer`, `version_mismatch` la refusent) ; un envoi manuel par un administrateur n'est pas vérifié : une limite explicite |
| Détournement de la configuration Bluetooth | Un PIN à 6 chiffres dérivé du code de configuration, visible sur la console USB et pour un administrateur ; le téléphone doit le saisir avant d'écrire des réglages ; la fenêtre dure `CONFIG_ARMOR_BLE_SETUP_MINUTES` (10 par défaut, de 1 à 120) |
| Un ordre distant qui fait du mal | Deux étapes avec un jeton à usage unique lié à cette opération ; seul le serveur peut écrire ces topics dans le broker ; une pause dure une heure au plus ; il n'y a ni réinitialisation d'usine, ni effacement, ni sommeil profond par ordre distant |
| Secrets stockés lus par qui a la carte | Optionnel (désactivé par défaut, interrupteur `security.seal_secrets` ou `nodes.nvs_encryption` du serveur) : ChaCha20-Poly1305 pour mots de passe, jetons, clés, PIN et hachages. Il ne chiffre pas la flash et ne grille aucun eFuse : la clé est dans une partition de la même puce, il ne protège donc pas contre qui tient la carte |
| Le lien avec le broker en clair | TLS optionnel (`mqtts://`) avec l'autorité propre du propriétaire (PEM jusqu'à 2 Ko) et vérification du nom ; désactivé par défaut. Le handshake n'a tourné qu'en tests sur hôte, pas sur une carte |
| Une batterie écrite par erreur ou par un attaquant | Trois verrous : le réglage du nœud `battery.write_enabled` (administrateurs) avec le mot de passe de service de la batterie, `ARMOR_BATTERY_WRITE=1` du serveur, et la liste d'accès du broker pour `armor/solar/<nœud>/maintenance/command` et `.../result` |
| Un ordre d'écriture répété ou volé | Deux étapes (armer, puis exécuter avec un jeton à usage unique), fenêtre d'armement de 120 s, 30 s de refroidissement entre écritures sur un port, 3 échecs en 10 minutes le bloquent 5 ; le numéro de série de la batterie est ressaisi, la batterie doit être au repos et sans alarme critique, et l'image de firmware est gardée 30 minutes et vérifiée |
| Écrire sur un onduleur ou un ANT-BMS | Les commandes d'écriture d'un onduleur (un réglage change l'alimentation de la maison) et d'un ANT-BMS (il peut déconnecter une batterie sous charge) ne peuvent même pas être construites |
| Des nombres absurdes présentés comme réels | Une valeur impossible est retenue à la limite du contrat et nommée dans `clamped`, pour que le serveur l'affiche comme non réelle ; un onduleur REVO n'a pas de requête d'avertissements, son message dit donc `warnings_known: false` au lieu d'affirmer l'absence d'avertissements |

Un onduleur PI30 de 5 kW et des batteries Pylontech ont été lus sur une carte, pas les autres dialectes d'onduleur ; les formats sont écrits d'après des documents publics et de mémoire, et les trames ANT-BMS des tests ont été capturées par d'autres personnes. Lisez [docs/BATTERY_MAINTENANCE.md](docs/BATTERY_MAINTENANCE.md) et [SECURITY.md](SECURITY.md).""",
      "interfaces": r"""| Partie | Ce qu'elle règle |
|---|---|
| MQTT | `armor/solar/<nœud>/<appareil>/state` (un message par onduleur ou pile de batteries, type `inverter` ou `battery` du contrat d'ARMOR-COMMON), `armor/solar/<nœud>/maintenance/{command,result}`, `armor/health/<nœud>` (testament), `armor/control/<id>/{command,result,maintenance}` et `armor/control/all/command` |
| Ports | 10 ports série (3 UART matérielles et 7 émulées, jusqu'à 19200 bauds en émulation) ; par port un type : `voltronic` (2400 bauds, toutes les 5 s), `pylontech` (115200, toutes les 10 s), `ant` (19200, toutes les 5 s) ou `raw` (9600, écoute seule, ne publie rien) ; dialectes d'onduleur `auto`, `pi30`, `revo`, `pi18` ; le profil mux a 3 groupes de ports |
| Requêtes | Voltronic : `QPIGS`, `QMOD`, `QPIWS`, `QPIRI` (et `QPIGS2`, `QPGS` sur un onduleur standard avec le mux) ; console Pylontech : `pwr`, `bat <n>`, `info <n>`, `stat`, `soh`, journal d'événements, jusqu'à 16 modules interrogés cellule par cellule |
| Panneau | Les routes de la famille (`tests/check_routes.py` vérifie que toute route appelée par le panneau existe) plus les pages des ports et des mesures ; 52 codes d'erreur avec texte en huit langues (891 lignes dans `panel/text.js`) ; les menus de Studio sont dans [docs/STUDIO_MENUS.md](docs/STUDIO_MENUS.md) |

**Jusqu'où chaque protocole est prouvé** (la table des protocoles d'ARMOR-COMMON ; seul le premier niveau compte comme lu sur un appareil réel) :

| Preuve | Protocoles |
|---|---|
| Lu sur un appareil réel par ce projet | `pylontech-console` |
| Décode une capture d'un appareil réel publiée par quelqu'un d'autre ; ce projet ne l'a pas branché | `pylontech-rs485`, `ant-bms`, `seplos-rs485` |
| Écrit d'après des documents publics, essayé seulement avec des trames de test | `pi30`, `pi00`, `pi17`, `pi30-revo`, `pi18`, `pi41`, `pi34`, `modbus-smg2`, `modbus-srne-hybrid`, `modbus-srne-mppt`, `modbus-srne-mppt-table`, `vedirect-mppt`, `vedirect-inverter`, `vedirect-monitor`, `vedirect-monitor-hex`, `pylontech-rs485-system`, `daly-uart`, `jbd`, `jk-rs485`, `modbus-growatt`, `growatt-bms`, `pace-rs485` , `pace-modbus`, `daly-modbus`, `jk-modbus`, `seplos-v3` |""",
      "configuration": r"""| Variable | Par défaut | Ce qu'elle règle |
|---|---|---|
| `enabled`, `kind`, `name`, `baud`, `rx`, `tx`, `de`, `poll_s`, `modules`, `dialect` | - | Les réglages de chaque port : activé ou non, le type, le nom de l'appareil dans le topic, la vitesse (0 = celle du type), les broches (et la broche DE/RE d'un RS485), la période d'interrogation (0 = celle du type), le nombre de modules et le dialecte de l'onduleur ; au plus 3 réseaux de secours et 2 brokers de secours |
| `battery.write_enabled` | off | Le verrou du nœud pour écrire sur une batterie Pylontech (administrateurs, avec le mot de passe de service de la batterie, qui ne quitte jamais le nœud) |
| `CONFIG_ARMOR_BOARD_S3_WIFI` / `_S3_ETH` | wifi | La carte : ESP32-S3-WROOM-1 N16R8 en Wi-Fi (par défaut) ou la Waveshare ESP32-S3-ETH |
| `CONFIG_ARMOR_NODE_ID`, `_SETUP_CODE`, `_FLEET_SECRET`, `_MQTT_*`, `_HEARTBEAT_S`, `_BLE_SETUP_MINUTES`, `_BOOT_FACTORY_RESET` | - | Les réglages que tous les nœuds partagent : le nom (vide donne `armor-` et les derniers octets de la MAC), le code de configuration (vide : aléatoire), le secret de flotte (16+ caractères, jamais dans le dépôt), les premiers réglages du broker, le battement (de 2 à 300 s), les minutes de configuration Bluetooth (de 1 à 120) et la réinitialisation avec BOOT (8 s dans les 30 premières s) |
| `system.login_limit_per_minute` | 30 (0-120) | Mots de passe erronés par minute avant que le panneau verrouille la connexion pour tous (0 = pas de limite globale) ; on le lit et le change depuis Studio (un bouton sur chaque nœud) ou avec `POST /api/v1/admin/nodes/settings`, l'identifiant du panneau étant utilisé une fois et jamais conservé |
| `system.gateway_rescue` | on | Avec une adresse fixe et rien qui réponde sur le réseau, ouvrir le réseau Wi-Fi de secours après `system.gateway_rescue_after_s` secondes (300, de 120 à 3600) pour corriger l'adresse ; il se ferme quand la passerelle répond de nouveau |
| `security.ota_check_board` | on | Refuser un firmware envoyé construit pour l'autre carte (Wi-Fi ou Ethernet) ; l'image porte une marque de sa carte que le nœud lit à l'arrivée |
| `security.ota_require_board_mark` | on | Refuser aussi une image sans marque de carte (un ancien firmware) ; à désactiver pour revenir à une version faite avant les marques |""",
      "quickstart": r"""**Prérequis:** un compilateur C++17 pour les tests sur hôte ; le conteneur ESP-IDF 5.5.5 pour construire l'image ; une ESP32-S3-WROOM-1 N16R8 ou une Waveshare ESP32-S3-ETH.

```bash
cmake -S tests -B build/host && cmake --build build/host && ctest --test-dir build/host   # host tests, -Werror
build/host/emit_poller_samples | python tests/check_samples.py   # what the ports make is accepted by ARMOR-COMMON
tools/build_node.sh generic                       # the image for the N16R8 board in the ESP-IDF container: dist/generic-s3-wifi.bin
tools/build_node.sh generic s3-eth               # the same firmware for the Waveshare ESP32-S3-ETH (Ethernet): dist/generic-s3-eth.bin
node tools/panel_mock.mjs --user admin:adminpass123   # the panel without a board
```

Voir le [guide du firmware](docs/NODE_FIRMWARE.md) (la carte, les ports, le premier démarrage et la liste d'essais sur banc) et les [notes de câblage](docs/NODE_HARDWARE.md).""",
      "testing": r"""```bash
cmake -S tests -B build/host && cmake --build build/host && ctest --test-dir build/host
python -I tools/armor_ci_validate.py
```

{{fact:ctest_cpp:ARMOR-NODE-SOLAR}} programmes de test sur hôte et {{fact:ctest_python:ARMOR-NODE-SOLAR}} contrôles Python tournent sous `ctest`, compilés avec `-Werror`.

Contrôles Python : les textes du panneau en huit langues, les tâches, les chemins de sauvegarde, la session Bluetooth sous son verrou et les routes appelées par le panneau (et, dans certains nœuds, les codes HTTP ou les glyphes des polices)

Les tests sur hôte demandent un compilateur C++17 quelconque (Linux, WSL, MSYS2) ; le panneau web est aussi exercé dans un vrai navigateur contre un nœud de substitution (`tools/panel_mock.mjs`, `tools/panel_browser_test.mjs`).

`test_clock` n'imprime que `ok` et n'a pas de compteur ; chaque autre programme rapporte ses vérifications. Les vraies trames des tests sont dans `tests/pylontech_real.hpp`, `pylontech_us2000_real.hpp`, `pylontech_logs_real.hpp`, `ant_frames.hpp` et `battery_bench.hpp`.""",
      "build": "`tools/build_node.sh` construit l'image dans le conteneur ESP-IDF 5.5.5 et la version porte l'image, son SHA-256 et sa signature Ed25519, une par carte ; l'image est écrite par USB-C la première fois, puis mise à jour depuis le panneau.",
      "troubleshooting": r"""| Vous voyez | Parce que | Faites |
|---|---|---|
| Vous avez perdu le mot de passe ou le nœud ne rejoint plus le réseau | Un nœud en configuration sans adresse après 90 s ouvre son propre Wi-Fi `ARMOR-SETUP-xxxxxx` (ouvrez `http://192.168.4.1/`) | Pour recommencer, maintenez BOOT 8 secondes dans les 30 premières secondes après la mise sous tension (efface réglages et utilisateurs), ou utilisez *Réinitialisation d'usine* dans le panneau |
| Il faut une adresse fixe, ou une mauvaise a été saisie | DHCP ou adresse fixe (masque, passerelle, DNS) se choisit dans la page *Réseau* ou sur le premier écran, sur toutes les cartes ; cela s'applique au redémarrage, et une mauvaise adresse ne se corrige pas seule | Rejoignez le réseau Wi-Fi propre du nœud s'il est activé, ou attendez quelques minutes le réseau de secours `ARMOR-SETUP-xxxxxx` (le code d'installation sert de mot de passe ; rien n'est effacé), ouvrez `http://192.168.4.1/` et corrigez-la ; en dernier recours, maintenez BOOT (voir la ligne ci-dessus) |
| Une mise à jour depuis GitHub est refusée | La version n'a ni somme de contrôle ni signature, elles ne concordent pas (`e_no_checksum`, `e_no_signature`, `e_checksum_mismatch`, `e_bad_signature`), n'a pas d'image pour cette carte (`e_no_asset_for_board`) ou est d'un autre projet (`e_wrong_firmware`) | Le nœud n'a pas changé ; réessayez ou laissez un administrateur envoyer le fichier à la main |
| Une écriture vers une batterie est refusée avec un code | `serial_mismatch`, `not_pylontech`, `no_battery`, `unknown_model`, `not_idle`, `critical_alarm`, `busy`, `cooldown`, `locked`, `not_armed`, `bad_token`, `expired`, `disabled`, `image_missing`, `image_mismatch`... : le nœud refuse ce qui n'est pas exactement l'opération armée | Lisez le code du résultat, corrigez la cause et armez de nouveau l'opération (voir [docs/BATTERY_MAINTENANCE.md](docs/BATTERY_MAINTENANCE.md)) |
| Un port ne publie rien | Le port est désactivé, son type est `raw` (écoute seule), la vitesse ou les broches ne correspondent pas à l'équipement, ou l'équipement ne répond pas | Vérifiez les réglages du port et le câblage dans [docs/NODE_HARDWARE.md](docs/NODE_HARDWARE.md) ; le panneau montre le vidage brut d'un port pendant qu'il le regarde |""",
      "structure": structure("fr", "ARMOR-NODE-SOLAR"),
      "roadmap": r"""**Limites connues aujourd'hui**

* Les trames, sommes de contrôle et mesures Voltronic, Pylontech et ANT-BMS sont vérifiées contre les trames documentées et des échantillons enregistrés ; des batteries Pylontech et un onduleur ont été lus sur une carte.
* Le panneau web a été utilisé sur une carte, et il est aussi exercé dans un navigateur contre une simulation du nœud.
* Essayé sur une carte : lecture de batteries Pylontech et d'un onduleur PI30 de 5 kW en RS232, Wi-Fi, la carte ESP32-S3-ETH, MQTT, panneau web, la détection d'un port muet et une mise à jour par le réseau. La seule écriture essayée sur une batterie est la remise à zéro des compteurs.
* Le code de configuration, la connexion avec une limite de mots de passe erronés, le PIN Bluetooth et les mises à jour signées sont testés sur l'hôte ; il n'y a pas eu de revue indépendante.
* Les contrôles d'empreinte et de signature Ed25519 et la logique de retour arrière passent sur l'hôte ; une mise à jour par le réseau a été faite sur une carte.
* L'écriture sur les batteries Pylontech est désactivée par défaut ; sur une vraie batterie, seule la remise à zéro de ses compteurs a été essayée, le reste uniquement contre un simulateur.

**Ensuite**

* Essayer les autres dialectes d'onduleur, le lien Bluetooth de l'ANT-BMS (le câble est utilisé aujourd'hui), des bancs de trois ou quatre packs et les autres écritures vers une batterie.""",
    },
  },
  "it": {
    "tagline": "Nodo gateway solare: legge inverter e batterie da fino a dieci porte seriali (firmware ESP32-S3, il suo pannello web e la libreria dei protocolli)",
    "honest": "Il firmware si compila nel contenitore ESP-IDF 5.5.5, il suo nucleo (le impostazioni, lo scambio con ogni tipo di apparecchio, l'aritmetica dell'UART emulata, il canale Bluetooth, i controlli di versione e firma: 33.000+ controlli in 18 programmi di test) è provato su un computer con apparecchi sostitutivi, i messaggi che produce sono accettati da ARMOR-COMMON e il pannello è stato esercitato in un browser contro un nodo sostitutivo. **Su una scheda reale ha letto batterie Pylontech dalle sue porte e un inverter PI30 da 5 kW via RS232, ha servito Wi-Fi, MQTT e il pannello web, ha girato sulla scheda ESP32-S3-ETH ed è stato aggiornato via rete, e le batterie si vedono con tutte le celle in ARMOR-STUDIO e nell'app del telefono.** A parte l'azzeramento dei contatori di una batteria, ordinato dallo schermo solare, non è stato scritto nulla in nessuna batteria; il resto non è confermato su hardware. I frame ANT-BMS dei suoi test sono stati catturati da altre persone sulle loro unità: questo progetto non ne ha letto nessuno di persona.",
    "glance": [
      [
        "Ruolo",
        "Nodo di campo solare per ESP32-S3: inverter e batterie (famiglia: Field Nodes, padre: ARMOR-COMMON)",
      ],
      [
        "Tecnologia",
        "C++17, ESP-IDF 5.5.5, ESP32-S3",
      ],
      [
        "Test",
        "{{fact:ctest_cpp:ARMOR-NODE-SOLAR}} programmi host e {{fact:ctest_python:ARMOR-NODE-SOLAR}} verifiche Python (`ctest`)",
      ],
      [
        "Apparecchiature",
        "Inverter Voltronic / MPP Solar, batterie Pylontech, ANT-BMS; 10 porte seriali",
      ],
      [
        "Gira su",
        "ESP32-S3-WROOM-1 N16R8 o Waveshare ESP32-S3-ETH; test su host su qualsiasi computer",
      ],
      [
        "Su hardware reale",
        "Lettura di batterie Pylontech e di un inverter PI30 da 5 kW, Wi-Fi, la scheda ESP32-S3-ETH, MQTT, pannello web e un aggiornamento via rete. Scrittura nelle batterie: solo l'azzeramento dei contatori. Livello di prova: solo banco (una scheda sul banco dell'autore); non provato sul campo",
      ],
      [
        "Licenza",
        "GPL-3.0-or-later",
      ],
    ],
    "status": {
      "software": "Il firmware compila nel contenitore ESP-IDF 5.5.5 per entrambe le schede (Wi-Fi ed Ethernet).",
      "tests": "Superano 33.000+ controlli in {{fact:ctest_cpp:ARMOR-NODE-SOLAR}} programmi host (`ctest`): le impostazioni, lo scambio con ogni tipo di apparecchiatura, la UART emulata, il canale Bluetooth e i controlli di versione.",
      "protocols": "Trame, checksum e letture Voltronic, Pylontech e ANT-BMS sono verificati contro le trame documentate e campioni registrati; su una scheda sono stati letti batterie Pylontech e un inverter.",
      "ui": "Il pannello web è stato usato su una scheda ed è anche esercitato in un browser contro una simulazione del nodo.",
      "hardware": "Provato su una scheda: lettura di batterie Pylontech e di un inverter PI30 da 5 kW via RS232, Wi-Fi, la scheda ESP32-S3-ETH, MQTT, pannello web, il rilevamento di una porta muta e un aggiornamento via rete. L'unica scrittura provata su una batteria è l'azzeramento dei contatori.",
      "security": "Il codice di configurazione, l'accesso con limite di password errate, il PIN Bluetooth e gli aggiornamenti firmati sono testati sull'host; non c'è stata una revisione indipendente.",
      "updates": "I controlli di hash e firma Ed25519 e la logica di ripristino passano sull'host; su una scheda è stato fatto un aggiornamento via rete.",
      "writing": "La scrittura sulle batterie Pylontech è disattivata per impostazione predefinita; su una batteria reale è stato provato solo l\'azzeramento dei contatori, il resto solo contro un simulatore.",
      "integration": "I messaggi del nodo sono validati contro gli schemi condivisi e i vettori di conformità di ARMOR-COMMON. Il suo client MQTT viene provato contro un vero Mosquitto nei test, e MQTT è stato provato su una scheda.",
      "docs": "Otto lingue, la guida del firmware, le note di cablaggio e il registro delle modifiche sono aggiornati.",
    },
    "docs": [
      "[Firmware del nodo](docs/NODE_FIRMWARE.md): la scheda, le porte, il primo avvio e la lista di controllo del banco",
      "[Cablaggio](docs/NODE_HARDWARE.md), [protocolli](docs/PROTOCOLS.md) e [messaggi](docs/SOLAR_MESSAGES.md)",
      "[Manutenzione delle batterie](docs/BATTERY_MAINTENANCE.md) e il suo [piano di prove al banco](docs/BATTERY_BENCH_TEST_PLAN.md)",
      "[Menu di Studio](docs/STUDIO_MENUS.md), [prove al banco](docs/BENCH_TESTS.md), [tabella di compatibilità](docs/COMPATIBILITY.md), [codice di configurazione](docs/SETUP_CODE.md) e [provisioning Bluetooth](docs/BLE_PROVISIONING.md)",
    ],
    "contributing_first": "Prima di una pull request esegui `ctest --test-dir build/host` and `python -I tools/armor_ci_validate.py`: deve passare. Vedi [CONTRIBUTING.md](CONTRIBUTING.md) e il [codice di condotta](CODE_OF_CONDUCT.md).",
    "languages_extra": "",
    "body": {
      "overview": r"""* **Due schede, un solo firmware:** una ESP32-S3-WROOM-1 N16R8 via Wi-Fi (predefinita) e la Waveshare ESP32-S3-ETH sul suo cavo Ethernet (DHCP o indirizzo fisso; tiene la propria rete Wi-Fi per raggiungerla da un telefono). L'immagine si sceglie in compilazione (`tools/build_node.sh generic s3-wifi` o `generic s3-eth`); la tabella dei pin, i pin predefiniti delle porte e l'accesso seguono la scheda, e un'immagine vale solo per la sua scheda. Entrambe compilano e sono testate sul computer; quella Wi-Fi ha girato su una scheda, quella Ethernet non è stata provata.
* **Il firmware del nodo** (ESP32-S3-WROOM-1 N16R8 via Wi-Fi, o Waveshare ESP32-S3-ETH via cavo): dieci porte seriali, tre UART hardware e sette emulate (fino a 19200 baud), ognuna indipendente e ognuna legge un inverter, una batteria o un monitor grezzo, così un nodo può leggere solo inverter, solo batterie o un misto.
* **Il pannello web del nodo,** lo stesso dei nodi radar: configurazione con un codice mostrato sulla console USB, accesso e utenti, Wi-Fi (stazione e punto di accesso), broker, aggiornamento via radio con ripristino, registro, HTTPS, e le pagine delle porte (con ciò che ognuna sente, per protocolli non ancora decodificati) e delle letture, in otto lingue.
* **Pagina delle letture del pannello:** l'intero sistema sommato, una sezione per porta e una scheda per batteria con le sue 15 o 16 celle come barre colorate in base alla tensione, stato di carica, corrente, temperature, salute e un lampeggio morbido in caso di allarme. Le letture sono richieste porta per porta e i dati delle porte stanno nella memoria esterna, così quattro pacchi di batterie lasciano libera la memoria interna (verificato solo sull'host).
* **Inverter Voltronic / MPP Solar** (Axpert, PIP, InfiniSolar e cloni), RS232 a 2400 baud: i frame e il loro CRC, e le letture `QPIGS` (rete, uscita, batteria, FV, bit di stato), `QMOD` (modo), `QPIWS` (avvisi e guasti per nome) e `QPIRI` (valori nominali). Si possono costruire solo comandi di lettura: un'impostazione cambia come viene alimentata la casa. Tre dialetti, scelti sulla porta o trovati da essa (*auto*): PI30, REVO (un altro `QPIGS`, risposte con checksum) e PI18 (`^P005GS`: InfiniSolar V, LV5048, SunGoldPower), sola lettura.
* **Altri protocolli, un solo catalogo:** inverter e regolatori Modbus (EASun SMG II, SRNE), schede batteria DALY, JBD e JK, Victron VE.Direct e le varianti PI41 e PI34 della famiglia Voltronic, ognuno con il proprio tipo di porta ([protocolli](docs/PROTOCOLS.md)). Scritti dai documenti pubblici e provati solo su un computer. Un inverter che non risponde mai al modo o agli avvisi viene comunque letto, e la vista grezza di una porta mostra ciò che è stato inviato e l'ultimo errore. Una porta Modbus può anche leggere un regolatore di carica da una tabella di registri («SRNE MPPT (register table)», spenta per difetto; non provata su un regolatore).
* **Batterie su Modbus RTU, Seplos e Growatt:** batterie PACE, DALY, JK e Seplos V3 (solo funzioni 03 e 04, registri da documenti pubblici), telemetria Seplos 2.0 e inverter Growatt (registri di ingresso). Il nodo li legge soltanto; nessuno di questi apparecchi è stato collegato (solo simulatore).
* **Sondare una porta muta:** una diagnosi avviata dal pannello che prova velocità, formati e polarità con sole domande di lettura (mai un ordine di scrittura), conserva ogni byte inviato e ricevuto e distingue un'eco da una risposta e dal silenzio. Il rilevamento di una porta muta è stato provato su una scheda.
* **Dyness B4850 / Turbo Energy nella sua modalità Growatt (sola lettura):** una batteria con gli interruttori DIP sulla modalità "Growatt SPF over RS485" ignora ogni domanda Pylontech, quindi il nodo ha un driver proprio, `growatt-bms` (una variante della porta Pylontech: 9600 baud 8N1, indirizzi da 1 a 16, solo la funzione `0x03` di Modbus RTU; la funzione `0x10` non viene mai costruita). Legge i registri da `0x0010` a `0x001F` e, se la batteria risponde, da `0x0020` a `0x002F`: stato di carica, tensione, corrente, temperatura, limiti di carica e scarica, capacità, cicli, stato di salute, stato, parole di errore, avviso ed errore esteso per nome e gli estremi delle celle, inviati al server, a Studio e allo schermo nello stesso messaggio di batteria delle altre batterie Pylontech. Il pannello la offre come "Dyness B4850 / Turbo Energy (RS485, modalità Growatt)" nell'elenco delle marche e nel profilo RS-485 (indirizzo 1, 9600 baud), e la sonda della porta pone anche le domande del BMS Growatt (slave da 0 a 16, a 9600 e 19200 baud). L'unità della corrente massima di carica, il segno della corrente e i bit dello stato di salute sono letture del documento pubblico, che non le chiarisce. Provato solo con il simulatore, non su una batteria: la prova su una batteria vera resta da fare al banco.
* **Il silenzio totale dice prima di scambiare A e B:** quando non torna nemmeno un byte in nessuna combinazione (e senza errore di trama), la sonda non distingue una linea RS-485 con A e B scambiati da una morta, quindi il suo verdetto ("Questo è cablaggio, non un protocollo") elenca le verifiche in quest'ordine: scambiare A e B (la causa più frequente), i pin RJ45 della batteria (Pylontech e Dyness: pin 1 = 485A, pin 2 = GND, pin 3 = 485B, come nel manuale del costruttore), gli interruttori DIP dell'indirizzo, che il cavo sia sulla porta RS-485 della batteria (non su CAN né sulla porta di collegamento), una sola batteria all'inizio e un riavvio della batteria dopo ogni modifica. Lo stesso testo è nel registro della sonda del firmware, nel pannello (otto lingue) e in [docs/NODE_FIRMWARE.md](docs/NODE_FIRMWARE.md); nessun protocollo cambia. Provato su computer, non su una scheda.
* **Una porta illeggibile dice perché:** la pagina *Porte* indica se arrivano solo zeri, se torna la domanda del nodo, se i byte sono illeggibili (velocità, livello o polarità), se un altro apparecchio scrive testo leggibile o se non arriva mai una trama intera, con velocità, pin, polarità, numero di byte e gli ultimi; la console di una batteria Pylontech slave è indicata come tale, e un modulo che non risponde alla sua scheda è segnato nella pagina *Letture*. Provato su computer; non su una scheda.
* **Una richiesta web che non finisce viene segnalata:** dopo 20 secondi sulla stessa richiesta il registro la nomina, con la memoria interna in quel momento, e il rapporto di salute la porta al server anche se il pannello non risponde; una richiesta di 5 secondi o più è un avviso. Provato su computer, non su una scheda.
* **Soglie della batteria e carica del sistema:** le soglie di cella, di differenza tra celle e di temperatura sono impostazioni del nodo (predefiniti 2,80 / 3,00 / 3,55 / 3,65 V, 50 / 100 mV, 0 / 50 °C), e lo stato di carica dell'intero sistema è pesato per capacità, senza valore quando un pacco non dice la propria.
* **Batterie Pylontech** (US2000, US3000, US5000): la tabella `pwr` della console (tensione, corrente, temperature e stato di carica di ogni modulo), `bat <n>` (tensione e temperatura di ogni cella) e `info <n>` (modello, capacità residua e totale, cicli), riassunte come un unico pacco con capacità ed energia totali, e il frame RS485 con i suoi due controlli. I formati sono scritti a memoria dalla console pubblica e possono variare tra i firmware. Le colonne si trovano dai nomi dell'intestazione (anche il formato della US5000 V2.3 con le colonne Id, MosTempr e SysAlarm.St), la carica residua e il bilanciamento vengono da `bat`, e modello, capacità nominale e cicli da `info` e `stat`, richiesti una volta e conservati mezz'ora. Con la porta impostata su «RS485 frames» (spenta per difetto), i valori analogici di tutta la pila e i limiti di carica del master si leggono via RS485, in sola lettura; non provato su batteria né scheda.
* **Cosa dice di sé un modulo Pylontech:** il suo modello e le versioni della sua scheda e del suo software, le sue celle e la corrente che ammette, i contatori della sua vita (`stat`), la salute di ogni cella (`soh`, con quella anomala segnata) e la voce più recente del suo registro eventi, con i nomi delle protezioni come li stampa la console. La console si limita a leggere, e un amministratore può scaricare come file di testo ciò che una porta ha sentito.
* **I messaggi del nodo** (`armor/solar/<nodo>/<dispositivo>/state`, uno per inverter o pacco di batterie), definiti in ARMOR-COMMON con schemi e vettori di conformità; ciò che producono le porte è verificato contro di essi.
* **Batterie ANT-BMS** (le schede nere dei pacchi autocostruiti, da 7S a 32S), UART a 3,3 V a 19200 baud: entrambi i protocolli del suo firmware (il nodo chiede nell'uno e poi nell'altro e resta con quello che risponde), con celle, temperature, stato di carica, corrente, capacità e stati dei MOSFET e del bilanciatore, verificati su frame catturati su quattro modelli reali. Solo lettura: i suoi comandi di scrittura possono scollegare una batteria sotto carico. Un pulsante della pagina delle porte legge anche modello, versione e le 56 impostazioni di protezione e bilanciamento del BMS (protocollo nuovo), in sola lettura.
* **Configurazione dal telefono via Bluetooth,** lo stesso canale del nodo radar: l'app ARMOR trova il nodo come `ARMOR-XXXXXX` e ne imposta nome, Wi-Fi, indirizzo, broker e modo Bluetooth con gli utenti e il codice di messa in servizio del pannello ([il protocollo](docs/BLE_PROVISIONING.md)). Ascolta solo finché il nodo non ha utenti, salvo diversa impostazione. La parte radio non ha mai girato su una scheda.
* **La scheda base con multiplexer (il profilo *mux*):** tre UART hardware, ciascuna dietro un 74HC4052, servono fino a otto porte in gruppi da 4, 2 e 2 che si alternano sulla loro linea, ogni porta con la propria velocità e polarità, e un LED per porta tramite un 74HC595; le celle di una pila Pylontech alta si possono leggere a rotazione. Per un inverter nel dialetto standard, il **secondo ingresso fotovoltaico** (`QPIGS2`) e le **unità di un sistema in parallelo** (`QPGS`) sono letture facoltative. Nulla di tutto ciò ha mai girato su una scheda.
* **Aggiornamenti via etere firmati:** il nodo installa da GitHub solo un'immagine il cui SHA-256 coincide e che porta una firma Ed25519 valida del responsabile (la chiave pubblica è nel firmware, quella privata non lascia mai il responsabile); un file caricato a mano da un amministratore nel pannello resta accettato. Le pagine e i messaggi del pannello sono in otto lingue.
* **Abbinamento Bluetooth con PIN:** il PIN a sei cifre deriva dal codice di configurazione, è stampato sulla console USB e mostrato a un amministratore nel pannello; il telefono deve inserirlo prima di poter scrivere le impostazioni del nodo.
* **Non ancora:** il collegamento Bluetooth dell'ANT-BMS (il nodo usa il cavo, il più stabile dei due) e scritture su una vera batteria diverse dall'azzeramento dei contatori.
* **Solo la casa può usare il pannello:** il pannello risponde per impostazione predefinita alla rete privata (o alle reti indicate dal proprietario, come una VPN), rifiuta un elenco che escluderebbe chi lo salva, conta le password errate per persona e per indirizzo e funziona dietro il proxy del server per essere raggiunto da fuori casa senza pubblicare il nodo.
* **Sconosciuto non è nessuno:** un inverter REVO non ha una richiesta degli avvisi, quindi il suo messaggio porta `warnings_known: false` e Studio mostra gli avvisi come sconosciuti invece di "nessuno".
* **Collegamento cifrato facoltativo con il broker (TLS):** disattivato per impostazione predefinita, quindi il nodo parla MQTT non cifrato come prima. Un interruttore e una casella per il certificato dell'autorità propria dell'installazione (PEM, al massimo 2 KB) nella pagina Broker lo fanno collegare con `mqtts://`, fidarsi solo di quell'autorità e verificare che il certificato del broker sia stato fatto per l'indirizzo raggiunto; ciò che non è un solo certificato PEM viene rifiutato. Coperto da test sul computer; l'handshake non è ancora stato eseguito su una scheda.
* **Rapporto di salute:** circa una volta al minuto il nodo pubblica da quanto è acceso e perché si è riavviato l'ultima volta, la memoria libera, il collegamento e il segnale Wi-Fi, quante volte si è connesso al broker e l'ultimo errore registrato (`armor/health/<nodo>`, il contratto `node_health` di ARMOR-COMMON). Il codice che lo costruisce è condiviso da tutti i nodi e testato su un computer; non è mai girato su una scheda.
* **Scrittura sulle batterie Pylontech (disattivata di default):** solo operazioni tipizzate - orologio, contatori e registri, riavvio, capacità, il ripristino del livello di carica, limiti e protezioni, uscite, numero di serie, memoria esterna e una console esperto con lista di blocco - in due passi (prepara, poi esegui con un token monouso), leggendo la batteria prima e dopo, con la password di servizio conservata solo nel nodo e una console simulata per i test. Non provato su una batteria reale: vedi il [piano di prove al banco](docs/BATTERY_BENCH_TEST_PLAN.md).
* **Controllo dal server:** Studio può riavviare il nodo in modo pulito, metterlo in pausa fino a un'ora (riprende da solo), mettere il suo lavoro in standby (senza fine, conservato ai riavvii, il nodo resta connesso e continua a rispondere), farlo mostrare, chiedere un'istantanea diagnostica e segnarlo in manutenzione (`armor/control/<nodo>/...`, il contratto `node_control` di ARMOR-COMMON). Ogni ordine è in due passi con un token monouso legato a quell'operazione, solo il server può scriverli sul broker e non esistono ripristino di fabbrica, cancellazione né sonno profondo. Finché il nodo è in pausa o in standby non scrive su nessuna batteria (un'operazione in corso si può ancora annullare) e continua a leggere inverter e batterie. Il codice è condiviso da tutti i nodi e provato su un computer; non ha ancora girato su una scheda.
* **I valori assurdi sono nominati, non nascosti:** quando un inverter invia un numero impossibile, il nodo lo trattiene al limite del contratto e lo nomina in `clamped`, così il server lo mostra come non reale; e il dump grezzo di una porta viene prodotto solo mentre il pannello lo sta guardando.
* **Diagnostica senza cavo:** dopo un avvio non pulito (un blocco, un watchdog, un calo di alimentazione, un'allocazione fallita) il rapporto di salute ne indica la causa per dieci minuti; un arresto anomalo lascia il suo core dump da vedere, scaricare o cancellare dal pannello; le impostazioni salvate vengono copiate prima di ogni installazione del firmware e recuperate se un aggiornamento le danneggia; e un amministratore può chiedere al nodo, tramite il server, un pacchetto di diagnostica o il suo registro con un token monouso.
* **Sigillatura facoltativa dei segreti salvati:** disattivata per impostazione predefinita (`security.seal_secrets`, o `nodes.nvs_encryption` del server). Attiva, le password, i token, le chiavi, i PIN e gli hash delle password che il nodo salva restano sigillati con ChaCha20-Poly1305 e tutto il resto resta leggibile; attivarla o disattivarla li riscrive senza perdere nulla, anche se il nodo si ferma a metà. Nessun eFuse viene bruciato e la flash non è cifrata: la chiave si trova in una partizione dello stesso chip, quindi **non** protegge da chi ha la scheda, e un nodo installato prima di quella partizione mantiene i suoi segreti com'erano finché non viene flashato con la nuova tabella delle partizioni.""",
      "role": r"""ARMOR-NODE-SOLAR è il gateway fra gli apparecchi solari della casa e la famiglia. Legge inverter e batterie attraverso fino a dieci porte seriali e pubblica ciò che legge per [ARMOR-SERVER](https://github.com/JuanenRac/ARMOR-SERVER), che conserva lo storico, i totali e gli allarmi; i menu *Inverter* e *Batterie* di [ARMOR-STUDIO](https://github.com/JuanenRac/ARMOR-STUDIO) e la schermata Solare di [ARMOR-ANDROID-CONTROL](https://github.com/JuanenRac/ARMOR-ANDROID-CONTROL) lo mostrano. Si limita a leggere: non scrive mai un'impostazione in nessun apparecchio.

| Nome | Come | A cosa serve |
|---|---|---|
| ARMOR-SERVER | MQTT `armor/solar/<node>/<device>/state` | Riceve un messaggio per inverter o pila di batterie; ordina la manutenzione di una batteria |
| ARMOR-STUDIO | menu, collegamento al pannello | Mostra inverter e batterie e apre il pannello del nodo |
| ARMOR-ANDROID-CONTROL | Bluetooth | Configura il nodo sul campo e mostra le schermate dell'energia |
| ARMOR-COMMON | contratto solare | I messaggi sono verificati con i suoi schemi; il firmware comune è copiato da lì |""",
      "architecture": r"""<p align="center">
  <img src="images/architecture.svg" alt="Architettura di ARMOR-NODE-SOLAR: chi lo chiama, cosa contiene e da cosa dipende" width="100%">
</p>""",
      "security": r"""| Minaccia | Difesa |
|---|---|
| Password in chiaro o compilate | PBKDF2-HMAC-SHA256 con 10 000 round; nessuna password nel firmware (un nodo senza utenti entra in configurazione); al massimo 4 utenti (admin o visualizzatore) e da 8 a 64 caratteri; al massimo 6 sessioni, 30 minuti di inattività |
| Prendere un nodo appena programmato | La configurazione richiede un codice di avvio: quello della build (`CONFIG_ARMOR_SETUP_CODE`) o uno casuale tenuto in flash e mostrato sulla console USB; con un segreto di flotta è `HMAC-SHA256(segreto, MAC)`; è anche la chiave del Wi-Fi di configurazione (WPA2, mai in bridge) |
| Il pannello raggiunto da Internet | Risponde di default alle reti private di una casa (10/8, 172.16/12, 192.168/16, 169.254/16, 127/8 e 100.64/10 dove vivono alcune VPN); l'impostazione `web.admin_sources` elenca altri indirizzi e reti IPv4 (8 voci, 120 caratteri); tutto il resto è rifiutato tranne l'identità pubblica `GET /api/v1/session`; una lista che escluderebbe chi la salva è rifiutata |
| Il pannello in chiaro su HTTP | HTTPS sulla 443 con un certificato che il nodo crea da sé (autofirmato, in flash, impronta SHA-256 visibile per confrontarla); il pannello può essere http, https o entrambi; il cookie di sessione è sempre HttpOnly e SameSite=Strict (e Secure su TLS) |
| Un firmware falso da GitHub | Un'immagine si installa solo con uno SHA-256 coincidente e una firma Ed25519 valida fatta con la chiave del manutentore (`no_checksum`, `no_signature`, `bad_signature`, `checksum_mismatch`, `wrong_firmware`, `not_newer`, `version_mismatch` la rifiutano); un caricamento manuale da un amministratore non è verificato: un limite esplicito |
| Dirottamento della configurazione Bluetooth | Un PIN a 6 cifre derivato dal codice di configurazione, visibile sulla console USB e a un amministratore; il telefono deve digitarlo prima di scrivere le impostazioni; la finestra dura `CONFIG_ARMOR_BLE_SETUP_MINUTES` (10 di default, da 1 a 120) |
| Un ordine remoto che fa danni | Due passi con un token monouso legato a quell'operazione; solo il server può scrivere quei topic nel broker; una pausa dura al massimo un'ora; non ci sono ripristino di fabbrica, cancellazione né sonno profondo da ordine remoto |
| Segreti memorizzati letti da chi ha la scheda | Opzionale (spento di default, interruttore `security.seal_secrets` o `nodes.nvs_encryption` del server): ChaCha20-Poly1305 per password, token, chiavi, PIN e hash. Non cifra la flash né brucia un eFuse: la chiave è in una partizione dello stesso chip, quindi non protegge da chi ha la scheda |
| Il collegamento al broker in chiaro | TLS opzionale (`mqtts://`) con l'autorità propria del proprietario (PEM fino a 2 KB) e verifica del nome; spento di default. L'handshake è girato solo nei test su host, non su una scheda |
| Una batteria scritta per errore o da un attaccante | Tre serrature: l'impostazione del nodo `battery.write_enabled` (amministratori) con la password di servizio della batteria, `ARMOR_BATTERY_WRITE=1` del server, e la lista di accesso del broker per `armor/solar/<nodo>/maintenance/command` e `.../result` |
| Un ordine di scrittura ripetuto o rubato | Due passi (armare, poi eseguire con un token monouso), finestra di armamento di 120 s, 30 s di raffreddamento tra scritture su una porta, 3 errori in 10 minuti la bloccano per 5; il numero di serie della batteria si digita di nuovo, la batteria deve essere a riposo e senza allarme critico, e l'immagine del firmware è tenuta 30 minuti e verificata |
| Scrivere su un inverter o un ANT-BMS | I comandi di scrittura di un inverter (un'impostazione cambia come è alimentata la casa) e di un ANT-BMS (può scollegare una batteria sotto carico) non si possono nemmeno costruire |
| Numeri assurdi mostrati come reali | Un valore impossibile viene trattenuto al limite del contratto e nominato in `clamped`, così il server lo mostra come non reale; un inverter REVO non ha una richiesta di avvisi, quindi il suo messaggio dice `warnings_known: false` invece di affermare che non ci sono avvisi |

Un inverter PI30 da 5 kW e batterie Pylontech sono stati letti su una scheda, gli altri dialetti di inverter no; i formati sono scritti da documenti pubblici e a memoria, e i frame ANT-BMS dei test sono stati catturati da altre persone. Leggi [docs/BATTERY_MAINTENANCE.md](docs/BATTERY_MAINTENANCE.md) e [SECURITY.md](SECURITY.md).""",
      "interfaces": r"""| Parte | Cosa imposta |
|---|---|
| MQTT | `armor/solar/<nodo>/<dispositivo>/state` (un messaggio per inverter o pila di batterie, tipo `inverter` o `battery` del contratto di ARMOR-COMMON), `armor/solar/<nodo>/maintenance/{command,result}`, `armor/health/<nodo>` (last will), `armor/control/<id>/{command,result,maintenance}` e `armor/control/all/command` |
| Porte | 10 porte seriali (3 UART hardware e 7 emulate, fino a 19200 baud se emulate); per porta un tipo: `voltronic` (2400 baud, ogni 5 s), `pylontech` (115200, ogni 10 s), `ant` (19200, ogni 5 s) o `raw` (9600, solo ascolto, non pubblica nulla); dialetti dell'inverter `auto`, `pi30`, `revo`, `pi18`; il profilo mux ha 3 gruppi di porte |
| Richieste | Voltronic: `QPIGS`, `QMOD`, `QPIWS`, `QPIRI` (e `QPIGS2`, `QPGS` su un inverter standard con il mux); console Pylontech: `pwr`, `bat <n>`, `info <n>`, `stat`, `soh`, registro eventi, fino a 16 moduli richiesti cella per cella |
| Pannello | I percorsi della famiglia (`tests/check_routes.py` verifica che ogni percorso chiamato dal pannello esista) più le pagine di porte e letture; 52 codici di errore con testo in otto lingue (891 righe in `panel/text.js`); i menu di Studio sono in [docs/STUDIO_MENUS.md](docs/STUDIO_MENUS.md) |

**Fin dove è provato ogni protocollo** (la tabella dei protocolli di ARMOR-COMMON; solo il primo livello vale come letto su un apparecchio reale):

| Prova | Protocolli |
|---|---|
| Letto su un apparecchio reale da questo progetto | `pylontech-console` |
| Decodifica una cattura di un apparecchio reale pubblicata da altri; questo progetto non lo ha collegato | `pylontech-rs485`, `ant-bms`, `seplos-rs485` |
| Scritto da documenti pubblici, provato solo con trame di prova | `pi30`, `pi00`, `pi17`, `pi30-revo`, `pi18`, `pi41`, `pi34`, `modbus-smg2`, `modbus-srne-hybrid`, `modbus-srne-mppt`, `modbus-srne-mppt-table`, `vedirect-mppt`, `vedirect-inverter`, `vedirect-monitor`, `vedirect-monitor-hex`, `pylontech-rs485-system`, `daly-uart`, `jbd`, `jk-rs485`, `modbus-growatt`, `growatt-bms`, `pace-rs485` , `pace-modbus`, `daly-modbus`, `jk-modbus`, `seplos-v3` |""",
      "configuration": r"""| Variabile | Predefinito | Cosa imposta |
|---|---|---|
| `enabled`, `kind`, `name`, `baud`, `rx`, `tx`, `de`, `poll_s`, `modules`, `dialect` | - | Le impostazioni di ogni porta: attiva o no, il tipo, il nome del dispositivo nel topic, la velocità (0 = quella del tipo), i pin (e il pin DE/RE di un RS485), il periodo di interrogazione (0 = quello del tipo), il numero di moduli e il dialetto dell'inverter; al massimo 3 reti di riserva e 2 broker di riserva |
| `battery.write_enabled` | off | La serratura del nodo per scrivere su una batteria Pylontech (amministratori, con la password di servizio della batteria, che non lascia mai il nodo) |
| `CONFIG_ARMOR_BOARD_S3_WIFI` / `_S3_ETH` | wifi | La scheda: ESP32-S3-WROOM-1 N16R8 via Wi-Fi (predefinita) o la Waveshare ESP32-S3-ETH |
| `CONFIG_ARMOR_NODE_ID`, `_SETUP_CODE`, `_FLEET_SECRET`, `_MQTT_*`, `_HEARTBEAT_S`, `_BLE_SETUP_MINUTES`, `_BOOT_FACTORY_RESET` | - | Le impostazioni che tutti i nodi condividono: il nome (vuoto dà `armor-` e gli ultimi byte del MAC), il codice di configurazione (vuoto: casuale), il segreto di flotta (16+ caratteri, mai nel repository), le prime impostazioni del broker, il battito (da 2 a 300 s), i minuti di configurazione Bluetooth (da 1 a 120) e il ripristino con BOOT (8 s nei primi 30 s) |
| `system.login_limit_per_minute` | 30 (0-120) | Password errate al minuto prima che il pannello blocchi l'accesso a tutti (0 = nessun limite globale); si legge e si cambia da Studio (un pulsante su ogni nodo) o con `POST /api/v1/admin/nodes/settings`, dove l'accesso al pannello è usato una volta e mai conservato |
| `system.gateway_rescue` | on | Con indirizzo fisso e nessuna risposta in rete, aprire la rete Wi-Fi di soccorso dopo `system.gateway_rescue_after_s` secondi (300, da 120 a 3600) per poter correggere l'indirizzo; si chiude quando il gateway torna a rispondere |
| `security.ota_check_board` | on | Rifiutare un firmware caricato costruito per l'altra scheda (Wi-Fi o Ethernet); l'immagine porta una marca della sua scheda che il nodo legge mentre arriva |
| `security.ota_require_board_mark` | on | Rifiutare anche un'immagine senza marca della scheda (un firmware vecchio); disattivare per tornare a una versione fatta prima delle marche |""",
      "quickstart": r"""**Requisiti:** un compilatore C++17 per i test su host; il container ESP-IDF 5.5.5 per costruire l'immagine; una ESP32-S3-WROOM-1 N16R8 o una Waveshare ESP32-S3-ETH.

```bash
cmake -S tests -B build/host && cmake --build build/host && ctest --test-dir build/host   # host tests, -Werror
build/host/emit_poller_samples | python tests/check_samples.py   # what the ports make is accepted by ARMOR-COMMON
tools/build_node.sh generic                       # the image for the N16R8 board in the ESP-IDF container: dist/generic-s3-wifi.bin
tools/build_node.sh generic s3-eth               # the same firmware for the Waveshare ESP32-S3-ETH (Ethernet): dist/generic-s3-eth.bin
node tools/panel_mock.mjs --user admin:adminpass123   # the panel without a board
```

Vedi la [guida al firmware](docs/NODE_FIRMWARE.md) (la scheda, le porte, il primo avvio e l'elenco delle prove da banco) e le [note di cablaggio](docs/NODE_HARDWARE.md).""",
      "testing": r"""```bash
cmake -S tests -B build/host && cmake --build build/host && ctest --test-dir build/host
python -I tools/armor_ci_validate.py
```

{{fact:ctest_cpp:ARMOR-NODE-SOLAR}} programmi di test su host e {{fact:ctest_python:ARMOR-NODE-SOLAR}} verifiche Python girano con `ctest`, compilati con `-Werror`.

Verifiche Python: i testi del pannello in otto lingue, i task, i percorsi di salvataggio, la sessione Bluetooth sotto il suo lock e i percorsi chiamati dal pannello (e, in alcuni nodi, i codici HTTP o i glifi dei caratteri)

I test su host richiedono un qualsiasi compilatore C++17 (Linux, WSL, MSYS2); il pannello web è anche provato in un browser reale contro un nodo sostitutivo (`tools/panel_mock.mjs`, `tools/panel_browser_test.mjs`).

`test_clock` stampa solo `ok` e non ha un contatore; ogni altro programma riporta le sue verifiche. I frame reali dei test sono in `tests/pylontech_real.hpp`, `pylontech_us2000_real.hpp`, `pylontech_logs_real.hpp`, `ant_frames.hpp` e `battery_bench.hpp`.""",
      "build": "`tools/build_node.sh` costruisce l'immagine nel container ESP-IDF 5.5.5 e la versione porta l'immagine, il suo SHA-256 e la sua firma Ed25519, una per scheda; l'immagine si scrive via USB-C la prima volta e poi si aggiorna dal pannello.",
      "troubleshooting": r"""| Vedi | Perché | Fai |
|---|---|---|
| Hai perso la password o il nodo non entra più in rete | Un nodo in configurazione senza indirizzo dopo 90 s apre un proprio Wi-Fi `ARMOR-SETUP-xxxxxx` (apri `http://192.168.4.1/`) | Per ricominciare tieni premuto BOOT per 8 secondi nei primi 30 secondi dopo l'accensione (cancella impostazioni e utenti), o usa *Ripristino di fabbrica* nel pannello |
| Serve un indirizzo fisso, o ne è stato inserito uno sbagliato | DHCP o indirizzo fisso (maschera, gateway, DNS) si sceglie nella pagina *Rete* o nella prima schermata, su tutte le schede; si applica al riavvio, e un indirizzo sbagliato non si corregge da solo | Collegati alla rete Wi-Fi propria del nodo se è accesa, oppure attendi alcuni minuti la rete di soccorso `ARMOR-SETUP-xxxxxx` (la password è il codice di configurazione; non si cancella nulla), apri `http://192.168.4.1/` e correggilo; come ultima risorsa tieni premuto BOOT (vedi la riga sopra) |
| Un aggiornamento da GitHub è rifiutato | La versione non ha checksum o firma, non corrispondono (`e_no_checksum`, `e_no_signature`, `e_checksum_mismatch`, `e_bad_signature`), non ha un'immagine per questa scheda (`e_no_asset_for_board`) o è di un altro progetto (`e_wrong_firmware`) | Il nodo non è cambiato; riprova o lascia che un amministratore carichi il file a mano |
| Una scrittura su una batteria è rifiutata con un codice | `serial_mismatch`, `not_pylontech`, `no_battery`, `unknown_model`, `not_idle`, `critical_alarm`, `busy`, `cooldown`, `locked`, `not_armed`, `bad_token`, `expired`, `disabled`, `image_missing`, `image_mismatch`...: il nodo rifiuta ciò che non è esattamente l'operazione armata | Leggi il codice nel risultato, correggi la causa e arma di nuovo l'operazione (vedi [docs/BATTERY_MAINTENANCE.md](docs/BATTERY_MAINTENANCE.md)) |
| Una porta non pubblica nulla | La porta è spenta, il suo tipo è `raw` (solo ascolto), la velocità o i pin non corrispondono all'apparecchio, o l'apparecchio non risponde | Controlla le impostazioni della porta e il cablaggio in [docs/NODE_HARDWARE.md](docs/NODE_HARDWARE.md); il pannello mostra il dump grezzo di una porta mentre la guarda |""",
      "structure": structure("it", "ARMOR-NODE-SOLAR"),
      "roadmap": r"""**Limiti noti oggi**

* Trame, checksum e letture Voltronic, Pylontech e ANT-BMS sono verificati contro le trame documentate e campioni registrati; su una scheda sono stati letti batterie Pylontech e un inverter.
* Il pannello web è stato usato su una scheda ed è anche esercitato in un browser contro una simulazione del nodo.
* Provato su una scheda: lettura di batterie Pylontech e di un inverter PI30 da 5 kW via RS232, Wi-Fi, la scheda ESP32-S3-ETH, MQTT, pannello web, il rilevamento di una porta muta e un aggiornamento via rete. L'unica scrittura provata su una batteria è l'azzeramento dei contatori.
* Il codice di configurazione, l'accesso con limite di password errate, il PIN Bluetooth e gli aggiornamenti firmati sono testati sull'host; non c'è stata una revisione indipendente.
* I controlli di hash e firma Ed25519 e la logica di ripristino passano sull'host; su una scheda è stato fatto un aggiornamento via rete.
* La scrittura sulle batterie Pylontech è disattivata per impostazione predefinita; su una batteria reale è stato provato solo l\'azzeramento dei contatori, il resto solo contro un simulatore.

**Prossimi passi**

* Provare gli altri dialetti di inverter, il collegamento Bluetooth dell'ANT-BMS (oggi si usa il cavo), banchi di tre o quattro pacchi e le altre scritture su una batteria.""",
    },
  },
  "ja": {
    "tagline": "太陽光ゲートウェイノード：最大 10 個のシリアルポートでインバーターとバッテリーを読み取る（ESP32-S3 ファームウェア、その Web パネル、プロトコルライブラリ）",
    "honest": "ファームウェアは ESP-IDF 5.5.5 コンテナーでビルドでき、そのコア（設定、各種機器とのやり取り、エミュレートした UART の計算、Bluetooth チャネル、バージョンと署名の検査：{{fact:ctest_cpp:ARMOR-NODE-SOLAR}} のテストプログラムで 33,000+ 項目）は代替機器を使ってコンピューター上でテストされ、生成するメッセージは ARMOR-COMMON に受け付けられ、パネルは代替ノードに対してブラウザーで動かしました。****実際の基板で、ポート経由の Pylontech バッテリーと 5 kW の PI30 インバーター（RS232）の読み取り、Wi-Fi、MQTT、Web パネル、ESP32-S3-ETH 基板での動作、ネットワーク経由の更新を行っており、バッテリーは ARMOR-STUDIO とスマホアプリで全セルを表示できます。**太陽光画面から指示するバッテリーのカウンターのリセット以外、バッテリーへの書き込みは行っていません。それ以外は実機で未確認です。インバーターの形式を含むその他の部分は、実機では確認していません。テスト内の ANT-BMS フレームは他の人が自分の機器で取得したもので、このプロジェクト自身はまだ 1 つも読み取っていません。",
    "glance": [
      [
        "役割",
        "ESP32-S3 用ソーラーフィールドノード：インバーターとバッテリー（ファミリー：Field Nodes、親：ARMOR-COMMON）",
      ],
      [
        "技術",
        "C++17, ESP-IDF 5.5.5, ESP32-S3",
      ],
      [
        "テスト",
        "ホスト用プログラム {{fact:ctest_cpp:ARMOR-NODE-SOLAR}} 本と Python 検査 {{fact:ctest_python:ARMOR-NODE-SOLAR}} 個（`ctest`）",
      ],
      [
        "機器",
        "Voltronic / MPP Solar インバーター、Pylontech バッテリー、ANT-BMS、シリアルポート 10 本",
      ],
      [
        "動作環境",
        "ESP32-S3-WROOM-1 N16R8 または Waveshare ESP32-S3-ETH、ホストテストは任意のコンピューター",
      ],
      [
        "実機での確認",
        "Pylontech バッテリーと 5 kW の PI30 インバーターの読み取り、Wi-Fi、ESP32-S3-ETH 基板、MQTT、Web パネル、ネットワーク経由の更新。バッテリーへの書き込みはカウンターのリセットのみ。証拠レベル：ベンチのみ（作者の手元の基板）。現場では未実証",
      ],
      [
        "ライセンス",
        "GPL-3.0-or-later",
      ],
    ],
    "status": {
      "software": "ファームウェアは ESP-IDF 5.5.5 コンテナで両方のボード（Wi-Fi とイーサネット）向けにビルドできます。",
      "tests": "{{fact:ctest_cpp:ARMOR-NODE-SOLAR}} のホストプログラムで 33,000+ 件のチェックが通ります（`ctest`）：設定、各種機器とのやり取り、エミュレートした UART、Bluetooth チャネル、バージョン確認。",
      "protocols": "Voltronic、Pylontech、ANT-BMS のフレーム、チェックサム、測定値は、文書化されたフレームと記録サンプルで確認しています。基板上で Pylontech バッテリーとインバーターを読み取っています。",
      "ui": "Web パネルは基板上で使用しており、ブラウザーでノードの模擬に対しても試しています。",
      "hardware": "基板で試験済み：Pylontech バッテリーと 5 kW の PI30 インバーター（RS232）の読み取り、Wi-Fi、ESP32-S3-ETH 基板、MQTT、Web パネル、応答のないポートの検出、ネットワーク経由の更新。バッテリーへの書き込みで試したのはカウンターのリセットだけです。",
      "security": "設定コード、誤ったパスワードの回数制限付きログイン、Bluetooth の PIN、署名付きアップデートはホストでテスト済みです。独立したレビューはまだありません。",
      "updates": "ハッシュと Ed25519 署名の確認、ロールバックのロジックはホストで合格しており、基板でネットワーク経由の更新を行っています。",
      "writing": "Pylontech バッテリーへの書き込みは既定でオフです。実機のバッテリーで試したのはカウンターのリセットだけで、ほかはシミュレーターに対してのみです。",
      "integration": "ノードのメッセージは ARMOR-COMMON の共有スキーマと適合ベクターに対して検証されています。MQTT クライアントはテストで本物の Mosquitto を相手に動かしており、MQTT は基板上でも試しました。",
      "docs": "8 言語、ファームウェアガイド、配線メモ、変更履歴は最新です。",
    },
    "docs": [
      "[ノードのファームウェア](docs/NODE_FIRMWARE.md)：基板、ポート、初回起動、ベンチのチェックリスト",
      "[配線](docs/NODE_HARDWARE.md)、[プロトコル](docs/PROTOCOLS.md)、[メッセージ](docs/SOLAR_MESSAGES.md)",
      "[バッテリー保守](docs/BATTERY_MAINTENANCE.md)と[ベンチテスト計画](docs/BATTERY_BENCH_TEST_PLAN.md)",
      "[Studio のメニュー](docs/STUDIO_MENUS.md)、[ベンチテスト](docs/BENCH_TESTS.md)、[互換性の表](docs/COMPATIBILITY.md)、[セットアップコード](docs/SETUP_CODE.md)、[Bluetooth プロビジョニング](docs/BLE_PROVISIONING.md)",
    ],
    "contributing_first": "Pull Request の前に `ctest --test-dir build/host` and `python -I tools/armor_ci_validate.py` を実行してください。通る必要があります。[CONTRIBUTING.md](CONTRIBUTING.md) と[行動規範](CODE_OF_CONDUCT.md)を参照してください。",
    "languages_extra": "",
    "body": {
      "overview": r"""* **2 種類のボード、1 つのファームウェア：** Wi-Fi の ESP32-S3-WROOM-1 N16R8（標準）と、Ethernet ケーブルの Waveshare ESP32-S3-ETH（DHCP または固定アドレス。スマートフォンから接続できるよう独自の Wi-Fi ネットワークは残ります）。イメージはビルド時に選びます（`tools/build_node.sh generic s3-wifi` または `generic s3-eth`）。ピン表、ポートの既定ピン、アクセス方法はボードに従い、イメージは対応するボード専用です。どちらもビルドでき、コンピューター上でテスト済みです。Wi-Fi 版は実機で動作しましたが、Ethernet 版は試していません。
* **ノードのファームウェア**（Wi-Fi の ESP32-S3-WROOM-1 N16R8、または有線の Waveshare ESP32-S3-ETH）：シリアルポートは 10 個（ハードウェア UART 3 つとエミュレート 7 つ、最大 19200 ボー）。それぞれ独立し、インバーター、バッテリー、ローモニターのいずれかを読むため、ノードはインバーターのみ、バッテリーのみ、または両方を読めます。
* **ノードの Web パネル**（レーダーノードと同じもの）：USB コンソールに表示されるコードによるセットアップ、ログインとユーザー、Wi-Fi（ステーションとアクセスポイント）、ブローカー、ロールバック付きのオーバーザエア更新、ログ、HTTPS、そしてポート（各ポートが受信している内容を表示。未デコードのプロトコル用）と測定値のページ。8 言語対応。
* **パネルの測定値ページ：** システム全体の合計、ポートごとの区画、バッテリーごとのカード（15 または 16 のセルを電圧で色分けした棒、充電状態、電流、温度、健全性、警報時の穏やかな点滅）。測定値はポートごとに取得し、ポートのデータは外部メモリに置くため、バッテリーのスタックが 4 つでも内部メモリに余裕が残ります（ホストでの確認のみ）。
* **Voltronic / MPP Solar インバーター**（Axpert、PIP、InfiniSolar とその互換機）、RS232 2400 ボー：フレームとその CRC、および読み取り値 `QPIGS`（系統、出力、バッテリー、PV、状態ビット）、`QMOD`（モード）、`QPIWS`（名前付きの警告と故障）、`QPIRI`（定格）。組み立てられるのは読み取りコマンドだけです。設定は家への給電方法を変えてしまうからです。3 つの方言（ポートで選ぶか、ポート自身が見つけます＝*auto*）：PI30、REVO（別の配置の `QPIGS`、チェックサムで終わる応答）、PI18（`^P005GS`：InfiniSolar V、LV5048、SunGoldPower）。読み取り専用。
* **その他のプロトコルと一つのカタログ:** Modbus のインバーター／充電器（EASun SMG II、SRNE）、DALY・JBD・JK のバッテリー基板、Victron VE.Direct、Voltronic 系の PI41・PI34。それぞれ専用のポート種類を持ちます（[プロトコル](docs/PROTOCOLS.md)）。公開資料に基づいて作成し、コンピューター上でのみ確認しています。モードや警告に一度も応答しないインバーターも読み取り、ポートの生データ表示には送信内容と直近のエラーが出ます。Modbus ポートはレジスタ表から充電コントローラーを読むこともできます（「SRNE MPPT (register table)」、既定は無効。実機コントローラーでは未検証）。
* **Modbus RTU のバッテリー、Seplos、Growatt：** PACE、DALY、JK、Seplos V3 のバッテリー（ファンクション 03 と 04 のみ、公開文書のレジスター）、Seplos 2.0 のテレメトリ、Growatt インバーター（入力レジスター）。ノードは読み取るだけです。これらの機器は一台も接続していません（シミュレーターのみ）。
* **応答のないポートの診断:** パネルから開始し、読み取りの問い合わせだけで速度・形式・極性を総当たりします（書き込み命令は送りません）。送受信した全バイトを記録し、エコー・応答・無応答を区別します。応答のないポートの検出は基板で試験済みです。
* **Growatt モードの Dyness B4850 / Turbo Energy（読み取り専用）：** DIP スイッチを「Growatt SPF over RS485」モードにしたバッテリーは Pylontech の問い合わせをすべて無視するため、ノードには専用のドライバー `growatt-bms` があります（Pylontech ポートの派生：9600 ボー 8N1、アドレス 1 から 16、Modbus RTU のファンクション `0x03` のみ。ファンクション `0x10` は決して組み立てません）。レジスタ `0x0010` から `0x001F` を読み、バッテリーが応答すれば `0x0020` から `0x002F` も読みます：充電状態、電圧、電流、温度、充放電の上限、容量、サイクル数、健全性、状態、エラー・警告・拡張エラーのワードを名前で、セルの最大最小値。他の Pylontech バッテリーと同じバッテリーメッセージでサーバー、Studio、画面に届きます。パネルでは「Dyness B4850 / Turbo Energy（RS485、Growatt モード）」としてメーカー一覧と RS-485 プロファイル（アドレス 1、9600 ボー）に表示され、ポート診断も Growatt BMS の問い合わせを行います（スレーブ 0 から 16、9600 と 19200 ボー）。最大充電電流の単位、電流の符号、健全性のビットは、公開文書が定めていないため解釈によるものです。シミュレータでのみ試験済みで、実際のバッテリーでは未試験です。実機バッテリーでの試験はベンチ待ちです。
* **完全な無音のときは、まず A と B の入れ替えを案内します：** どの組み合わせでも 1 バイトも返らず（フレーミングエラーもない）、プローブは RS-485 の A と B を入れ替えた回線と断線した回線を区別できないため、判定（「これは配線の問題で、プロトコルではありません」）は次の順で確認項目を示します：A と B の入れ替え（最も多い原因）、バッテリーの RJ45 ピン（Pylontech と Dyness：ピン 1 = 485A、ピン 2 = GND、ピン 3 = 485B。メーカーのマニュアルのとおり）、アドレスの DIP スイッチ、ケーブルがバッテリーの RS-485 ポートに接続されていること（CAN やリンクポートではない）、最初は 1 台のバッテリーだけで試すこと、変更のたびにバッテリーを再起動すること。同じ文面がファームウェアのプローブ記録、パネル（8 言語）、[docs/NODE_FIRMWARE.md](docs/NODE_FIRMWARE.md) にあります。プロトコルの変更はありません。コンピューターで試験済みで、基板では未試験です。
* **読めないポートは理由を示します：** *ポート*ページは、ゼロしか届かない、ノード自身の問い合わせが戻る、バイトが解読不能（速度・レベル・極性）、別の機器が読める文字列を送る、フレームが完結しない、のいずれかを、速度、ピン、極性、バイト数、最後のバイト列とともに表示します。Pylontech のスレーブ電池のコンソールはそう示し、仕様情報に応答しないモジュールは*測定値*ページに表示します。コンピューター上で試験済みで、基板では未試験です。
* **終わらないWebリクエストを知らせます:** 同じリクエストが20秒続くと、その時点の内部メモリとともにログに記録し、パネルが応答しなくてもヘルス報告でサーバーに届きます。5秒以上かかったリクエストは警告になります。コンピューターで試験済み、基板では未確認です。
* **バッテリーのしきい値とシステム全体の充電率:** セル電圧、セル間の差、温度のしきい値はノードの設定です（既定値 2.80／3.00／3.55／3.65 V、50／100 mV、0／50 °C）。システム全体の充電率は容量で重み付けし、容量を示さないスタックがある場合は値を出しません。
* **Pylontech バッテリー**（US2000、US3000、US5000）：コンソールの `pwr` 表（各モジュールの電圧、電流、温度、充電状態）、`bat <n>`（各セルの電圧と温度）、`info <n>`（型式、残容量と満容量、サイクル数）を、総容量と総エネルギーを持つ 1 つのスタックとして要約し、2 つのチェックを持つ RS485 フレームも扱います。書式は公開されているコンソールの記憶から書いたもので、ファームウェアによって異なる可能性があります。列はヘッダーの名前で見つけます（Id 列、MosTempr、SysAlarm.St を持つ US5000 V2.3 の形式を含みます）。残りの充電量とバランス状態は `bat` から、型式・定格容量・サイクル数は `info` と `stat` から得て、1 回だけ問い合わせて 30 分間保持します。ポートを「RS485 frames」にすると（既定は無効）、スタック全体のアナログ値とマスターの充電制限値を RS485 で読み取ります（読み取り専用）。バッテリーや応答のないポートの検出は基板で試験済みです。
* **Pylontech モジュールが自分について伝える内容：** モデル、基板とソフトウェアのバージョン、セルと許容電流、寿命のカウンター（`stat`）、各セルの健康状態（`soh`、異常なものに印）、およびイベントログの最新項目を、保護名をコンソールが出力するとおりに表示します。コンソールは読み取り専用で、管理者はポートが受信した内容をテキストファイルとしてダウンロードできます。
* **ノードのメッセージ**（`armor/solar/<ノード>/<デバイス>/state`、インバーターまたはバッテリースタックごとに 1 つ）。ARMOR-COMMON でスキーマと適合性ベクトルとともに定義され、各ポートが作るものはそれに照らして検査されます。
* **ANT-BMS バッテリー**（自作バッテリーパック用の黒い基板、7S～32S）、3.3 V UART・19200 ボー：ファームウェアの 2 種類のプロトコルの両方に対応（ノードは一方で問い合わせ、答えがなければもう一方で問い合わせ、答えたほうを使い続けます）。セル、温度、充電状態、電流、容量、MOSFET とバランサーの状態を読み取り、実機 4 機種で採取されたフレームで検証しています。読み取り専用：書き込みコマンドは負荷のかかった電池を切断しかねません。ポートのページのボタンで BMS の型式、バージョン、保護とバランスの 56 の設定も読み取れます（新しいプロトコル、読み取り専用）。
* **スマートフォンから Bluetooth で設定：** レーダーノードと同じチャンネルです。ARMOR アプリがノードを `ARMOR-XXXXXX` として見つけ、パネルのユーザーとセットアップコードを使って、名前、Wi-Fi、アドレス、ブローカー、Bluetooth モードを設定します（[プロトコル](docs/BLE_PROVISIONING.md)）。設定を変えない限り、ノードにユーザーがいない間だけ待ち受けます。無線部分は基板ではまだ動作していません。
* **マルチプレクサ付きベース基板（*mux* プロファイル）：** 3 つのハードウェア UART が、それぞれ 74HC4052 を介して、最大 8 ポート（4・2・2 のグループ）を回線ごとに順番に受け持ちます。各ポートは独自の速度と極性を持ち、74HC595 でポートごとに LED が 1 つ付きます。背の高い Pylontech スタックのセルは順番に読めます。標準方言のインバーターでは、**2 つ目の PV 入力**（`QPIGS2`）と**並列システムのユニット**（`QPGS`）が任意の読み取りです。いずれも基板ではまだ動作していません。
* **署名付きの無線アップデート：**ノードが GitHub からインストールするのは、SHA-256 が一致し、管理者の有効な Ed25519 署名を持つイメージだけです（公開鍵はファームウェア内、秘密鍵は管理者の手元から出ません）。管理者がパネルで手動アップロードしたファイルは引き続き受け付けます。パネルのページとメッセージは 8 言語です。
* **PIN 付きの Bluetooth ペアリング：**6 桁の PIN は設定コードから導出され、USB コンソールに表示され、管理者にはパネルにも表示されます。スマートフォンはこれを入力して初めてノードの設定を書き込めます。
* **まだ：** ANT-BMS の Bluetooth 接続（ノードは、より安定なケーブルを使います）、そしてカウンターのリセット以外の実際のバッテリーへの書き込み。
* **パネルを使えるのは家だけ：**パネルは既定でプライベートネットワーク（または所有者が指定した VPN などのネットワーク）にだけ応答し、保存する本人を締め出す一覧は拒否します。誤ったパスワードは人ごと・アドレスごとに数え、サーバーのプロキシの背後でも動くので、ノードを公開せずに家の外から使えます。
* **「不明」は「なし」ではありません：** REVO インバーターには警告の問い合わせがないため、メッセージに `warnings_known: false` が付き、Studio は警告を「なし」ではなく「不明」と表示します。
* **ブローカーとの暗号化通信(TLS、任意):** 初期状態ではオフで、ノードはこれまでどおり暗号化なしの MQTT で通信します。ブローカーページのスイッチと、設備独自の認証局の証明書(PEM、最大 2 KB)の入力欄により、`mqtts://` で接続し、その認証局だけを信頼し、到達したアドレス向けに発行された証明書かを確認します。PEM 証明書 1 つでないものは拒否されます。ホストテストで検証済みで、ハンドシェイクはまだ基板では実行していません。
* **状態報告:** ノードは約 1 分ごとに、稼働時間と直前の再起動の理由、空きメモリ、回線と Wi-Fi 信号、ブローカーへの接続回数、最後に記録したエラーを公開します（`armor/health/<ノード>`、ARMOR-COMMON の `node_health` 契約）。作成するコードは全ノードで共有され、コンピューター上でテストされていますが、ボード上ではまだ動作していません。
* **Pylontechバッテリーへの書き込み（初期状態は無効）：** 定型操作のみ——時計、カウンタとログ、再起動、容量、充電レベルのリセット、制限値と保護、出力、シリアル番号、外部メモリ、ブロックリスト付きのエキスパートコンソール——を2段階（準備、続いてワンタイムトークンで実行）で行い、前後でバッテリーを読み取り、サービスパスワードはノード内にのみ保存し、テストには模擬コンソールを使います。実機のバッテリーでは未検証：[ベンチテスト計画](docs/BATTERY_BENCH_TEST_PLAN.md)を参照してください。
* **サーバーからの制御：** Studio はノードをきれいに再起動し、最大 1 時間まで一時停止し（自動的に再開）、作業を待機にし（期限なし、再起動後も維持、ノードは接続したまま応答を続けます）、自分を表示させ、診断のスナップショットを求め、メンテナンス中として印を付けることができます（`armor/control/<ノード>/...`、ARMOR-COMMON の `node_control` 契約）。命令はすべて、その操作専用の使い捨てトークンによる 2 段階で、ブローカーに書き込めるのはサーバーだけです。工場出荷時リセットも消去もディープスリープもありません。一時停止中または待機中のノードは、バッテリーへの書き込みを行いません（実行中の操作は取り消せます）。インバーターとバッテリーの読み取りは続けます。 このコードは全ノードで共有され、コンピューター上でテスト済みですが、実機ではまだ動作していません。
* **ありえない値は隠さず名前を付ける：** インバーターがありえない数値を送ると、ノードはそれを契約の上限に留め、`clamped` にその名前を載せるので、サーバーは実測でない値として表示できます。ポートの生ダンプはパネルが見ている間だけ生成されます。
* **ケーブルなしの診断：** 正常でない起動（クラッシュ、ウォッチドッグ、電源の電圧低下、メモリ確保の失敗）の後、ヘルスレポートが10分間その原因を伝えます。クラッシュするとコアダンプが残り、パネルから確認、ダウンロード、削除できます。保存された設定はファームウェアのインストールごとにコピーされ、更新で壊れた場合は復元されます。管理者はサーバー経由で、使い捨てトークンを使って、ノードに診断パッケージまたはログを要求できます。
* **保存された秘密情報の任意の封印:** 既定ではオフです(`security.seal_secrets`、またはサーバーの `nodes.nvs_encryption`)。オンにすると、ノードが保存するパスワード、トークン、鍵、PIN、パスワードのハッシュが ChaCha20-Poly1305 で封印され、それ以外は読めるままです。オン/オフの切り替えは何も失わずに書き直し、途中で止まっても大丈夫です。eFuse は焼かれず、フラッシュも暗号化されません。鍵は同じチップのパーティションにあるため、基板を手にした人に対する保護には**なりません**。このパーティションがない時期にインストールされたノードは、新しいパーティションテーブルで書き込むまで従来のままです。""",
      "role": r"""ARMOR-NODE-SOLAR は家のソーラー機器とファミリーをつなぐゲートウェイです。最大 10 本のシリアルポートでインバーターとバッテリーを読み取り、読み取った内容を [ARMOR-SERVER](https://github.com/JuanenRac/ARMOR-SERVER) に送ります。サーバーが履歴、合計、警報を保持し、[ARMOR-STUDIO](https://github.com/JuanenRac/ARMOR-STUDIO) の*インバーター*と*バッテリー*メニュー、[ARMOR-ANDROID-CONTROL](https://github.com/JuanenRac/ARMOR-ANDROID-CONTROL) のソーラー画面が表示します。読み取るだけで、どの機器にも設定を書き込みません。

| 名前 | 方法 | 用途 |
|---|---|---|
| ARMOR-SERVER | MQTT `armor/solar/<node>/<device>/state` | インバーターまたはバッテリースタックごとに 1 メッセージを受け取り、バッテリーの保守を命令する |
| ARMOR-STUDIO | メニュー、パネルへのリンク | インバーターとバッテリーを表示し、ノードのパネルを開く |
| ARMOR-ANDROID-CONTROL | Bluetooth | 現場でノードを設定し、エネルギー画面を表示 |
| ARMOR-COMMON | ソーラーのコントラクト | メッセージはそのスキーマで検証し、共通ファームウェアはここからコピー |""",
      "architecture": r"""<p align="center">
  <img src="images/architecture.svg" alt="ARMOR-NODE-SOLAR のアーキテクチャ：呼び出し元、内部、依存先" width="100%">
</p>""",
      "security": r"""| 脅威 | 対策 |
|---|---|
| 平文またはコンパイル済みのパスワード | PBKDF2-HMAC-SHA256 10 000 ラウンド。ファームウェアにパスワードはなく（ユーザーのないノードはセットアップに入る）、ユーザーは最大 4 人（管理者または閲覧者）、8〜64 文字、セッションは最大 6、無操作 30 分 |
| 書き込み直後のノードの乗っ取り | セットアップには起動コードが必要です。ビルドのもの（`CONFIG_ARMOR_SETUP_CODE`）か、フラッシュに保存して USB コンソールに表示するランダムなもの。フリートシークレットがあれば `HMAC-SHA256(シークレット, MAC)`。これはセットアップ用 Wi-Fi（WPA2、ブリッジなし）の鍵でもあります |
| インターネットからのパネルへのアクセス | 初期設定では家庭のプライベートネットワーク（10/8、172.16/12、192.168/16、169.254/16、127/8、一部の VPN が使う 100.64/10）にだけ応答します。設定 `web.admin_sources` で他の IPv4 アドレスやネットワークを追加でき（8 件、120 文字）、それ以外は公開の `GET /api/v1/session` を除き拒否します。保存した本人を締め出すリストは拒否されます |
| HTTP で平文のパネル | 443 番ポートで HTTPS。証明書はノード自身が作成（自己署名、フラッシュ保存、比較用に SHA-256 フィンガープリントを表示）。パネルは http、https、または両方を選べ、セッション Cookie は常に HttpOnly と SameSite=Strict（TLS では Secure も） |
| GitHub からの偽ファームウェア | SHA-256 が一致し、メンテナーの鍵による有効な Ed25519 署名があるイメージだけをインストールします（`no_checksum`、`no_signature`、`bad_signature`、`checksum_mismatch`、`wrong_firmware`、`not_newer`、`version_mismatch` は拒否）。管理者の手動アップロードは検証されません（明示した制限） |
| Bluetooth セットアップの乗っ取り | セットアップコードから導出した 6 桁の PIN を USB コンソールと管理者に表示し、設定を書き込む前にスマホで入力させます。セットアップの時間枠は `CONFIG_ARMOR_BLE_SETUP_MINUTES`（初期 10、1〜120） |
| 害を及ぼす遠隔命令 | その操作に結び付いた使い捨てトークンによる 2 段階。ブローカーのそのトピックに書き込めるのはサーバーだけで、一時停止は最長 1 時間。遠隔命令による工場出荷状態への復元、消去、ディープスリープはありません |
| 基板を持つ人による保存済みシークレットの読み取り | 任意（初期はオフ、スイッチ `security.seal_secrets` またはサーバーの `nodes.nvs_encryption`）：パスワード、トークン、鍵、PIN、ハッシュを ChaCha20-Poly1305 で保護。フラッシュ全体の暗号化や eFuse の焼き込みはしません。鍵は同じチップの別パーティションにあるため、基板を手にした人には防御になりません |
| ブローカーとの平文通信 | 任意の TLS（`mqtts://`）。所有者自身の認証局（PEM 2 KB まで）と名前の検証を使い、初期はオフです。ハンドシェイクはホストのテストでしか動いておらず、基板では未実行です |
| 誤りまたは攻撃者によるバッテリーへの書き込み | 3 つの錠：ノードの設定 `battery.write_enabled`（管理者）とバッテリーのサービスパスワード、サーバーの `ARMOR_BATTERY_WRITE=1`、`armor/solar/<ノード>/maintenance/command` と `.../result` に対するブローカーのアクセスリスト |
| 繰り返された、または盗まれた書き込み命令 | 2 段階（アームしてから使い捨てトークンで実行）、アーム猶予 120 秒、ポートへの書き込み間隔 30 秒、10 分間に 3 回失敗すると 5 分ロック。バッテリーのシリアル番号を再入力し、バッテリーは待機中で重大アラームがないこと、ファームウェアイメージは 30 分保持して検証 |
| インバーターや ANT-BMS への書き込み | インバーター（設定で家への給電が変わる）と ANT-BMS（負荷中のバッテリーを切り離す恐れ）の書き込みコマンドは、組み立てることすらできません |
| ありえない数値が実測値として表示される | ありえない値は契約の上限で止め、`clamped` に名前を載せるので、サーバーは実測でないものとして表示できます。REVO インバーターには警告の問い合わせがないため、メッセージは「警告なし」とは言わず `warnings_known: false` と伝えます |

5 kW の PI30 インバーターと Pylontech バッテリーは基板上で読み取りましたが、他のインバーター方言は読み取っていません。フォーマットは公開文書と記憶から書いたもので、テストの ANT-BMS フレームは他の人が取得したものです。[docs/BATTERY_MAINTENANCE.md](docs/BATTERY_MAINTENANCE.md) と [SECURITY.md](SECURITY.md) を参照してください。""",
      "interfaces": r"""| 部分 | 設定内容 |
|---|---|
| MQTT | `armor/solar/<ノード>/<機器>/state`（インバーターまたはバッテリースタックごとに 1 メッセージ、ARMOR-COMMON のコントラクトの種別 `inverter` または `battery`）、`armor/solar/<ノード>/maintenance/{command,result}`、`armor/health/<ノード>`（遺言）、`armor/control/<id>/{command,result,maintenance}`、`armor/control/all/command` |
| ポート | シリアルポート 10 本（ハードウェア UART 3 本とエミュレート 7 本、エミュレート時は最大 19200 ボー）。ポートごとの種別：`voltronic`（2400 ボー、5 秒ごと）、`pylontech`（115200、10 秒ごと）、`ant`（19200、5 秒ごと）、`raw`（9600、受信のみで何も発行しない）。インバーターの方言は `auto`、`pi30`、`revo`、`pi18`。mux プロファイルにはポートのグループが 3 つあります |
| 問い合わせ | Voltronic：`QPIGS`、`QMOD`、`QPIWS`、`QPIRI`（mux 付きの標準インバーターでは `QPIGS2`、`QPGS` も）。Pylontech コンソール：`pwr`、`bat <n>`、`info <n>`、`stat`、`soh`、イベントログ。最大 16 モジュールをセル単位で問い合わせます |
| パネル | ファミリー共通のルート（`tests/check_routes.py` がパネルの呼ぶルートの存在を検査）に加え、ポートと測定値のページ。8 言語の文言つきエラーコード 52 個（`panel/text.js` に 891 行）。Studio のメニューは [docs/STUDIO_MENUS.md](docs/STUDIO_MENUS.md) |

**各プロトコルがどこまで検証されたか**（ARMOR-COMMON のプロトコル表。実機で読み取り済みと言えるのは最初の段階だけです）：

| 検証状況 | プロトコル |
|---|---|
| このプロジェクトが実機で読み取り済み | `pylontech-console` |
| 他者が公開した実機の通信記録を解読できる。このプロジェクトでは未接続 | `pylontech-rs485`, `ant-bms`, `seplos-rs485` |
| 公開資料をもとに作成し、テスト用データでのみ確認 | `pi30`, `pi00`, `pi17`, `pi30-revo`, `pi18`, `pi41`, `pi34`, `modbus-smg2`, `modbus-srne-hybrid`, `modbus-srne-mppt`, `modbus-srne-mppt-table`, `vedirect-mppt`, `vedirect-inverter`, `vedirect-monitor`, `vedirect-monitor-hex`, `pylontech-rs485-system`, `daly-uart`, `jbd`, `jk-rs485`, `modbus-growatt`, `growatt-bms`, `pace-rs485` , `pace-modbus`, `daly-modbus`, `jk-modbus`, `seplos-v3` |""",
      "configuration": r"""| 変数 | 既定値 | 設定内容 |
|---|---|---|
| `enabled`, `kind`, `name`, `baud`, `rx`, `tx`, `de`, `poll_s`, `modules`, `dialect` | - | ポートごとの設定：有効かどうか、種別、トピック内の機器名、速度（0 = 種別の既定値）、ピン（RS485 の DE/RE ピンを含む）、問い合わせ周期（0 = 種別の既定値）、モジュール数、インバーターの方言。予備ネットワークは最大 3、予備ブローカーは最大 2 |
| `battery.write_enabled` | off | Pylontech バッテリーへの書き込みに対するノードの錠（管理者、バッテリーのサービスパスワードを使い、パスワードはノードの外に出ません） |
| `CONFIG_ARMOR_BOARD_S3_WIFI` / `_S3_ETH` | wifi | 基板：ESP32-S3-WROOM-1 N16R8（Wi-Fi、既定）または Waveshare ESP32-S3-ETH |
| `CONFIG_ARMOR_NODE_ID`, `_SETUP_CODE`, `_FLEET_SECRET`, `_MQTT_*`, `_HEARTBEAT_S`, `_BLE_SETUP_MINUTES`, `_BOOT_FACTORY_RESET` | - | すべてのノードに共通する設定：名前（空なら `armor-` と MAC の下位バイト）、セットアップコード（空ならランダム）、フリートシークレット（16 文字以上、リポジトリには置かない）、最初のブローカー設定、ハートビート（2〜300 秒）、Bluetooth セットアップの分数（1〜120）、BOOT によるリセット（最初の 30 秒に 8 秒） |
| `system.login_limit_per_minute` | 30 (0-120) | パネルが全員のログインをロックするまでの 1 分あたりの誤パスワード数（0 = 全体の上限なし）。Studio（各ノードのボタン）または `POST /api/v1/admin/nodes/settings` で読み取り・変更でき、パネルのログイン情報は 1 回だけ使われ保存されません |
| `system.gateway_rescue` | on | 固定アドレスでネットワーク上の応答がないとき、`system.gateway_rescue_after_s` 秒（300、120〜3600）後に救助用 Wi-Fi ネットワークを開き、アドレスを修正できるようにします。ゲートウェイが再び応答すると閉じます |
| `security.ota_check_board` | on | もう一方の基板（Wi-Fi または Ethernet）用に作られたファームウェアのアップロードを拒否します。イメージには基板の印が入っており、ノードは到着中にそれを読み取ります |
| `security.ota_require_board_mark` | on | 基板の印のないイメージ（古いファームウェア）も拒否します。印ができる前の版に戻すときはオフにします |""",
      "quickstart": r"""**必要なもの:** ホストテスト用の C++17 コンパイラ、イメージのビルド用の ESP-IDF 5.5.5 コンテナ、ESP32-S3-WROOM-1 N16R8 または Waveshare ESP32-S3-ETH。

```bash
cmake -S tests -B build/host && cmake --build build/host && ctest --test-dir build/host   # host tests, -Werror
build/host/emit_poller_samples | python tests/check_samples.py   # what the ports make is accepted by ARMOR-COMMON
tools/build_node.sh generic                       # the image for the N16R8 board in the ESP-IDF container: dist/generic-s3-wifi.bin
tools/build_node.sh generic s3-eth               # the same firmware for the Waveshare ESP32-S3-ETH (Ethernet): dist/generic-s3-eth.bin
node tools/panel_mock.mjs --user admin:adminpass123   # the panel without a board
```

[ファームウェアガイド](docs/NODE_FIRMWARE.md)（ボード、ポート、初回起動、ベンチ確認リスト）と[配線メモ](docs/NODE_HARDWARE.md)を参照。""",
      "testing": r"""```bash
cmake -S tests -B build/host && cmake --build build/host && ctest --test-dir build/host
python -I tools/armor_ci_validate.py
```

ホスト用テストプログラム {{fact:ctest_cpp:ARMOR-NODE-SOLAR}} 個と Python の検査 6 個を `ctest` で実行します。ホストのプログラムは `-Werror` でビルドします。

Python の検査：8 言語のパネル文言、タスク、保存パス、ロック下の Bluetooth セッション、パネルが呼ぶルート（ノードによっては HTTP コードやフォントのグリフも）

ホストテストには任意の C++17 コンパイラ（Linux、WSL、MSYS2）が必要です。Web パネルは代役ノード（`tools/panel_mock.mjs`、`tools/panel_browser_test.mjs`）を相手に実際のブラウザでも検証します。

`test_clock` は `ok` だけを出力しカウンターを持ちません。他のプログラムは検査数を報告します。テストの実フレームは `tests/pylontech_real.hpp`、`pylontech_us2000_real.hpp`、`pylontech_logs_real.hpp`、`ant_frames.hpp`、`battery_bench.hpp` にあります。""",
      "build": "`tools/build_node.sh` が ESP-IDF 5.5.5 コンテナでイメージをビルドし、リリースにはイメージ、その SHA-256 と Ed25519 署名が基板ごとに付きます。イメージは初回のみ USB-C で書き込み、その後はパネルから更新します。",
      "troubleshooting": r"""| 症状 | 原因 | 対処 |
|---|---|---|
| パスワードを忘れた、またはノードがネットワークに参加しない | セットアップ中でアドレスがないノードは 90 秒後に独自の Wi-Fi `ARMOR-SETUP-xxxxxx` を開きます（`http://192.168.4.1/` を開く） | 最初からやり直すには、電源投入後 30 秒以内に BOOT を 8 秒押し続ける（設定とユーザーを消去）か、パネルの*工場出荷状態に戻す*を使います |
| 固定アドレスが必要、または誤ったアドレスを入力した | DHCP か固定アドレス（マスク、ゲートウェイ、DNS）は、どの基板でも*ネットワーク*ページか最初の画面で選びます。再起動後に反映され、誤ったアドレスは自動では直りません | ノード独自の Wi-Fi ネットワークが有効ならそれに接続し、無効なら数分待って救助用ネットワーク `ARMOR-SETUP-xxxxxx`（パスワードはセットアップコード。何も消去されません）に接続して、`http://192.168.4.1/` を開いて修正します。最後の手段は BOOT の長押しです（上の行を参照） |
| GitHub からの更新が拒否される | リリースにチェックサムや署名がない、一致しない（`e_no_checksum`、`e_no_signature`、`e_checksum_mismatch`、`e_bad_signature`）、この基板用のイメージがない（`e_no_asset_for_board`）、または別プロジェクトのもの（`e_wrong_firmware`） | ノードは変更されていません。再試行するか、管理者が手動でファイルをアップロード |
| バッテリーへの書き込みがコード付きで拒否される | `serial_mismatch`、`not_pylontech`、`no_battery`、`unknown_model`、`not_idle`、`critical_alarm`、`busy`、`cooldown`、`locked`、`not_armed`、`bad_token`、`expired`、`disabled`、`image_missing`、`image_mismatch` など：アームした操作と完全に同じでないものは拒否します | 結果のコードを読み、原因を直して操作をもう一度アームする（[docs/BATTERY_MAINTENANCE.md](docs/BATTERY_MAINTENANCE.md) を参照） |
| ポートが何も発行しない | ポートがオフ、種別が `raw`（受信のみ）、速度やピンが機器と合っていない、または機器が応答しない | ポートの設定と配線を [docs/NODE_HARDWARE.md](docs/NODE_HARDWARE.md) で確認する。パネルは見ている間だけポートの生ダンプを表示 |""",
      "structure": structure("ja", "ARMOR-NODE-SOLAR"),
      "roadmap": r"""**現時点の既知の制限**

* Voltronic、Pylontech、ANT-BMS のフレーム、チェックサム、測定値は、文書化されたフレームと記録サンプルで確認しています。基板上で Pylontech バッテリーとインバーターを読み取っています。
* Web パネルは基板上で使用しており、ブラウザーでノードの模擬に対しても試しています。
* 基板で試験済み：Pylontech バッテリーと 5 kW の PI30 インバーター（RS232）の読み取り、Wi-Fi、ESP32-S3-ETH 基板、MQTT、Web パネル、応答のないポートの検出、ネットワーク経由の更新。バッテリーへの書き込みで試したのはカウンターのリセットだけです。
* 設定コード、誤ったパスワードの回数制限付きログイン、Bluetooth の PIN、署名付きアップデートはホストでテスト済みです。独立したレビューはまだありません。
* ハッシュと Ed25519 署名の確認、ロールバックのロジックはホストで合格しており、基板でネットワーク経由の更新を行っています。
* Pylontech バッテリーへの書き込みは既定でオフです。実機のバッテリーで試したのはカウンターのリセットだけで、ほかはシミュレーターに対してのみです。

**今後**

* 他のインバーター方言、ANT-BMS の Bluetooth 接続（現在はケーブルを使用）、3〜4 パックのバンク、バッテリーへの他の書き込みを試す。""",
    },
  },
  "zh": {
    "tagline": "太阳能网关节点：通过最多十个串口读取逆变器和电池（ESP32-S3 固件、其网页面板和协议库）",
    "honest": "固件可在 ESP-IDF 5.5.5 容器中构建，其核心（设置、与每种设备的交互、模拟 UART 的运算、蓝牙通道、版本和签名检查：{{fact:ctest_cpp:ARMOR-NODE-SOLAR}} 个测试程序中的 33,000+ 项检查）在计算机上用替身设备测试，它生成的消息被 ARMOR-COMMON 接受，面板已在浏览器中对照替身节点验证。****在真实电路板上，它已通过端口读取 Pylontech 电池，并经 RS232 读取一台 5 kW 的 PI30 逆变器，提供了 Wi-Fi、MQTT 和网页面板，在 ESP32-S3-ETH 板上运行过，并通过网络完成过更新；电池的全部电芯可在 ARMOR-STUDIO 和手机应用中看到。**除从太阳能屏幕下令将电池计数器清零外，没有向任何电池写入过内容；其余部分尚未在硬件上确认。其测试中的 ANT-BMS 帧由其他人在自己的设备上捕获：本项目自己还没有读取过任何一帧。",
    "glance": [
      [
        "角色",
        "ESP32-S3 太阳能现场节点：逆变器和电池（家族：Field Nodes，上级：ARMOR-COMMON）",
      ],
      [
        "技术栈",
        "C++17, ESP-IDF 5.5.5, ESP32-S3",
      ],
      [
        "测试",
        "{{fact:ctest_cpp:ARMOR-NODE-SOLAR}} 个主机程序和 {{fact:ctest_python:ARMOR-NODE-SOLAR}} 项 Python 检查（`ctest`）",
      ],
      [
        "设备",
        "Voltronic / MPP Solar 逆变器、Pylontech 电池、ANT-BMS；10 个串口",
      ],
      [
        "运行位置",
        "ESP32-S3-WROOM-1 N16R8 或 Waveshare ESP32-S3-ETH；主机测试可在任何计算机上运行",
      ],
      [
        "真实硬件",
        "读取 Pylontech 电池和一台 5 kW 的 PI30 逆变器、Wi-Fi、ESP32-S3-ETH 板、MQTT、网页面板以及一次网络更新。电池写入：仅计数器清零。证据级别：仅台架（作者台架上的一块板）；未经现场验证",
      ],
      [
        "许可证",
        "GPL-3.0-or-later",
      ],
    ],
    "status": {
      "software": "固件可在 ESP-IDF 5.5.5 容器中为两块板（Wi-Fi 和以太网）构建。",
      "tests": "{{fact:ctest_cpp:ARMOR-NODE-SOLAR}} 个主机程序中的 33,000+ 项检查通过（`ctest`）：设置、与各类设备的交换、模拟 UART、蓝牙通道和版本检查。",
      "protocols": "Voltronic、Pylontech 和 ANT-BMS 的帧、校验和与读数已对照文档中的帧和录制样本进行检查；已在电路板上读取过 Pylontech 电池和一台逆变器。",
      "ui": "网页面板已在开发板上使用过，也在浏览器中对节点的模拟进行测试。",
      "hardware": "已在电路板上试过：读取 Pylontech 电池和一台 5 kW 的 PI30 逆变器（RS232）、Wi-Fi、ESP32-S3-ETH 板、MQTT、网页面板、无应答端口检测以及一次网络更新。对电池试过的唯一写入是计数器清零。",
      "security": "设置码、限制错误密码次数的登录、蓝牙 PIN 和签名更新已在主机上测试；没有经过独立审查。",
      "updates": "哈希与 Ed25519 签名检查以及回滚逻辑在主机上通过；已在电路板上完成过一次网络更新。",
      "writing": "对 Pylontech 电池的写入默认关闭；在真实电池上只试过计数器清零，其余只对照模拟器测试过。",
      "integration": "节点的消息已对照 ARMOR-COMMON 的共享模式和一致性向量验证。其 MQTT 客户端在测试中与真实的 Mosquitto 对接，MQTT 也已在开发板上试过。",
      "docs": "八种语言、固件指南、接线说明和更新日志均为最新。",
    },
    "docs": [
      "[节点固件](docs/NODE_FIRMWARE.md)：电路板、端口、首次启动和台架检查清单",
      "[接线](docs/NODE_HARDWARE.md)、[协议](docs/PROTOCOLS.md)和[消息](docs/SOLAR_MESSAGES.md)",
      "[电池维护](docs/BATTERY_MAINTENANCE.md)及其[台架测试计划](docs/BATTERY_BENCH_TEST_PLAN.md)",
      "[Studio 菜单](docs/STUDIO_MENUS.md)、[台架测试](docs/BENCH_TESTS.md)、[兼容性表](docs/COMPATIBILITY.md)、[设置码](docs/SETUP_CODE.md)和[蓝牙配置](docs/BLE_PROVISIONING.md)",
    ],
    "contributing_first": "提交 Pull Request 之前请运行 `ctest --test-dir build/host` and `python -I tools/armor_ci_validate.py`：必须通过。参见 [CONTRIBUTING.md](CONTRIBUTING.md) 和[行为准则](CODE_OF_CONDUCT.md)。",
    "languages_extra": "",
    "body": {
      "overview": r"""* **两种开发板，一套固件：** 走 Wi-Fi 的 ESP32-S3-WROOM-1 N16R8（默认）和走以太网线的 Waveshare ESP32-S3-ETH（DHCP 或固定地址；保留自己的 Wi-Fi 网络以便从手机访问）。镜像在构建时选择（`tools/build_node.sh generic s3-wifi` 或 `generic s3-eth`）；引脚表、端口的默认引脚和接入方式随开发板而定，镜像只适用于对应的开发板。两者都能构建并已在电脑上测试；Wi-Fi 版已在开发板上运行过，以太网版尚未试过。
* **节点固件**（Wi-Fi 的 ESP32-S3-WROOM-1 N16R8，或有线的 Waveshare ESP32-S3-ETH）：十个串口，三个硬件 UART 和七个模拟 UART（最高 19200 波特），每个都独立，可读取逆变器、电池或原始监视，因此一个节点可以只读逆变器、只读电池或两者混合。
* **节点的网页面板，** 与雷达节点相同：用 USB 控制台显示的代码进行设置、登录和用户、Wi-Fi（站点和接入点）、代理、带回滚的空中更新、日志、HTTPS，以及串口页面（显示每个端口收到的内容，用于尚未解码的协议）和读数页面，支持八种语言。
* **面板的读数页面：** 整个系统的合计、每个端口一个区块、每个电池一张卡片（按电压着色的 15 或 16 个电芯柱、电量、电流、温度、健康度，报警时柔和闪烁）。读数按端口逐个请求，端口数据放在外部内存中，因此四组电池也能保留内部内存（仅在主机上验证过）。
* **Voltronic / MPP Solar 逆变器**（Axpert、PIP、InfiniSolar 及其克隆），RS232 2400 波特：帧及其 CRC，以及读数 `QPIGS`（电网、输出、电池、光伏、状态位）、`QMOD`（模式）、`QPIWS`（按名称列出的警告和故障）和 `QPIRI`（额定值）。只能构造读取命令：设置会改变房屋的供电方式。三种方言，可在端口上选择或由端口自动找到（*auto*）：PI30、REVO（另一种 `QPIGS`，以校验和结尾的应答）和 PI18（`^P005GS`：InfiniSolar V、LV5048、SunGoldPower），仅读取。
* **更多协议，统一目录：**Modbus 逆变器与充电器（EASun SMG II、SRNE）、DALY、JBD 和 JK 电池保护板、Victron VE.Direct，以及 Voltronic 系列的 PI41 和 PI34，各有自己的端口类型（[协议](docs/PROTOCOLS.md)）。依据公开文档编写，仅在计算机上试过。从不应答模式或告警的逆变器也能读取，端口的原始数据视图会显示发送内容和最后的错误。Modbus 端口还可按寄存器表读取充电控制器（“SRNE MPPT (register table)”，默认关闭；未在控制器上试验）。
* **Modbus RTU 电池、Seplos 与 Growatt：**PACE、DALY、JK、Seplos V3 电池（仅功能码 03 和 04，寄存器取自公开文档）、Seplos 2.0 遥测和 Growatt 逆变器（输入寄存器）。节点只读取；这些设备均未实际连接过（仅模拟器）。
* **探测无应答端口：**从面板启动的诊断，仅用读取查询遍历速率、格式和极性（绝不发送写入命令），记录发送和接收的每个字节，并区分回显、应答和无响应。无应答端口检测已在板上试过。
* **Growatt 模式的 Dyness B4850 / Turbo Energy（只读）：** DIP 开关设为“Growatt SPF over RS485”模式的电池会忽略所有 Pylontech 询问，因此节点有专门的驱动 `growatt-bms`（Pylontech 端口的变体：9600 波特 8N1，地址 1 到 16，只用 Modbus RTU 功能码 `0x03`；绝不构造功能码 `0x10`）。它读取寄存器 `0x0010` 到 `0x001F`，电池应答时再读 `0x0020` 到 `0x002F`：荷电状态、电压、电流、温度、充放电限值、容量、循环次数、健康状态、状态、按名称列出的错误、警告和扩展错误字，以及电芯的最大最小值，并通过与其他 Pylontech 电池相同的电池消息送到服务器、Studio 和屏幕。面板在品牌列表和 RS-485 配置中提供“Dyness B4850 / Turbo Energy（RS485，Growatt 模式）”（地址 1，9600 波特），端口探测也会发出 Growatt BMS 的询问（从站 0 到 16，9600 和 19200 波特）。最大充电电流的单位、电流的正负号和健康状态的位，是对公开文档的解读，文档本身并未明确。仅用模拟器试验过，未在电池上试验：真实电池上的试验仍待台架。
* **完全无应答时，首先提示对调 A 和 B：** 任何组合下都收不到一个字节（也没有帧错误）时，探测无法区分 A、B 接反的 RS-485 线路和断开的线路，因此它的结论（“这是接线问题，不是协议问题”）按以下顺序列出检查项：对调 A 和 B（最常见的原因）、电池的 RJ45 引脚（Pylontech 和 Dyness：1 脚 = 485A，2 脚 = GND，3 脚 = 485B，与厂家手册一致）、地址拨码开关、电缆是否接在电池的 RS-485 口上（而不是 CAN 或级联口）、起初只接一块电池，以及每次改动后重启电池。固件的探测记录、面板（八种语言）和 [docs/NODE_FIRMWARE.md](docs/NODE_FIRMWARE.md) 中是同一段文字；不改变任何协议。已在电脑上测试，未在电路板上试过。
* **无法读取的端口会说明原因：** *端口*页面会指出是只收到零、节点自己的询问原样返回、字节无法辨认（速率、电平或极性）、其他设备发出可读文字，还是始终收不到完整帧，并给出速率、引脚、极性、字节数和最后几个字节；若接的是 Pylontech 从机电池的控制台会明确说明，不应答资料卡的模块在*读数*页面上标出。已在电脑上测试，未在电路板上试过。
* **指出没有结束的网页请求:** 同一请求持续 20 秒后,日志会记下它以及当时的内部内存,即使面板没有响应,健康报告也会把它送到服务器;耗时 5 秒以上的请求记为警告。已在电脑上测试,未在电路板上试过。
* **电池阈值与系统电量：**单体电压、单体压差和温度的阈值是节点设置（默认 2.80 / 3.00 / 3.55 / 3.65 V、50 / 100 mV、0 / 50 °C）；整个系统的荷电状态按容量加权，若有电池组未给出容量则不给数值。
* **Pylontech 电池**（US2000、US3000、US5000）：控制台的 `pwr` 表（每个模块的电压、电流、温度和电量）、`bat <n>`（每个电芯的电压和温度）以及 `info <n>`（型号、剩余和满容量、循环次数），汇总为一个电池组及其总容量和能量，还有带两项校验的 RS485 帧。这些格式是凭对公开控制台的记忆写成的，不同固件可能不同。各列按表头名称查找（包括带 Id 列、MosTempr 和 SysAlarm.St 的 US5000 V2.3 格式），剩余电量和均衡来自 `bat`，型号、额定容量和循环次数来自 `info` 和 `stat`，只询问一次并保留半小时。将端口设为“RS485 frames”（默认关闭）时，通过 RS485 读取整组电池的模拟量和主模块的充电限值，仅读取；未在电池或电路板上试验。
* **Pylontech 模块自述的信息：** 型号、电路板和软件版本、电芯数量和允许的电流、寿命计数器（`stat`）、每个电芯的健康状态（`soh`，标出异常的一个），以及其事件日志的最新条目，保护名称与控制台打印的完全一致。控制台只读，管理员可以把端口收到的内容下载为文本文件。
* **节点的消息**（`armor/solar/<节点>/<设备>/state`，每台逆变器或电池组一条），在 ARMOR-COMMON 中以模式和一致性向量定义；各端口生成的内容会对照它们检查。
* **ANT-BMS 电池**（自制电池组上的黑色板，7S 至 32S），3.3 V UART，19200 波特：支持其固件的两种协议（节点先用一种询问，无应答再用另一种，并保持在有应答的那种），读取电芯、温度、荷电状态、电流、容量以及 MOSFET 和均衡器状态，并用在四种真实型号上抓取的帧做了验证。只读：其写入命令可能在带载时断开电池。端口页面上的按钮还可读取 BMS 的型号、版本以及 56 项保护和均衡设置（新协议，只读）。
* **通过蓝牙用手机配置：** 与雷达节点相同的通道。ARMOR 应用会以 `ARMOR-XXXXXX` 找到节点，并使用面板的用户和设置码来设置其名称、Wi-Fi、地址、代理和蓝牙模式（[协议](docs/BLE_PROVISIONING.md)）。除非另行设置，它只在节点还没有用户时监听。无线部分从未在电路板上运行过。
* **带多路复用器的底板（*mux* 配置）：** 三个硬件 UART，每个前面有一个 74HC4052，为最多八个端口（分为 4、2、2 三组）轮流使用各自的线路；每个端口有自己的速度和极性，并通过 74HC595 为每个端口提供一个指示灯；较高的 Pylontech 电池堆的电芯可以轮流读取。对标准方言的逆变器，**第二路光伏输入**（`QPIGS2`）和**并联系统的单元**（`QPGS`）是可选的读数。以上均未在电路板上运行过。
* **签名的无线更新：**节点只会从 GitHub 安装 SHA-256 匹配且带有维护者有效 Ed25519 签名的镜像（公钥在固件中，私钥从不离开维护者）；管理员在面板中手动上传的文件仍然被接受。面板的页面和消息有八种语言。
* **带 PIN 的蓝牙配对：**六位 PIN 由设置码派生，打印在 USB 控制台上并向管理员显示在面板中；手机必须输入它才能写入节点的设置。
* **尚未完成：** ANT-BMS 的蓝牙连接（节点使用更稳定的线缆）、Android 标签页，以及除计数器清零外对真实电池的写入。
* **只有家中才能使用面板：**面板默认只响应私有网络（或所有者列出的网络，如 VPN），拒绝会把保存者自己挡在外面的列表，按人和按地址统计错误密码，并可在服务器代理之后工作，从而无需公开节点就能在家外访问。
* **未知不等于没有：** REVO 逆变器没有警告查询，因此其消息带有 `warnings_known: false`，Studio 会把警告显示为“未知”而不是“无”。
* **可选的与代理加密连接(TLS):** 默认关闭,因此节点仍像以前一样使用未加密的 MQTT。代理页面中的一个开关和一个用于填写本安装自有证书颁发机构证书(PEM,最大 2 KB)的框,会让节点用 `mqtts://` 连接、只信任该机构,并检查代理证书是否为其所到达的地址而签发;不是单个 PEM 证书的内容会被拒绝。已有主机测试覆盖;握手尚未在电路板上运行。
* **健康报告：** 节点大约每分钟发布一次：已运行多久、上次为何重启、可用内存、连接与 Wi-Fi 信号、连接代理的次数以及记录的最后一个错误（`armor/health/<节点>`，即 ARMOR-COMMON 的 `node_health` 契约）。生成它的代码由所有节点共享并在计算机上测试；尚未在开发板上运行。
* **写入 Pylontech 电池（默认关闭）：** 只有定型操作——时钟、计数器和日志、重启、容量、电量重置、限值与保护、输出、序列号、外部存储器，以及带禁用清单的专家控制台——分两步进行（准备，再用一次性令牌执行），操作前后都读取电池，服务密码只保存在节点中，测试使用模拟控制台。尚未在真实电池上试过：见[台架测试计划](docs/BATTERY_BENCH_TEST_PLAN.md)。
* **由服务器控制：** Studio 可以干净地重启节点、将其暂停至多一小时（自动恢复）、让其工作进入待机（无期限，重启后仍保持，节点保持连接并继续应答）、让它显示自己、请求诊断快照，并把它标记为维护中（`armor/control/<节点>/...`，ARMOR-COMMON 的 `node_control` 契约）。每条命令分两步，使用只属于该操作的一次性令牌，只有服务器可以在代理上写入，并且没有恢复出厂设置、擦除或深度睡眠。节点处于暂停或待机时，不向任何电池写入（正在进行的操作仍可取消），并继续读取逆变器和电池。 该代码由所有节点共用，并已在计算机上测试；尚未在电路板上运行过。
* **荒谬的数值会被点名，而不是被隐藏：** 当逆变器发来不可能的数字时，节点会把它限制在合同的上限，并在 `clamped` 中点名，因此服务器会把它显示为不真实；端口的原始转储只在面板正在查看时才生成。
* **无需线缆的诊断：** 在一次不干净的启动之后（崩溃、看门狗、电源跌落、内存分配失败），健康报告会在十分钟内说明原因；崩溃会留下核心转储（core dump），可在面板中查看、下载或删除；已保存的设置会在每次固件安装前被复制，并在更新损坏它们时恢复；管理员还可以通过服务器，用一次性令牌向节点索取诊断包或其日志。
* **可选的已存储机密封存:** 默认关闭(`security.seal_secrets`,或服务器的 `nodes.nvs_encryption`)。开启后,节点保存的密码、令牌、密钥、PIN 和密码哈希会用 ChaCha20-Poly1305 封存,其余内容仍可读取;开启或关闭时会无损重写,即使节点中途停止也不会丢失。不会烧写 eFuse,闪存也不加密:密钥在同一芯片的一个分区中,因此**不能**防范持有电路板的人;在该分区出现之前安装的节点会保持原样,直到用新的分区表重新烧录。""",
      "role": r"""ARMOR-NODE-SOLAR 是住宅太阳能设备与家族之间的网关。它通过最多十个串口读取逆变器和电池，并把读到的内容发布给 [ARMOR-SERVER](https://github.com/JuanenRac/ARMOR-SERVER)，由后者保存历史、合计和报警；[ARMOR-STUDIO](https://github.com/JuanenRac/ARMOR-STUDIO) 的*逆变器*和*电池*菜单以及 [ARMOR-ANDROID-CONTROL](https://github.com/JuanenRac/ARMOR-ANDROID-CONTROL) 的太阳能界面显示这些内容。它只读取：从不向任何设备写入设置。

| 名称 | 方式 | 用途 |
|---|---|---|
| ARMOR-SERVER | MQTT `armor/solar/<node>/<device>/state` | 每个逆变器或电池组接收一条消息；下达电池维护命令 |
| ARMOR-STUDIO | 菜单、面板链接 | 显示逆变器和电池并打开节点面板 |
| ARMOR-ANDROID-CONTROL | Bluetooth | 在现场设置节点并显示能源界面 |
| ARMOR-COMMON | 太阳能合约 | 消息按其模式校验；公共固件由此复制 |""",
      "architecture": r"""<p align="center">
  <img src="images/architecture.svg" alt="ARMOR-NODE-SOLAR 的架构：谁调用它、它包含什么、它依赖什么" width="100%">
</p>""",
      "security": r"""| 威胁 | 防御 |
|---|---|
| 明文或编译进固件的密码 | PBKDF2-HMAC-SHA256，10 000 轮；固件中没有密码（没有用户的节点会进入设置）；最多 4 个用户（管理员或查看者），8 到 64 个字符；最多 6 个会话，空闲 30 分钟 |
| 接管刚刷写的节点 | 设置需要启动码：构建时的码（`CONFIG_ARMOR_SETUP_CODE`），或保存在闪存中并显示在 USB 控制台上的随机码；有机群密钥时为 `HMAC-SHA256(密钥, MAC)`；它也是设置用 Wi-Fi 的密钥（WPA2，绝不桥接） |
| 从互联网访问面板 | 默认只响应家庭的私有网络（10/8、172.16/12、192.168/16、169.254/16、127/8，以及某些 VPN 使用的 100.64/10）；设置 `web.admin_sources` 可列出其他 IPv4 地址和网络（8 项，120 个字符）；除公开身份 `GET /api/v1/session` 外，其余一律拒绝；会把保存者自己锁在外面的列表会被拒绝 |
| 通过 HTTP 明文访问面板 | 在 443 端口提供 HTTPS，证书由节点自己生成（自签名、存于闪存，显示 SHA-256 指纹以便比对）；面板可设为 http、https 或两者；会话 Cookie 始终为 HttpOnly 和 SameSite=Strict（TLS 下还有 Secure） |
| 来自 GitHub 的伪造固件 | 只有 SHA-256 匹配且带有维护者密钥有效 Ed25519 签名的镜像才会被安装（`no_checksum`、`no_signature`、`bad_signature`、`checksum_mismatch`、`wrong_firmware`、`not_newer`、`version_mismatch` 会拒绝）；管理员手动上传不做校验：这是明确的限制 |
| 劫持蓝牙设置 | 由设置码派生的 6 位 PIN，显示在 USB 控制台并对管理员可见；手机必须先输入才能写入设置；设置窗口时长为 `CONFIG_ARMOR_BLE_SETUP_MINUTES`（默认 10，范围 1 到 120） |
| 造成危害的远程命令 | 两步操作，使用与该操作绑定的一次性令牌；只有服务器能向代理写入这些主题；暂停最长一小时；远程命令没有恢复出厂、擦除和深度睡眠 |
| 拿到电路板的人读取存储的机密 | 可选（默认关闭，开关为 `security.seal_secrets` 或服务器的 `nodes.nvs_encryption`）：用 ChaCha20-Poly1305 保护密码、令牌、密钥、PIN 和哈希。它不加密闪存也不烧写 eFuse：密钥位于同一芯片的分区中，因此无法防御拿到电路板的人 |
| 与代理的明文连接 | 可选 TLS（`mqtts://`），使用所有者自己的证书颁发机构（PEM 最大 2 KB）并检查名称；默认关闭。握手只在主机测试中运行过，没有在电路板上运行 |
| 因错误或攻击者而写入电池 | 三道锁：节点设置 `battery.write_enabled`（管理员）加电池的服务密码，服务器的 `ARMOR_BATTERY_WRITE=1`，以及代理对 `armor/solar/<节点>/maintenance/command` 和 `.../result` 的访问列表 |
| 被重放或窃取的写入命令 | 两步（先布防，再用一次性令牌执行），布防窗口 120 秒，对同一端口的两次写入间隔 30 秒，10 分钟内失败 3 次则锁定 5 分钟；需要再次输入电池序列号，电池必须空闲且无严重报警，固件镜像保留 30 分钟并经过校验 |
| 向逆变器或 ANT-BMS 写入 | 逆变器（设置会改变住宅的供电方式）和 ANT-BMS（可能在负载下断开电池）的写入命令甚至无法构造 |
| 荒谬的数值被当作真实值显示 | 不可能的数值会被限制在合约上限并在 `clamped` 中列出，服务器据此将其显示为非真实值；REVO 逆变器没有告警查询，所以其消息写 `warnings_known: false`，而不是声称没有告警 |

已在开发板上读取过一台 5 kW 的 PI30 逆变器和 Pylontech 电池，其他逆变器方言尚未读取过；格式依据公开文档和记忆编写，测试中的 ANT-BMS 帧由他人捕获。请阅读 [docs/BATTERY_MAINTENANCE.md](docs/BATTERY_MAINTENANCE.md) 和 [SECURITY.md](SECURITY.md)。""",
      "interfaces": r"""| 部分 | 作用 |
|---|---|
| MQTT | `armor/solar/<节点>/<设备>/state`（每个逆变器或电池组一条消息，类型为 ARMOR-COMMON 合约中的 `inverter` 或 `battery`）、`armor/solar/<节点>/maintenance/{command,result}`、`armor/health/<节点>`（遗嘱）、`armor/control/<id>/{command,result,maintenance}` 和 `armor/control/all/command` |
| 端口 | 10 个串口（3 个硬件 UART 和 7 个模拟 UART，模拟时最高 19200 波特）；每个端口有一个类型：`voltronic`（2400 波特，每 5 秒）、`pylontech`（115200，每 10 秒）、`ant`（19200，每 5 秒）或 `raw`（9600，仅监听，不发布任何内容）；逆变器方言有 `auto`、`pi30`、`revo`、`pi18`；mux 方案有 3 组端口 |
| 查询 | Voltronic：`QPIGS`、`QMOD`、`QPIWS`、`QPIRI`（带 mux 的标准逆变器还有 `QPIGS2`、`QPGS`）；Pylontech 控制台：`pwr`、`bat <n>`、`info <n>`、`stat`、`soh`、事件日志，最多 16 个模块逐个电芯查询 |
| 面板 | 系列共有的路由（`tests/check_routes.py` 检查面板调用的每条路由都存在）加上端口和读数页面；52 个带八种语言文字的错误码（`panel/text.js` 中 891 行）；Studio 的菜单见 [docs/STUDIO_MENUS.md](docs/STUDIO_MENUS.md) |

**每个协议验证到什么程度**（ARMOR-COMMON 的协议表；只有第一级才算在真实设备上读取过）：

| 验证情况 | 协议 |
|---|---|
| 本项目已在真实设备上读取 | `pylontech-console` |
| 能解析他人公开的真实设备抓包；本项目尚未连接过该设备 | `pylontech-rs485`, `ant-bms`, `seplos-rs485` |
| 依据公开文档编写，仅用测试帧验证过 | `pi30`, `pi00`, `pi17`, `pi30-revo`, `pi18`, `pi41`, `pi34`, `modbus-smg2`, `modbus-srne-hybrid`, `modbus-srne-mppt`, `modbus-srne-mppt-table`, `vedirect-mppt`, `vedirect-inverter`, `vedirect-monitor`, `vedirect-monitor-hex`, `pylontech-rs485-system`, `daly-uart`, `jbd`, `jk-rs485`, `modbus-growatt`, `growatt-bms`, `pace-rs485` , `pace-modbus`, `daly-modbus`, `jk-modbus`, `seplos-v3` |""",
      "configuration": r"""| 变量 | 默认值 | 作用 |
|---|---|---|
| `enabled`, `kind`, `name`, `baud`, `rx`, `tx`, `de`, `poll_s`, `modules`, `dialect` | - | 每个端口的设置：是否启用、类型、主题中的设备名、速度（0 = 该类型的默认值）、引脚（以及 RS485 的 DE/RE 引脚）、轮询周期（0 = 该类型的默认值）、模块数和逆变器方言；备用网络最多 3 个，备用代理最多 2 个 |
| `battery.write_enabled` | off | 节点对 Pylontech 电池写入的锁（管理员，使用电池的服务密码，该密码从不离开节点） |
| `CONFIG_ARMOR_BOARD_S3_WIFI` / `_S3_ETH` | wifi | 电路板：ESP32-S3-WROOM-1 N16R8（Wi-Fi，默认）或 Waveshare ESP32-S3-ETH |
| `CONFIG_ARMOR_NODE_ID`, `_SETUP_CODE`, `_FLEET_SECRET`, `_MQTT_*`, `_HEARTBEAT_S`, `_BLE_SETUP_MINUTES`, `_BOOT_FACTORY_RESET` | - | 所有节点共有的设置：名称（为空则为 `armor-` 加 MAC 的最后字节）、设置码（为空则随机）、机群密钥（16 个字符以上，绝不放入仓库）、最初的代理设置、心跳（2 到 300 秒）、蓝牙设置的分钟数（1 到 120）以及用 BOOT 重置（前 30 秒内按 8 秒） |
| `system.login_limit_per_minute` | 30 (0-120) | 面板对所有人锁定登录前每分钟允许的错误密码次数（0 = 无全局限制）；可在 Studio（每个节点上的按钮）或通过 `POST /api/v1/admin/nodes/settings` 读取和修改，面板登录信息只使用一次，绝不保存 |
| `system.gateway_rescue` | on | 固定地址且网络上无任何响应时，在 `system.gateway_rescue_after_s` 秒（300，120 至 3600）后开启救援 Wi-Fi 网络以便修正地址；网关恢复响应后关闭 |
| `security.ota_check_board` | on | 拒绝为另一种电路板（Wi-Fi 或以太网）构建的上传固件；镜像带有所属电路板的标记，节点在接收时读取 |
| `security.ota_require_board_mark` | on | 同时拒绝不带电路板标记的镜像（较旧的固件）；要退回到标记出现之前的版本时请关闭 |""",
      "quickstart": r"""**要求:** 用于主机测试的 C++17 编译器；用于构建镜像的 ESP-IDF 5.5.5 容器；ESP32-S3-WROOM-1 N16R8 或 Waveshare ESP32-S3-ETH。

```bash
cmake -S tests -B build/host && cmake --build build/host && ctest --test-dir build/host   # host tests, -Werror
build/host/emit_poller_samples | python tests/check_samples.py   # what the ports make is accepted by ARMOR-COMMON
tools/build_node.sh generic                       # the image for the N16R8 board in the ESP-IDF container: dist/generic-s3-wifi.bin
tools/build_node.sh generic s3-eth               # the same firmware for the Waveshare ESP32-S3-ETH (Ethernet): dist/generic-s3-eth.bin
node tools/panel_mock.mjs --user admin:adminpass123   # the panel without a board
```

参见[固件指南](docs/NODE_FIRMWARE.md)（开发板、端口、首次启动和台架检查清单）以及[接线说明](docs/NODE_HARDWARE.md)。""",
      "testing": r"""```bash
cmake -S tests -B build/host && cmake --build build/host && ctest --test-dir build/host
python -I tools/armor_ci_validate.py
```

`ctest` 运行 {{fact:ctest_cpp:ARMOR-NODE-SOLAR}} 个主机测试程序和 {{fact:ctest_python:ARMOR-NODE-SOLAR}} 个 Python 检查；主机程序使用 `-Werror` 构建。

Python 检查：八种语言的面板文字、任务、保存路径、受锁保护的蓝牙会话以及面板调用的路由（部分节点还包括 HTTP 状态码或字体字形）

主机测试需要任意 C++17 编译器（Linux、WSL、MSYS2）；网页面板还会在真实浏览器中对着模拟节点（`tools/panel_mock.mjs`、`tools/panel_browser_test.mjs`）进行验证。

`test_clock` 只输出 `ok`，没有计数器；其余每个程序都会报告其检查数。测试用的真实帧在 `tests/pylontech_real.hpp`、`pylontech_us2000_real.hpp`、`pylontech_logs_real.hpp`、`ant_frames.hpp` 和 `battery_bench.hpp` 中。""",
      "build": "`tools/build_node.sh` 在 ESP-IDF 5.5.5 容器中构建镜像，发布版带有镜像、其 SHA-256 和 Ed25519 签名，每块电路板一份；镜像第一次通过 USB-C 写入，之后从面板更新。",
      "troubleshooting": r"""| 现象 | 原因 | 处理 |
|---|---|---|
| 忘记了密码，或节点不再加入网络 | 处于设置状态且 90 秒后仍无地址的节点会开启自己的 Wi-Fi `ARMOR-SETUP-xxxxxx`（打开 `http://192.168.4.1/`） | 要重新开始，请在上电后 30 秒内按住 BOOT 8 秒（会清除设置和用户），或使用面板中的*恢复出厂设置* |
| 需要固定地址，或填错了地址 | 所有开发板都可在*网络*页面或首次设置画面选择 DHCP 或固定地址（掩码、网关、DNS）；重启后生效，填错的地址不会自行修复 | 如果节点自带的 Wi-Fi 网络已开启，请连接它；否则等待几分钟，连接救援网络 `ARMOR-SETUP-xxxxxx`（密码为设置码，不会清除任何内容），打开 `http://192.168.4.1/` 修正；最后的办法是按住 BOOT（见上一行） |
| 来自 GitHub 的更新被拒绝 | 发布版缺少校验和或签名，或二者不匹配（`e_no_checksum`、`e_no_signature`、`e_checksum_mismatch`、`e_bad_signature`），没有适用于此电路板的镜像（`e_no_asset_for_board`），或属于另一个项目（`e_wrong_firmware`） | 节点未发生任何变化；请重试，或由管理员手动上传文件 |
| 对电池的写入被拒绝并带有代码 | `serial_mismatch`、`not_pylontech`、`no_battery`、`unknown_model`、`not_idle`、`critical_alarm`、`busy`、`cooldown`、`locked`、`not_armed`、`bad_token`、`expired`、`disabled`、`image_missing`、`image_mismatch` 等：节点拒绝任何与已布防操作不完全一致的内容 | 查看结果中的代码，修复原因后重新布防该操作（见 [docs/BATTERY_MAINTENANCE.md](docs/BATTERY_MAINTENANCE.md)） |
| 端口没有发布任何内容 | 端口已关闭，类型为 `raw`（仅监听），速度或引脚与设备不符，或设备没有响应 | 检查端口设置和接线（见 [docs/NODE_HARDWARE.md](docs/NODE_HARDWARE.md)）；面板在查看某个端口时会显示其原始转储 |""",
      "structure": structure("zh", "ARMOR-NODE-SOLAR"),
      "roadmap": r"""**目前已知的限制**

* Voltronic、Pylontech 和 ANT-BMS 的帧、校验和与读数已对照文档中的帧和录制样本进行检查；已在电路板上读取过 Pylontech 电池和一台逆变器。
* 网页面板已在开发板上使用过，也在浏览器中对节点的模拟进行测试。
* 已在电路板上试过：读取 Pylontech 电池和一台 5 kW 的 PI30 逆变器（RS232）、Wi-Fi、ESP32-S3-ETH 板、MQTT、网页面板、无应答端口检测以及一次网络更新。对电池试过的唯一写入是计数器清零。
* 设置码、限制错误密码次数的登录、蓝牙 PIN 和签名更新已在主机上测试；没有经过独立审查。
* 哈希与 Ed25519 签名检查以及回滚逻辑在主机上通过；已在电路板上完成过一次网络更新。
* 对 Pylontech 电池的写入默认关闭；在真实电池上只试过计数器清零，其余只对照模拟器测试过。

**下一步**

* 试验其他逆变器方言、ANT-BMS 的蓝牙连接（目前使用线缆）、三到四个电池包的电池组以及对电池的其他写入。""",
    },
  },
  "pt": {
    "tagline": "Nó de ligação solar: lê inversores e baterias através de até dez portas série (firmware ESP32-S3, o seu painel web e a biblioteca de protocolos)",
    "honest": "O firmware compila no contentor ESP-IDF 5.5.5, o seu núcleo (as definições, a troca com cada tipo de equipamento, a aritmética da UART emulada, o canal Bluetooth, as verificações de versão e assinatura: 33 000+ verificações em {{fact:ctest_cpp:ARMOR-NODE-SOLAR}} programas de teste) é testado num computador com equipamentos de substituição, as mensagens que produz são aceites pelo ARMOR-COMMON e o painel foi exercitado num navegador contra um nó de substituição. **Numa placa real leu baterias Pylontech pelas suas portas e um inversor PI30 de 5 kW por RS232, serviu Wi-Fi, MQTT e o painel web, funcionou na placa ESP32-S3-ETH e foi atualizado pela rede, e as baterias veem-se com todas as células no ARMOR-STUDIO e na app do telemóvel.** Tirando a reposição a zero dos contadores de uma bateria, ordenada no ecrã solar, não se escreveu nada em nenhuma bateria; o resto não está confirmado em hardware. As tramas ANT-BMS dos seus testes foram capturadas por outras pessoas nas suas próprias unidades: este projeto ainda não leu nenhuma por si.",
    "glance": [
      [
        "Função",
        "Nó de campo solar para ESP32-S3: inversores e baterias (família: Field Nodes, pai: ARMOR-COMMON)",
      ],
      [
        "Tecnologia",
        "C++17, ESP-IDF 5.5.5, ESP32-S3",
      ],
      [
        "Testes",
        "{{fact:ctest_cpp:ARMOR-NODE-SOLAR}} programas de anfitrião e {{fact:ctest_python:ARMOR-NODE-SOLAR}} em Python (`ctest`)",
      ],
      [
        "Equipamentos",
        "Inversores Voltronic / MPP Solar, baterias Pylontech, ANT-BMS; 10 portas série",
      ],
      [
        "Funciona em",
        "ESP32-S3-WROOM-1 N16R8 ou Waveshare ESP32-S3-ETH; testes de anfitrião em qualquer computador",
      ],
      [
        "Em hardware real",
        "Leitura de baterias Pylontech e de um inversor PI30 de 5 kW, Wi-Fi, a placa ESP32-S3-ETH, MQTT, painel web e uma atualização pela rede. Escrita nas baterias: apenas a reposição dos contadores. Nível de evidência: apenas bancada (uma placa na bancada do autor); não comprovado em campo",
      ],
      [
        "Licença",
        "GPL-3.0-or-later",
      ],
    ],
    "status": {
      "software": "O firmware compila no contentor ESP-IDF 5.5.5 para as duas placas (Wi-Fi e Ethernet).",
      "tests": "Passam 33.000+ verificações em {{fact:ctest_cpp:ARMOR-NODE-SOLAR}} programas de anfitrião (`ctest`): as definições, a troca com cada tipo de equipamento, a UART emulada, o canal Bluetooth e as verificações de versão.",
      "protocols": "As tramas, somas de verificação e leituras Voltronic, Pylontech e ANT-BMS são verificadas contra as tramas documentadas e amostras gravadas; numa placa foram lidas baterias Pylontech e um inversor.",
      "ui": "O painel web foi usado numa placa e é também exercitado num navegador contra uma simulação do nó.",
      "hardware": "Testado numa placa: leitura de baterias Pylontech e de um inversor PI30 de 5 kW por RS232, Wi-Fi, a placa ESP32-S3-ETH, MQTT, painel web, a deteção de porta muda e uma atualização pela rede. A única escrita testada numa bateria é a reposição dos contadores.",
      "security": "O código de configuração, o acesso com limite de palavras-passe erradas, o PIN Bluetooth e as atualizações assinadas estão testados no anfitrião; não houve revisão independente.",
      "updates": "As verificações de hash e assinatura Ed25519 e a lógica de reversão passam no host; foi feita uma atualização pela rede numa placa.",
      "writing": "A escrita nas baterias Pylontech está desativada por predefinição; numa bateria real só se experimentou a reposição dos contadores, o resto apenas contra um simulador.",
      "integration": "As mensagens do nó são validadas contra os esquemas partilhados e os vetores de conformidade do ARMOR-COMMON. O seu cliente MQTT é exercitado contra um Mosquitto real nos testes, e o MQTT foi experimentado numa placa.",
      "docs": "Oito idiomas, o guia do firmware, as notas de cablagem e o registo de alterações estão atualizados.",
    },
    "docs": [
      "[Firmware do nó](docs/NODE_FIRMWARE.md): a placa, as portas, o primeiro arranque e a lista de verificação da bancada",
      "[Cablagem](docs/NODE_HARDWARE.md), [protocolos](docs/PROTOCOLS.md) e [mensagens](docs/SOLAR_MESSAGES.md)",
      "[Manutenção de baterias](docs/BATTERY_MAINTENANCE.md) e o seu [plano de testes de bancada](docs/BATTERY_BENCH_TEST_PLAN.md)",
      "[Menus do Studio](docs/STUDIO_MENUS.md), [testes de bancada](docs/BENCH_TESTS.md), [tabela de compatibilidade](docs/COMPATIBILITY.md), [código de configuração](docs/SETUP_CODE.md) e [provisionamento Bluetooth](docs/BLE_PROVISIONING.md)",
    ],
    "contributing_first": "Antes de um pull request, execute `ctest --test-dir build/host` and `python -I tools/armor_ci_validate.py`: tem de passar. Consulte [CONTRIBUTING.md](CONTRIBUTING.md) e o [código de conduta](CODE_OF_CONDUCT.md).",
    "languages_extra": "",
    "body": {
      "overview": r"""* **Duas placas, um só firmware:** um ESP32-S3-WROOM-1 N16R8 em Wi-Fi (o predefinido) e a Waveshare ESP32-S3-ETH no seu cabo Ethernet (DHCP ou um endereço fixo; a sua própria rede Wi-Fi mantém-se para lhe chegar a partir de um telemóvel). A imagem escolhe-se ao compilar (`tools/build_node.sh generic s3-wifi` ou `generic s3-eth`); a tabela de pinos, os pinos predefinidos das portas e a forma de entrada seguem a placa, e uma imagem só serve para a sua própria placa. Ambas compilam e estão testadas em anfitrião; a de Wi-Fi já correu numa placa, a de Ethernet não foi experimentada.
* **O firmware do nó** (ESP32-S3-WROOM-1 N16R8 em Wi-Fi, ou a Waveshare ESP32-S3-ETH no seu cabo): dez portas série, três UART de hardware e sete emuladas (até 19200 baud), cada uma independente e cada uma a ler um inversor, uma bateria ou um monitor em bruto, de modo que um nó pode ler só inversores, só baterias ou uma mistura.
* **O painel web do nó,** também o dos nós de radar: configuração com um código mostrado na consola USB, início de sessão e utilizadores, Wi-Fi (estação e ponto de acesso), broker, atualização pelo ar com retrocesso, registo, HTTPS, e as páginas das portas (com o que cada uma ouve, para protocolos ainda não descodificados) e das leituras, em oito idiomas.
* **Página de leituras do painel:** todo o sistema somado, uma secção por porta e um cartão por bateria com as suas 15 ou 16 células em barras coloridas conforme a tensão, estado de carga, corrente, temperaturas, saúde e um piscar suave perante um alarme. As leituras são pedidas porta a porta e os dados das portas ficam na memória externa, para que quatro pilhas de baterias deixem livre a memória interna (verificado apenas no anfitrião).
* **Inversores Voltronic / MPP Solar** (Axpert, PIP, InfiniSolar e clones), RS232 a 2400 baud: as tramas e o seu CRC, e as leituras `QPIGS` (rede, saída, bateria, FV, bits de estado), `QMOD` (modo), `QPIWS` (avisos e avarias por nome) e `QPIRI` (valores nominais). Só se podem construir comandos de leitura: uma definição muda a forma como a casa é alimentada. Três dialetos, escolhidos na porta ou encontrados por ela (*auto*): PI30, REVO (outro `QPIGS`, respostas com soma de controlo) e PI18 (`^P005GS`: InfiniSolar V, LV5048, SunGoldPower), só de leitura.
* **Outros protocolos, um só catálogo:** inversores e carregadores Modbus (EASun SMG II, SRNE), placas de bateria DALY, JBD e JK, Victron VE.Direct e as variantes PI41 e PI34 da família Voltronic, cada um com o seu tipo de porta ([protocolos](docs/PROTOCOLS.md)). Escritos a partir dos documentos públicos e experimentados apenas num computador. Um inversor que nunca responde ao modo ou aos avisos é lido na mesma, e a vista em bruto de uma porta mostra o que foi enviado e o último erro. Uma porta Modbus também pode ler um controlador de carga a partir de uma tabela de registos («SRNE MPPT (register table)», desligado por omissão; não experimentado num controlador).
* **Baterias por Modbus RTU, Seplos e Growatt:** baterias PACE, DALY, JK e Seplos V3 (apenas as funções 03 e 04, registos de documentos públicos), telemetria Seplos 2.0 e inversores Growatt (registos de entrada). O nó apenas os lê; nenhum destes equipamentos foi ligado (apenas simulador).
* **Sondar uma porta muda:** um diagnóstico lançado no painel que percorre velocidades, formatos e polaridades só com perguntas de leitura (nunca uma ordem de escrita), guarda cada byte enviado e recebido e distingue um eco de uma resposta e do silêncio. A deteção de porta muda foi experimentada numa placa.
* **Dyness B4850 / Turbo Energy no seu modo Growatt (só leitura):** uma bateria com os interruptores DIP no modo "Growatt SPF over RS485" ignora toda a pergunta Pylontech, por isso o nó tem um controlador próprio, `growatt-bms` (uma variante da porta Pylontech: 9600 baud 8N1, endereços de 1 a 16, apenas a função `0x03` de Modbus RTU; a função `0x10` nunca é construída). Lê os registos `0x0010` a `0x001F` e, se a bateria os responder, `0x0020` a `0x002F`: estado de carga, tensão, corrente, temperatura, limites de carga e descarga, capacidade, ciclos, estado de saúde, estado, palavras de erro, aviso e erro alargado pelo nome e os extremos das células, enviados ao servidor, ao Studio e ao ecrã na mesma mensagem de bateria das outras baterias Pylontech. O painel oferece-o como "Dyness B4850 / Turbo Energy (RS485, modo Growatt)" na lista de marcas e no perfil RS-485 (endereço 1, 9600 baud), e a sonda de porta também faz as perguntas do BMS Growatt (escravos 0 a 16, a 9600 e 19200 baud). A unidade da corrente máxima de carga, o sinal da corrente e os bits do estado de saúde são leituras do documento público, que não as esclarece. Testado só com o simulador, não numa bateria: o teste com uma bateria real fica pendente de bancada.
* **O silêncio total diz primeiro para trocar A e B:** quando não volta um único byte em nenhuma combinação (e sem erro de trama), a sonda não distingue uma linha RS-485 com A e B trocados de uma morta, por isso o seu veredicto ("Isto é cablagem, não um protocolo") lista as verificações por esta ordem: trocar A e B (a causa mais frequente), os pinos RJ45 da bateria (Pylontech e Dyness: pino 1 = 485A, pino 2 = GND, pino 3 = 485B, como no manual do fabricante), os interruptores DIP do endereço, que o cabo esteja na porta RS-485 da bateria (não na CAN nem na de ligação), uma só bateria no início e reiniciar a bateria depois de cada alteração. O mesmo texto está no registo da sonda do firmware, no painel (oito línguas) e em [docs/NODE_FIRMWARE.md](docs/NODE_FIRMWARE.md); nenhum protocolo muda. Testado num computador, não numa placa.
* **Uma porta ilegível diz porquê:** a página *Portas* indica se só chegam zeros, se volta a própria pergunta do nó, se os bytes são ilegíveis (velocidade, nível ou polaridade), se outro equipamento escreve texto legível ou se nunca chega uma trama inteira, com a velocidade, os pinos, a polaridade, o número de bytes e os últimos; a consola de uma bateria Pylontech escrava é assinalada como tal, e um módulo que não responde à sua ficha fica marcado na página *Leituras*. Testado num computador; não numa placa.
* **Um pedido web que não termina é assinalado:** após 20 segundos no mesmo pedido, o registo indica-o, com a memória interna nesse momento, e o relatório de estado leva-o ao servidor mesmo que o painel não responda; um pedido de 5 segundos ou mais é um aviso. Testado num computador; não numa placa.
* **Limites da bateria e carga do sistema:** os limites de célula, de diferença entre células e de temperatura são definições do nó (por omissão 2,80 / 3,00 / 3,55 / 3,65 V, 50 / 100 mV, 0 / 50 °C), e o estado de carga de todo o sistema é ponderado pela capacidade, sem valor quando um conjunto não indica a sua.
* **Baterias Pylontech** (US2000, US3000, US5000): a tabela `pwr` da consola (tensão, corrente, temperaturas e estado de carga de cada módulo), `bat <n>` (a tensão e temperatura de cada célula) e `info <n>` (modelo, capacidade restante e total, ciclos), resumidas como um só conjunto com a sua capacidade e energia totais, e a trama RS485 com as suas duas verificações. Os formatos estão escritos de memória da consola pública e podem diferir entre firmwares. As colunas encontram-se pelos nomes do cabeçalho (o formato do US5000 V2.3 com as suas colunas Id, MosTempr e SysAlarm.St incluídas), a carga restante e o equilíbrio vêm de `bat`, e o modelo, a capacidade nominal e os ciclos de `info` e `stat`, pedidos uma vez e guardados durante meia hora. Com a porta em «RS485 frames» (desligado por omissão), os valores analógicos de toda a pilha e os limites de carga do mestre são lidos por RS485, só leitura; não experimentado numa bateria nem numa placa.
* **O que um módulo Pylontech diz de si mesmo:** o seu modelo e as versões da sua placa e do seu software, as suas células e a corrente que admite, os contadores da sua vida (`stat`), a saúde de cada célula (`soh`, marcando a anormal) e a entrada mais recente do seu registo de eventos, com os nomes das proteções tal como a consola os imprime. A consola só lê, e um administrador pode descarregar como ficheiro de texto o que uma porta ouviu.
* **As mensagens do nó** (`armor/solar/<node>/<device>/state`, uma por inversor ou conjunto de baterias), definidas no ARMOR-COMMON com esquemas e vetores de conformidade; o que as portas produzem verifica-se contra elas.
* **Baterias ANT-BMS** (as placas pretas de baterias caseiras, 7S a 32S), UART de 3,3 V a 19200 baud: os dois protocolos do seu firmware (o nó pergunta num e depois no outro e fica com o que responde), com as células, temperaturas, estado de carga, corrente, capacidades e os estados dos MOSFET e do equilibrador, verificados contra tramas capturadas em quatro modelos reais. Só leitura: os seus comandos de escrita podem desligar uma bateria em carga. Um botão na página das portas lê também o modelo, a versão e as 56 definições de proteção e equilíbrio do BMS (protocolo mais recente), só de leitura.
* **Configuração a partir de um telemóvel por Bluetooth,** o mesmo canal que o do nó de radar: a aplicação ARMOR encontra o nó como `ARMOR-XXXXXX` e define o seu nome, Wi-Fi, endereço, broker e modo Bluetooth com os utilizadores do painel e o código de configuração ([o protocolo](docs/BLE_PROVISIONING.md)). Só escuta enquanto o nó não tem utilizador, a menos que se diga o contrário. O lado de rádio nunca correu numa placa.
* **A placa base com multiplexadores (o perfil *mux*):** três UART de hardware, cada uma atrás de um 74HC4052, servem até oito portas em grupos de 4, 2 e 2 que se revezam na sua linha, cada porta com a sua própria velocidade e polaridade, e um LED por porta através de um 74HC595; as células de um conjunto Pylontech alto podem ler-se em rotação. Para um inversor no dialeto padrão, a **segunda entrada FV** (`QPIGS2`) e as **unidades de um sistema em paralelo** (`QPGS`) são leituras opcionais. Nada disto correu numa placa.
* **Atualizações pelo ar assinadas:** o nó só instala do GitHub uma imagem cujo SHA-256 coincide e que leva uma assinatura Ed25519 válida do responsável (a chave pública está no firmware, a privada nunca sai do responsável); um ficheiro carregado à mão por um administrador no painel continua a ser aceite. As páginas e mensagens do painel estão em oito idiomas.
* **Emparelhamento Bluetooth com PIN:** o PIN de seis dígitos deriva do código de configuração, é impresso na consola USB e mostrado a um administrador no painel; o telemóvel tem de o introduzir antes de poder escrever as definições do nó.
* **Ainda não:** a ligação Bluetooth do ANT-BMS (o nó usa o cabo, o mais estável dos dois) e escritas numa bateria real além da reposição dos contadores.
* **Só a casa pode usar o painel:** o painel responde por omissão à rede privada (ou às redes que o dono indicar, como uma VPN), recusa uma lista que deixaria de fora quem a guarda, conta as palavras-passe erradas por pessoa e por endereço e funciona atrás do proxy do servidor para ser alcançado de fora de casa sem publicar o nó.
* **Desconhecido não é nenhum:** um inversor REVO não tem consulta de avisos, por isso a sua mensagem leva `warnings_known: false` e o Studio mostra os avisos como desconhecidos em vez de "nenhum".
* **Ligação cifrada opcional ao broker (TLS):** desativada por predefinição, por isso o nó fala MQTT sem cifra como antes. Um interruptor e uma caixa para o certificado da autoridade própria da instalação (PEM, no máximo 2 KB) na página Broker fazem-no ligar-se com `mqtts://`, confiar só nessa autoridade e verificar que o certificado do broker foi feito para o endereço alcançado; o que não for um único certificado PEM é recusado. Coberto por testes no computador; o handshake ainda não foi executado numa placa.
* **Relatório de saúde:** cerca de uma vez por minuto o nó publica há quanto tempo está ligado e porque reiniciou da última vez, a memória livre, a ligação e o sinal Wi-Fi, quantas vezes se ligou ao broker e o último erro que registou (`armor/health/<nó>`, o contrato `node_health` do ARMOR-COMMON). O código que o constrói é partilhado por todos os nós e testado num computador; nunca correu numa placa.
* **Escrita em baterias Pylontech (desligada por omissão):** só operações tipificadas - relógio, contadores e registos, reinício, capacidade, a reposição do nível de carga, limites e proteções, saídas, número de série, memória externa e uma consola de especialista com lista de bloqueio - em dois passos (preparar e executar com um token de uso único), lendo a bateria antes e depois, com a palavra-passe de serviço guardada só no nó e uma consola simulada para os testes. Não experimentado numa bateria real: veja o [plano de testes de bancada](docs/BATTERY_BENCH_TEST_PLAN.md).
* **Controlo a partir do servidor:** o Studio pode reiniciar o nó de forma limpa, pô-lo em pausa até uma hora (retoma sozinho), pôr o seu trabalho em espera (sem fim, mantida nos reinícios, o nó continua ligado e a responder), fazê-lo mostrar-se, pedir um instantâneo de diagnóstico e marcá-lo em manutenção (`armor/control/<nó>/...`, o contrato `node_control` do ARMOR-COMMON). Cada ordem tem dois passos com um token de uso único que pertence a essa operação, só o servidor as pode escrever no broker, e não existe reposição de fábrica, apagamento nem sono profundo. Enquanto o nó está em pausa ou em espera, não escreve em nenhuma bateria (uma operação em curso ainda pode ser cancelada) e continua a ler inversores e baterias. O código é partilhado por todos os nós e testado num computador; ainda não correu numa placa.
* **Os valores absurdos são nomeados, não escondidos:** quando um inversor envia um número impossível, o nó mantém-no no limite do contrato e nomeia-o em `clamped`, pelo que o servidor o mostra como não real; e o despejo em bruto de uma porta só é feito enquanto o painel o está a ver.
* **Diagnóstico sem cabo:** depois de um arranque que não foi limpo (um bloqueio, um watchdog, uma quebra de alimentação, uma reserva de memória falhada), o relatório de saúde diz o motivo durante dez minutos; uma falha deixa o seu core dump para ver, descarregar ou apagar a partir do painel; as definições guardadas são copiadas antes de cada instalação de firmware e recuperadas se uma atualização as danificar; e um administrador pode pedir ao nó, através do servidor, um pacote de diagnóstico ou o seu registo com um token de utilização única.
* **Selagem opcional dos segredos guardados:** desativada por predefinição (`security.seal_secrets`, ou `nodes.nvs_encryption` do servidor). Ativada, as palavras-passe, os tokens, as chaves, os PIN e os hashes de palavras-passe que o nó guarda ficam selados com ChaCha20-Poly1305 e tudo o resto continua legível; ativá-la ou desativá-la reescreve-os sem perder nada, mesmo que o nó pare a meio. Não se queima nenhum eFuse nem se cifra a flash: a chave está numa partição do mesmo chip, pelo que **não** protege contra quem tenha a placa, e um nó instalado antes dessa partição mantém os segredos como estavam até ser gravado com a nova tabela de partições.""",
      "role": r"""O ARMOR-NODE-SOLAR é a porta de ligação entre o equipamento solar da casa e a família. Lê inversores e baterias por até dez portas série e publica o que lê para o [ARMOR-SERVER](https://github.com/JuanenRac/ARMOR-SERVER), que guarda o histórico, os totais e os alarmes; os menus *Inversores* e *Baterias* do [ARMOR-STUDIO](https://github.com/JuanenRac/ARMOR-STUDIO) e o ecrã Solar do [ARMOR-ANDROID-CONTROL](https://github.com/JuanenRac/ARMOR-ANDROID-CONTROL) mostram-no. Só lê: nunca escreve uma definição em nenhum equipamento.

| Nome | Como | Para quê |
|---|---|---|
| ARMOR-SERVER | MQTT `armor/solar/<node>/<device>/state` | Recebe uma mensagem por inversor ou pilha de baterias; ordena a manutenção de uma bateria |
| ARMOR-STUDIO | menus, ligação ao painel | Mostra inversores e baterias e abre o painel do nó |
| ARMOR-ANDROID-CONTROL | Bluetooth | Configura o nó no terreno e mostra os ecrãs de energia |
| ARMOR-COMMON | contrato solar | As mensagens são verificadas com os seus esquemas; o firmware comum é copiado dele |""",
      "architecture": r"""<p align="center">
  <img src="images/architecture.svg" alt="Arquitetura de ARMOR-NODE-SOLAR: quem o chama, o que contém e de que depende" width="100%">
</p>""",
      "security": r"""| Ameaça | Defesa |
|---|---|
| Palavras-passe em claro ou compiladas | PBKDF2-HMAC-SHA256 com 10 000 rondas; nenhuma palavra-passe no firmware (um nó sem utilizador entra em configuração); no máximo 4 utilizadores (admin ou visualizador) e de 8 a 64 caracteres; no máximo 6 sessões, 30 minutos de inatividade |
| Tomar um nó acabado de gravar | A configuração exige um código de arranque: o da compilação (`CONFIG_ARMOR_SETUP_CODE`) ou um aleatório guardado na flash e mostrado na consola USB; com segredo de frota é `HMAC-SHA256(segredo, MAC)`; é também a chave do Wi-Fi de configuração (WPA2, nunca em ponte) |
| O painel alcançado a partir da internet | Responde por omissão às redes privadas de uma casa (10/8, 172.16/12, 192.168/16, 169.254/16, 127/8 e 100.64/10 onde vivem algumas VPN); a definição `web.admin_sources` lista outros endereços e redes IPv4 (8 entradas, 120 caracteres); tudo o que está fora é recusado exceto a identidade pública `GET /api/v1/session`; uma lista que deixaria de fora quem a guarda é rejeitada |
| O painel em claro por HTTP | HTTPS no 443 com um certificado que o nó cria sozinho (autoassinado, na flash, impressão digital SHA-256 visível para comparar); o painel pode ser http, https ou ambos; o cookie de sessão é sempre HttpOnly e SameSite=Strict (e Secure por TLS) |
| Um firmware falso do GitHub | Uma imagem só se instala com um SHA-256 coincidente e uma assinatura Ed25519 válida feita com a chave do mantenedor (`no_checksum`, `no_signature`, `bad_signature`, `checksum_mismatch`, `wrong_firmware`, `not_newer`, `version_mismatch` recusam-na); um envio manual por um administrador não é verificado: um limite explícito |
| Sequestro da configuração Bluetooth | Um PIN de 6 dígitos derivado do código de configuração, visível na consola USB e ao administrador; o telemóvel tem de o introduzir antes de escrever definições; a janela dura `CONFIG_ARMOR_BLE_SETUP_MINUTES` (10 por omissão, de 1 a 120) |
| Uma ordem remota que faz mal | Dois passos com um token de uso único ligado a essa operação; só o servidor pode escrever esses tópicos no broker; uma pausa dura uma hora no máximo; não há reposição de fábrica, apagamento nem sono profundo por ordem remota |
| Segredos guardados lidos por quem tem a placa | Opcional (desligado por omissão, interruptor `security.seal_secrets` ou `nodes.nvs_encryption` do servidor): ChaCha20-Poly1305 para palavras-passe, tokens, chaves, PIN e hashes. Não cifra a flash nem queima um eFuse: a chave está numa partição do mesmo chip, por isso não protege contra quem tem a placa |
| A ligação ao broker em claro | TLS opcional (`mqtts://`) com a autoridade própria do dono (PEM até 2 KB) e verificação do nome; desligado por omissão. O handshake só correu em testes de anfitrião, não numa placa |
| Uma bateria escrita por engano ou por um atacante | Três trancas: a definição do nó `battery.write_enabled` (administradores) com a palavra-passe de serviço da bateria, `ARMOR_BATTERY_WRITE=1` do servidor, e a lista de acesso do broker para `armor/solar/<nó>/maintenance/command` e `.../result` |
| Uma ordem de escrita repetida ou roubada | Dois passos (armar, depois executar com um token de uso único), janela de armação de 120 s, 30 s de arrefecimento entre escritas numa porta, 3 falhas em 10 minutos bloqueiam-na 5; o número de série da bateria digita-se de novo, a bateria tem de estar em repouso e sem alarme crítico, e a imagem de firmware guarda-se 30 minutos e verifica-se |
| Escrever num inversor ou num ANT-BMS | Os comandos de escrita de um inversor (uma definição muda como a casa é alimentada) e de um ANT-BMS (pode desligar uma bateria sob carga) nem sequer se podem construir |
| Números absurdos mostrados como reais | Um valor impossível é retido no limite do contrato e nomeado em `clamped`, para o servidor o mostrar como não real; um inversor REVO não tem consulta de avisos, por isso a sua mensagem diz `warnings_known: false` em vez de afirmar que não há avisos |

Numa placa já se leram um inversor PI30 de 5 kW e baterias Pylontech; os outros dialetos de inversor não; os formatos estão escritos a partir de documentos públicos e de memória, e as tramas ANT-BMS dos testes foram capturadas por outras pessoas. Leia [docs/BATTERY_MAINTENANCE.md](docs/BATTERY_MAINTENANCE.md) e [SECURITY.md](SECURITY.md).""",
      "interfaces": r"""| Parte | O que define |
|---|---|
| MQTT | `armor/solar/<nó>/<dispositivo>/state` (uma mensagem por inversor ou pilha de baterias, tipo `inverter` ou `battery` do contrato do ARMOR-COMMON), `armor/solar/<nó>/maintenance/{command,result}`, `armor/health/<nó>` (testamento), `armor/control/<id>/{command,result,maintenance}` e `armor/control/all/command` |
| Portas | 10 portas série (3 UART de hardware e 7 emuladas, até 19200 baud se emuladas); por porta um tipo: `voltronic` (2400 baud, a cada 5 s), `pylontech` (115200, a cada 10 s), `ant` (19200, a cada 5 s) ou `raw` (9600, só escuta, não publica nada); dialetos de inversor `auto`, `pi30`, `revo`, `pi18`; o perfil mux tem 3 grupos de portas |
| Consultas | Voltronic: `QPIGS`, `QMOD`, `QPIWS`, `QPIRI` (e `QPIGS2`, `QPGS` num inversor padrão com o mux); consola Pylontech: `pwr`, `bat <n>`, `info <n>`, `stat`, `soh`, registo de eventos, até 16 módulos pedidos célula a célula |
| Painel | As rotas da família (`tests/check_routes.py` verifica que toda a rota que o painel chama existe) mais as páginas de portas e leituras; 52 códigos de erro com texto em oito línguas (891 linhas em `panel/text.js`); os menus do Studio estão em [docs/STUDIO_MENUS.md](docs/STUDIO_MENUS.md) |

**Até onde cada protocolo está provado** (a tabela de protocolos do ARMOR-COMMON; só o primeiro nível conta como lido em equipamento real):

| Prova | Protocolos |
|---|---|
| Lido em equipamento real por este projeto | `pylontech-console` |
| Descodifica uma captura de equipamento real publicada por outra pessoa; este projeto não o ligou | `pylontech-rs485`, `ant-bms`, `seplos-rs485` |
| Escrito a partir de documentos públicos, experimentado apenas com tramas de teste | `pi30`, `pi00`, `pi17`, `pi30-revo`, `pi18`, `pi41`, `pi34`, `modbus-smg2`, `modbus-srne-hybrid`, `modbus-srne-mppt`, `modbus-srne-mppt-table`, `vedirect-mppt`, `vedirect-inverter`, `vedirect-monitor`, `vedirect-monitor-hex`, `pylontech-rs485-system`, `daly-uart`, `jbd`, `jk-rs485`, `modbus-growatt`, `growatt-bms`, `pace-rs485` , `pace-modbus`, `daly-modbus`, `jk-modbus`, `seplos-v3` |""",
      "configuration": r"""| Variável | Predefinição | O que define |
|---|---|---|
| `enabled`, `kind`, `name`, `baud`, `rx`, `tx`, `de`, `poll_s`, `modules`, `dialect` | - | As definições de cada porta: ativada ou não, o tipo, o nome do dispositivo no tópico, a velocidade (0 = a do tipo), os pinos (e o pino DE/RE de um RS485), o período de consulta (0 = o do tipo), o número de módulos e o dialeto do inversor; no máximo 3 redes de reserva e 2 brokers de reserva |
| `battery.write_enabled` | off | A tranca do nó para escrever numa bateria Pylontech (administradores, com a palavra-passe de serviço da bateria, que nunca sai do nó) |
| `CONFIG_ARMOR_BOARD_S3_WIFI` / `_S3_ETH` | wifi | A placa: ESP32-S3-WROOM-1 N16R8 por Wi-Fi (predefinição) ou a Waveshare ESP32-S3-ETH |
| `CONFIG_ARMOR_NODE_ID`, `_SETUP_CODE`, `_FLEET_SECRET`, `_MQTT_*`, `_HEARTBEAT_S`, `_BLE_SETUP_MINUTES`, `_BOOT_FACTORY_RESET` | - | As definições que todos os nós partilham: o nome (vazio dá `armor-` e os últimos bytes do MAC), o código de configuração (vazio: aleatório), o segredo de frota (16+ caracteres, nunca no repositório), as primeiras definições do broker, o batimento (de 2 a 300 s), os minutos de configuração Bluetooth (de 1 a 120) e a reposição com BOOT (8 s nos primeiros 30 s) |
| `system.login_limit_per_minute` | 30 (0-120) | Palavras-passe erradas por minuto antes de o painel bloquear o início de sessão a todos (0 = sem limite global); lê-se e altera-se no Studio (um botão em cada nó) ou com `POST /api/v1/admin/nodes/settings`, onde o acesso ao painel é usado uma vez e nunca guardado |
| `system.gateway_rescue` | on | Com endereço fixo e sem nada que responda na rede, abrir a rede Wi-Fi de recurso após `system.gateway_rescue_after_s` segundos (300, de 120 a 3600) para corrigir o endereço; fecha quando a gateway voltar a responder |
| `security.ota_check_board` | on | Recusar um firmware enviado feito para a outra placa (Wi-Fi ou Ethernet); a imagem leva uma marca da sua placa que o nó lê enquanto chega |
| `security.ota_require_board_mark` | on | Recusar também uma imagem sem marca de placa (um firmware antigo); desligue para voltar a uma versão feita antes das marcas |""",
      "quickstart": r"""**Requisitos:** um compilador C++17 para os testes de anfitrião; o contentor ESP-IDF 5.5.5 para compilar a imagem; uma ESP32-S3-WROOM-1 N16R8 ou uma Waveshare ESP32-S3-ETH.

```bash
cmake -S tests -B build/host && cmake --build build/host && ctest --test-dir build/host   # host tests, -Werror
build/host/emit_poller_samples | python tests/check_samples.py   # what the ports make is accepted by ARMOR-COMMON
tools/build_node.sh generic                       # the image for the N16R8 board in the ESP-IDF container: dist/generic-s3-wifi.bin
tools/build_node.sh generic s3-eth               # the same firmware for the Waveshare ESP32-S3-ETH (Ethernet): dist/generic-s3-eth.bin
node tools/panel_mock.mjs --user admin:adminpass123   # the panel without a board
```

Veja o [guia do firmware](docs/NODE_FIRMWARE.md) (a placa, as portas, o primeiro arranque e a lista de verificação de bancada) e as [notas de ligação](docs/NODE_HARDWARE.md).""",
      "testing": r"""```bash
cmake -S tests -B build/host && cmake --build build/host && ctest --test-dir build/host
python -I tools/armor_ci_validate.py
```

{{fact:ctest_cpp:ARMOR-NODE-SOLAR}} programas de teste de anfitrião e {{fact:ctest_python:ARMOR-NODE-SOLAR}} verificações Python correm com `ctest`, compiladas com `-Werror`.

Verificações Python: os textos do painel em oito línguas, as tarefas, os caminhos de gravação, a sessão Bluetooth sob o seu bloqueio e as rotas que o painel chama (e, em alguns nós, os códigos HTTP ou os glifos dos tipos de letra)

Os testes de anfitrião precisam de qualquer compilador C++17 (Linux, WSL, MSYS2); o painel web também é exercitado num navegador real contra um nó de substituição (`tools/panel_mock.mjs`, `tools/panel_browser_test.mjs`).

O `test_clock` só imprime `ok` e não tem contador; cada um dos outros programas comunica as suas verificações. As tramas reais dos testes estão em `tests/pylontech_real.hpp`, `pylontech_us2000_real.hpp`, `pylontech_logs_real.hpp`, `ant_frames.hpp` e `battery_bench.hpp`.""",
      "build": "`tools/build_node.sh` compila a imagem no contentor ESP-IDF 5.5.5 e a versão leva a imagem, o seu SHA-256 e a sua assinatura Ed25519, uma por placa; a imagem grava-se por USB-C da primeira vez e depois atualiza-se a partir do painel.",
      "troubleshooting": r"""| Vê | Porque | Faça |
|---|---|---|
| Perdeu a palavra-passe ou o nó já não se liga à rede | Um nó em configuração e sem endereço após 90 s abre o seu próprio Wi-Fi `ARMOR-SETUP-xxxxxx` (abra `http://192.168.4.1/`) | Para recomeçar mantenha BOOT 8 segundos nos primeiros 30 segundos após ligar (apaga definições e utilizadores), ou use *Reposição de fábrica* no painel |
| É preciso um endereço fixo, ou foi escrito um errado | DHCP ou endereço fixo (máscara, porta de ligação, DNS) escolhe-se na página *Rede* ou no primeiro ecrã, em todas as placas; aplica-se após reiniciar, e um endereço errado não se corrige sozinho | Ligue-se à rede Wi-Fi própria do nó se estiver ligada, ou espere alguns minutos pela rede de recurso `ARMOR-SETUP-xxxxxx` (a palavra-passe é o código de configuração; nada é apagado), abra `http://192.168.4.1/` e corrija-o; em último recurso mantenha o botão BOOT (ver a linha acima) |
| Uma atualização do GitHub é recusada | A versão não traz soma de verificação nem assinatura, não coincidem (`e_no_checksum`, `e_no_signature`, `e_checksum_mismatch`, `e_bad_signature`), não traz imagem para esta placa (`e_no_asset_for_board`) ou é de outro projeto (`e_wrong_firmware`) | O nó não mudou; tente de novo ou deixe um administrador enviar o ficheiro à mão |
| Uma escrita numa bateria é recusada com um código | `serial_mismatch`, `not_pylontech`, `no_battery`, `unknown_model`, `not_idle`, `critical_alarm`, `busy`, `cooldown`, `locked`, `not_armed`, `bad_token`, `expired`, `disabled`, `image_missing`, `image_mismatch`...: o nó recusa o que não é exatamente a operação armada | Leia o código no resultado, corrija a causa e arme a operação de novo (veja [docs/BATTERY_MAINTENANCE.md](docs/BATTERY_MAINTENANCE.md)) |
| Uma porta não publica nada | A porta está desligada, o seu tipo é `raw` (só escuta), a velocidade ou os pinos não coincidem com o equipamento, ou o equipamento não responde | Verifique as definições da porta e a cablagem em [docs/NODE_HARDWARE.md](docs/NODE_HARDWARE.md); o painel mostra o despejo bruto de uma porta enquanto a observa |""",
      "structure": structure("pt", "ARMOR-NODE-SOLAR"),
      "roadmap": r"""**Limites conhecidos hoje**

* As tramas, somas de verificação e leituras Voltronic, Pylontech e ANT-BMS são verificadas contra as tramas documentadas e amostras gravadas; numa placa foram lidas baterias Pylontech e um inversor.
* O painel web foi usado numa placa e é também exercitado num navegador contra uma simulação do nó.
* Testado numa placa: leitura de baterias Pylontech e de um inversor PI30 de 5 kW por RS232, Wi-Fi, a placa ESP32-S3-ETH, MQTT, painel web, a deteção de porta muda e uma atualização pela rede. A única escrita testada numa bateria é a reposição dos contadores.
* O código de configuração, o acesso com limite de palavras-passe erradas, o PIN Bluetooth e as atualizações assinadas estão testados no anfitrião; não houve revisão independente.
* As verificações de hash e assinatura Ed25519 e a lógica de reversão passam no host; foi feita uma atualização pela rede numa placa.
* A escrita nas baterias Pylontech está desativada por predefinição; numa bateria real só se experimentou a reposição dos contadores, o resto apenas contra um simulador.

**A seguir**

* Experimentar os outros dialetos de inversor, a ligação Bluetooth do ANT-BMS (hoje usa-se o cabo), bancos de três ou quatro packs e as outras escritas numa bateria.""",
    },
  },
}
