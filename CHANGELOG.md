# Changelog

All notable changes to this project are documented here.

## [Unreleased]

### Changed

- The README sources follow the code in the eight languages: interior zones of an alarm panel follow the entry delay, sabotage warnings are sent while the system is armed, disarming by voice asks for a PIN as delivered, the voice service refuses plain HTTP to another machine unless told otherwise, and ARMOR-HARDWARE carries CERN-OHL-S-2.0 for its designs and GPL-3.0-or-later for its code.
- The README source of ARMOR-NODE-SOLAR-HMI names its two battery orders in the eight languages, calls the third field of a slot label its address, and says how long a PIN session lasts.
- The source of the server README says that the panels have their own origin by default, on the port of the server plus two, and the Japanese and Chinese texts list the two trusted-device settings.
- The capability and interface pages count the shared test vectors there are now.

- The README sources of ARMOR-VOICE-AI, ARMOR-SIMULATOR and ARMOR-SERVER-AI match their code in the eight languages: confirmations and the disarm PIN, the broker option and the network option, five scenarios without a repeated paragraph, the four routes of the observation service and its new settings.

- The README source of ARMOR-NETWORK no longer says the node tries factory logins (it tries only the one given, once), no longer lists the router counters as missing, and documents the router login options.
- The README source of ARMOR-UPDATER says what the updater does today (signed releases by default, where previous versions are kept, refusals, install from a git bundle, new settings) in the eight languages, with its current test count.
- The project catalogue lists ARMOR-STUDIO 0.8.5.0 and ARMOR-DEVOPS 0.8.0.8.

## [0.8.3.5] - README figures and phone app sources brought up to date

### Fixed

- **Figures of the READMEs that had fallen behind:** the test counts of ARMOR-SERVER, ARMOR-DOCS, ARMOR-UPDATER and ARMOR-WATCH are the ones the runners print; the phone apps state the 86 server paths they call; the network message states its conformance vectors from the contract; the numbers of test files that nothing checked are gone.
- **Node test programs registered in a CMake loop are counted one by one**, so the solar node and the solar screen state all their host programs.

### Changed

- **The README source of ARMOR-IOS-CONTROL says what "Remember me" keeps:** the user name only, never the password; in the eight languages, and the current build number.
- **The project catalogue states the current versions:** ARMOR-ANDROID-CONTROL 0.8.2.3, ARMOR-IOS-CONTROL 0.1.9 and ARMOR-WATCH 0.0.9.
- **README sources of the phone apps:** Android says that an alarm still waiting is announced however old it is; iOS lists every permission it asks for, what leaves the phone and its new tests.

## [0.8.3.4] - Catalogue and README sources of the new family versions

### Changed

- The setup code and the PIN shown as an example in `docs/SETUP_CODE.md` are made-up values.
- **Sample data:** the tests and examples use invented names and addresses.
- **Screenshots in the README:** pictures of this repository running on made-up sample data, with a caption in each of the eight languages.
- **More of the family has been tried on the bench:** the capability matrix and the README sources record a node set up from a phone over Bluetooth, orders from Studio and the health report, a signed update on a radar node, a PI30 5 kW inverter, the reset of a battery's counters, the solar node on an ESP32-S3-ETH, the printed enclosures, the updater and the deployment checks.
- Capability matrix: removed test counts that no longer matched the repositories; the Firebase push row and the last-will and signature rows now agree with the rest of the page.
- **What has been proven on real hardware:** the READMEs of the family and the capability matrix are brought in line with the bench: solar node and screen, radar, the boot of the alarm, electrical and wall-panel nodes, the services of the CM5, push notices and the Wear OS watch.
- The project catalogue states ARMOR-NODE-SOLAR-HMI 0.3.6, ARMOR-ANDROID-CONTROL 0.8.2.1 and ARMOR-DOCS 0.8.3.3.
- **The workflows that fetch other repositories try a failed clone again:** up to three attempts with a short wait, so a network hiccup no longer turns the run red. The main workflow is generated again from the shared template.
- The project catalogue, the README sources and the test count of ARMOR-SERVER are brought up to the new versions of the family.

## [0.8.3.3] - Refreshed catalogue, test counts and README sources

- **The measured test counts are refreshed from the runners,** the figures `tools/doc_facts.py` follows: the Python suites of ARMOR-COMMON (819), ARMOR-DEVOPS (798), ARMOR-HARDWARE (200), ARMOR-SERVER-AI (275), ARMOR-SIMULATOR (498), ARMOR-UPDATER (1020), ARMOR-VISION (409), ARMOR-VOICE-AI (351), ARMOR-NETWORK (381), ARMOR-DOCS (627) and the Python checks of ARMOR-WATCH (96), ARMOR-ANDROID-CONTROL (23) and ARMOR-NODE-RADAR.

- **The tool that reads the real number of tests has its own tests,** 51 of them: the exact limits of the source scan of every kind of suite (a test file only, async and indented methods, `TestMain` and `#[test_case]` left out, a name counted once), the Tests row and badge in every language (a number cut at a comma or a dot, Unicode digits, a last line without a line break), the manifest keys (a bool, a float or a text is no count), the commands of a documentation hub that choose the suites, the schema of a report, the line ending kept when a count is written, and the check that fails only on an exactly measured difference.

- **The number of tests in the README source of the web studio is 2386,** the figure the unit test run of its main branch reports, so the eight READMEs of the studio state it again.

- **The README source of the solar touch screen tells how a network update is written,** in the eight languages: the pace of the flash writes (pause and block size set in the build configuration), the breadcrumb of the last step shown after a restart, its new host test and the count of sockets on the Batteries page. It says plainly that this is not tried on a board.

- The project catalogue states ARMOR-UPDATER 0.2.9.

### Changed

- **The code files carry the header of authorship:** the name of the repository and the path of the file, the author with the mail and the licence, in the comment style of each language (comments only, no change of behaviour).

- The name and e-mail of the author are now in the file headers and at the start of the README.

- **The project catalogue states the current versions:** ARMOR-ANDROID-CONTROL 0.8.1.9, ARMOR-COMMON 0.8.3.0, ARMOR-SERVER 0.8.4.6, ARMOR-STUDIO 0.8.4.7, ARMOR-NODE-HMI 0.6.2 and ARMOR-IOS-CONTROL 0.1.6.

- The source of the README files of the server states its current number of automated tests (1685).
- The sources of the generated README files state the current number of automated tests of the server and Studio.

- **The README sources of the solar touch screen tell its new options,** in the eight languages: spoken orders, repeated spoken alarms, silencing a battery notice with the PIN, the charts of the whole bank and the installation page, all off by default and not tried on a board. The measured test counts of ARMOR-SERVER (1678) and ARMOR-STUDIO (2348) replace the old ones, and the project catalogue and the compatibility train carry the versions of this round.

## [0.8.3.2] - Solar and voice README sources and refreshed catalogue

- **The README source of the solar touch screen tells the two new figures of its batteries page,** in the eight languages: how long each bank lasts and which cells are the extremes.
- **The compatibility train eco-2 is opened:** `docs/ecosystem.lock.json`, `docs/COMPATIBILITY.md` and `docs/release_train.json` carry the versions of this round of releases, so the nightly comparison no longer lists repositories that moved on from the train.
- The project catalogue lists the solar touch screen at 0.3.2, so the nightly comparison of the generated catalogue passes again.
- **The README source of the solar node says that it has been shown on the bench only,** in the eight languages: the "On real hardware" row ends with the evidence level (bench, a board on the maintainer's bench) and says that it is not proven in the field.
- **The README source of the solar touch screen says that the front camera is off unless a build asks for it,** in the eight languages: the sensor is not asked for its id and the screen shows no Scan button by default (`SOLAR_CAMERA`), as in the firmware.
- The project catalogue lists the solar touch screen at 0.3.1, the iPhone client at 0.1.5, the voice assistant at 0.4.2 and the updater at 0.2.8, so the nightly comparison of the generated catalogue passes again.
- **The README source of the solar touch screen tells the three additions of its web access,** in the eight languages: the clock view page, the marks of the summary, batteries and inverters pages that move as they do on the screen (still for an old reading, with the animations off and when the browser asks for less motion) and the preparation of an equipment firmware from the microSD card, one folder at a time, with no order that sends anything to any equipment. All of it is marked as tried with the simulator and on the host, not on a board.
- **The README source of the voice assistant tells the spoken confirmations and the closed grammar,** in the eight languages: the words heard are read back before arming or disarming, the lights ask for a spoken yes too (`ARMOR_VOICE_CONFIRM_ACTIONS`) and the closed grammar for the speech program (`ARMOR_VOICE_GRAMMAR`, off by default, tried on the host only). The table of test files reads each count from the repository instead of a typed figure, and the total follows the real count (311).

## [0.8.3.1] - Solar README sources, nightly check output and refreshed manifest facts

- The project catalogue lists the solar node at 0.8.1.5, so the comparison of the generated catalogue passes again.

- **The README source of the solar node tells the Growatt mode of a Dyness B4850 / Turbo Energy battery and the new verdict of the port probe,** in the eight languages: the read-only `growatt-bms` driver (Pylontech port, 9600 baud, addresses 1 to 16, function `0x03` only, tried only with the simulator and pending on the bench), its entry in the brand list and the RS-485 profile of the panel, the Growatt BMS questions of the probe, and the advice to swap A and B first when not one byte comes back. The protocol table lists `growatt-bms` among the ones tried only with test frames.
- **The README source of the solar touch screen follows its versions up to 0.3.0 and the next one,** in the eight languages: the alarms told in full with their detail page and the levels as settings, the battery notices of the server, the energy page, the charts of the cells, the coverage and refresh icons with the choice of the Wi-Fi network, the four reasons of a failed update download, the PIN asked once, the spoken alarms and orders (host side only), the cells of the RS-485 reading of the checker, the delivery of the service-mode orders to the server (host test only), the six new test files and the next steps to try on the board.

- The computed facts of the manifests (`data/manifest_facts.json`) are refreshed against the current versions, changelogs and releases of the family.
- When a repository fails in the nightly family check, `check_all.sh` now prints every `not ok` line of its test output (with one line before and two after) as well as the last 60 lines, so a failing test far above the end of a long run is no longer hidden; the same text is written to the job summary of the run. A test covers a run whose `not ok` is outside the last 60 lines.
- The project catalogue lists the solar node at 0.8.1.4, so the nightly comparison of the generated catalogue passes again.
- The project catalogue lists the deployment repository at 0.8.0.4, so the nightly comparison of the generated catalogue passes again.
- The compatibility lock and the compatibility table of the current train (eco-1) are refreshed to the versions published today, with no new train, so the nightly family comparison passes again.

## [0.8.3.0] - README sources and project catalogue for the latest releases

- The project catalogue lists the common library 0.8.2.8, the wall screen 0.6.1, the server 0.8.4.4, Studio 0.8.4.5, the camera observation service 0.3.8, the voice gateway 0.4.1 and the solar node 0.8.1.3.
- The README source of ARMOR-NODE-HMI lists the two levels of the microphone test of the screen (`audio.mic_silent_level`, `audio.mic_loud_level`), in the eight languages.
- The watch README source passes the type check of the baseline again (the bullet about the service mode is appended through a typed alias).
- The README sources of ARMOR-STUDIO and ARMOR-NODE-SOLAR no longer say that firmware can be sent to a battery (it is blocked in the node, the server and Studio), in the eight languages.
- The project catalogue lists the solar node 0.8.1.3 (menus for RS-485 and CAN, the board's own RS-485 as port 12, the maker lists).
- The project catalogue lists the solar node 0.8.1.2 (5 MB update slots, paced MQTT, serial menus split).
- The description of the voice gateway tells that disarming by voice asks no PIN unless the server is set to ask one, and the READMEs follow the current figures.
- The project catalogue lists the solar screen 0.2.9 (alarm detail, energy page, cell charts, a steadier Wi-Fi link).
- The project catalogue lists the solar screen 0.3.0 (update failures told with four reasons of the network, tries again and a log line for each step).

## [0.8.2.9] - Catalogue and READMEs follow the current releases

- Project catalogue regenerated.

- The check of the camera redirect claim follows the current server code.

- The project catalogue, the capability matrix and the interface list were refreshed with the current releases and figures.

- README sources of the solar touch screen: clock view, release check, demonstration checkers, settings on the microSD card, web energy flow and history, and the adapter board of the checker with its connections.
- The README of the solar node describes its PACE, DALY, JK and Seplos V3 batteries over Modbus RTU, Seplos and Growatt, and lists the four new protocols as tried only with test frames.
- The README of the iPhone app says that the voice of the alarms keeps hidden notice text to itself.
- **No workflow runs on a timer any more:** the scheduled triggers (and the notice sent to the central dashboard, where there was one) are removed, so GitHub Actions only works on the software of this repository when it changes or when a person starts it.

- **The README source of the solar touch screen tells the backup Wi-Fi network, the public address of the server, the updates from the server and the card, and the battery, speaker and microphone,** with their two new test files, in the eight languages.
- **The README source of the solar touch screen tells that the radio chip is updated from a signed image on the microSD card,** newer than the one the chip runs, instead of an image carried in the screen, and lists the test of the history of the orders, in the eight languages.

- **The sources of the READMEs of ARMOR-IOS-CONTROL and ARMOR-WATCH tell the battery service mode:** the iPhone app has the mode (administrators and operators, sessions, moves, keys that start with `SYN-`) and the Apple Watch app warns of its events with a notification of its own; in the eight languages.
- **The README source of the solar touch screen tells the labels of the slots, the battery maintenance assistant and the protected push of a firmware image,** with their two new test files, in the eight languages; and the one of the watch tells that the Wear OS app warns of the events of the battery service mode with a notification of its own (it said it had none).
- The README of the solar node says how far each equipment protocol has been proved (read on real equipment, from a capture published by others, or only with test frames), in the eight languages.
- **The README source of the solar touch screen tells what its last two versions bring:** the settings in six sections, the radio chip shown on About and updated from the screen, the import of the settings from the microSD card, the battery labels with a QR printed from the web access, the front camera that finds a battery by its label (not tried on a board yet), the balancing line of a module, and the test files that cover them, in the eight languages.

## [0.8.2.8] - New defaults and the update without GitHub told in the documentation

- The capability matrix no longer calls the CI baseline *Verified*, which means tried on the real hardware, and a test asks every such row to name the hardware.
- The README sources say the new defaults of the nodes and of the server, and that the network node's run on the test bench has no measurement record.
- The CI fetches the sibling repositories from the server and the owner it runs on, so it also works on a copy of the ecosystem hosted somewhere else.
- **The README source of the deployment repository tells how to update the machine without GitHub:** one signed file uploaded in Studio, checked before it is installed and undone by itself when a service is not well, with its guide.
- **The figures of the matrix and the interfaces follow the contract:** 1540 conformance vectors of ARMOR-COMMON (the new optional fields of the solar messages).
- **The README source of the iOS app tells how to hide the text of the notices:** a switch, off until chosen, makes a notice say only that there is a new one; the text and the picture are seen on opening the app. In the eight languages.
- **The catalogue and the signed registry list the new release of the solar screen:** version 0.1.3, checked with the pinned key.
- **The catalogue and the signed registry list the newest releases:** the shared base, DevOps, the server, Studio, the panel node and the solar node, checked with the pinned key.
- **The catalogue, the signed registry, the computed facts and the compatibility page list the newest releases:** the web console 0.8.4.0.
- **The catalogue, the signed registry, the computed facts and the compatibility page list the newest releases:** the server 0.8.3.9 and the solar touch screen 0.1.1.
- **The READMEs and the documents say what has run on real hardware:** the radar node, the solar node (Pylontech batteries, Wi-Fi, MQTT and web panel) and the solar touch screen (boot, server data, charts and web access). Inverters, writes, updates over the network on the solar boards and the other nodes remain not tried.
- **The catalogue and the signed registry list the newest releases:** the alarm node 0.6.4 and the radar node 0.8.1.9, checked with the pinned key. The computed facts of the manifests are up to date.

## [0.8.2.7] - Catalogue and registry refresh, README notes, measured test counts and contract figures

- The capability matrix and the interfaces table count the 1507 conformance vectors of the contract (they said 1502).
- **The README of the solar touch screen tells about its checker of batteries and inverters:** the "What it does" text and the next steps of ARMOR-NODE-SOLAR-HMI, in the eight languages, say that the screen can read a battery or an inverter and judge it (read only, off until a warning is read), over the RS485 of the board and, with an adapter board, RS232, a TTL UART and CAN, and that it has been tried only against simulated units.
- **The README of the iOS app tells how to get an unsigned build:** a short note in the eight languages in its Quick start about the manual *iOS unsigned build* workflow and how to sign the IPA with an own Apple ID in AltStore or Sideloadly.
- **The number of tests is measured by the runners:** a weekly workflow collects the Python tests of every repository of the family (`tools/test_count_reader.py`), keeps the report as an artifact and proposes `data/test_counts.json`; `tools/doc_facts.py` (the `tests`, `unittest`, `kotlin_tests` and `tests_all` figures of the READMEs) follows that number, moved by the tests added or removed since, and the run fails when a README says another number.
- **The catalogue and the signed registry list the newest releases:** Studio 0.8.3.8 and the solar touch screen 0.0.7, checked with the pinned key. The computed facts of the manifests and the READMEs of the family are up to date.
- **The catalogue and the signed registry list the newest releases:** the solar node, the panel node, the radar node and this repository, checked with the pinned key.
- **The catalogue and the signed registry list the newest releases:** the solar node, the panel node, the radar node and this repository, checked with the pinned key.
- **The test counts of the server and Studio READMEs are current:** 1479 and 2045.
- The source of the README of ARMOR-STUDIO names the Solar Designer in the eight languages.
- The capability matrix and the interfaces table count the 1502 conformance vectors of the contract (they said 1498).

## [0.8.2.6] - Catalogue of the second batch of versions

- **The catalogue lists the second batch of versions of the day:** the contract, the server, Studio, the solar node and the solar screen.
- **The signed registry of releases lists the new versions:** `data/releases.json` and its signature name the commit of every release published since the last registry (the solar screen 0.0.5, the node, the server, Studio, the contract and this repository), checked with the pinned key.

## [0.8.2.5] - Catalogue of the releases of the night, solar screen described as running on its board

- **The README of the solar touch screen says that it runs on the board:** the source of its eight READMEs (`tools/readme_src/repos/ARMOR_NODE_SOLAR_HMI.py`) now describes what is tried (the screens, the link to the server, the setup, the clock, the PIN, the update check), its known limits (the Wi-Fi radio) and what is not done, with the status lights of a `functional` screen with `bench` evidence.
- **The catalogue, the computed facts and the test counts are current:** the project catalogue and `data/manifest_facts.json` follow the newest releases, and the README sources of the server and of Studio give the figures their test runs print.
- **The solar touch screen is part of the Complete role:** `data/update-profiles.json` lists ARMOR-NODE-SOLAR-HMI in that profile only, and the line about it in the related projects says that its firmware compiles and has never run on a board.
- **ARMOR-NODE-SOLAR-HMI in the architecture and the capability matrix:** the diagram, the table of concerns and two matrix rows (its firmware compiles and has never run on a board).
- The README of the alarm node lists `server.refuse_pause_armed`, on by default: a pause or a standby is refused while the panel guards, and how to turn it off.

## [0.8.2.4] - Refreshed catalogue and notes for the battery releases

- **The shared tools read the output of processes as UTF-8:** `tools/status_lights.py`, `tools/sync_manifests.py` and `tools/universal_readme_check.py` are the current copies; on Windows a character outside the code page no longer breaks a check.
- **The shared tools read the output of processes as UTF-8:** `tools/status_lights.py`, `tools/sync_manifests.py` and `tools/universal_readme_check.py` are the current copies; on Windows a character outside the code page no longer breaks a check.
- The READMEs of the server, Studio and the solar node tell the diagnosis of an unreadable serial port and the module without a data sheet, with the current test and panel text figures.
- The README of the solar node describes the probe of a silent serial port and its current test figures; the catalogue gives its version.
- **The READMEs of Studio and the phone apps tell the new solar charts:** the small chart per cell of Studio and the folding history charts of the Android and iPhone apps, in the eight languages, with the current Studio test count.
- **The test count of the Studio README source is the current one** (1933).

## [0.8.2.3] - The solar screen node, the battery menu and the confirmed updater roles

- **The shared project tool is the current one:** the copy follows the shared repository, which now knows the new solar panel node.

- **The READMEs of the two phone apps say how a node panel on its own origin is opened** (a one-use ticket, with the proof of identity when the server asks).
- **ARMOR-NODE-SOLAR-HMI joins the documentation of the family:** its README in the eight languages, its banner, its line in the related projects and in the project catalogue, and its clone in the nightly check.
- **The machine roles of the updater are confirmed:** `data/update-profiles.json` no longer calls the components of the CM5, operator PC and development PC roles a proposal. The components are the same.
- **The shared CI workflow pins the current setup-java action:** the line follows the template of the shared repository.

- **README source of the solar node: the battery modules asked cell by cell are up to sixteen,** not eight, in the eight languages.
- **The test count of this repository is current:** the READMEs are regenerated after the new tests of the shared validator.
- **README source of the solar node:** a bullet, in the eight languages, for the catalogue of protocols (Modbus, DALY, JBD, JK, VE.Direct, PI41, PI34) and for what a silent or half-answering inverter port now does.
- **The README of the solar node tells its new Readings page and how the data of several battery stacks stays out of the internal memory,** in the eight languages, with the current number of rows of its panel texts.

- **Studio's README tells about the detailed battery menu:** the whole bank, blinking faults, charts by bank, pack, battery and cell, and Verify, in the eight languages.

- **The copy of the shared validator is current:** `tools/armor_ci_validate.py` now also checks with `node --check` that the scripts served to a browser parse, in a repository that has them under `panel/` or `public/`.
- **The descriptions of the Android and iPhone apps say what the Solar screen shows:** every battery module with its state and every one of its cells, in the eight languages.
- **The publication check no longer blocks on its own sample addresses:** the generator edge-case tests carry made-up mailboxes on purpose, so they are listed with the other test files of the checks that are not scanned for them.

## [0.8.2.2] - Code-read figures, generated file trees, a stricter publication check and a catalogue that follows the repositories

- **The test counts of the Android and iOS apps are read from their tests:** `doc_facts.py` gains `swift_tests` (the XCTest functions of the Swift package, the ones `swift test` runs), the Android README source uses `kotlin_tests` and the iOS one `swift_tests` instead of a typed number, and the Studio count is the one the Vitest run reports.
- **The generators have edge-case tests and the Kotlin and DevOps test counts are declared:** `tests/test_generator_edge_cases.py` covers the edge cases of the generators, `doc_facts.py` gains `kotlin_tests` (the `@Test` functions of the Kotlin test files) and `tests_all`, and the README sources of the DevOps and watch repositories read their counts instead of typing them.
- **The publication check lets the generated port registry through:** `generated/armor-ports.env` of ARMOR-COMMON is public by design (comments and `ARMOR_PORT_*=<number>` lines only); the exemption is that exact path and only while its lines are of that form, so any other environment file, or this one with another key, still blocks.
- **The figures of the repository structure files are read from the code:** `doc_facts.py` gains `test_modules` and `tests_in`, a description in `docs/structure.json` may carry `{{fact:NAME|LAST}}`, `--structure` fails when LAST is not the figure and `--structure --fix` writes it, and the tree of the README resolves the markers. The five node sources no longer type the number of checks the host programs count.
- **The Security and Updates lights of the Project status table of the repositories follow the evidence ceiling:** the sources of the READMEs hold the lowered lights (Security is never green and is limited like Hardware), and `tools/status_lights.py` is the new shared copy.
- **The figures that were typed by hand are read from the code, or checked against it:** `doc_facts.py` gains `conformance_files`, `security_settings` (the keys of the defaults of the server's security file) and `studio_security_options` (the entries of the security screen of Studio), and the README sources of the common, server and Studio repositories use them instead of `35`, `43` and `17`; `doc_facts.py --structure` (also run by `--check`) compares the tests, test modules, JSON Schemas and payloads typed in the `docs/structure.json` of every repository with the real ones and fails when a language does not carry the same figure as the English text.
- **The publication check accepts the committer of a squash merge on GitHub and the samples of the tests of its own checks:** a commit whose author is the project's own may carry `GitHub <noreply@github.com>` as committer (a foreign author is still refused), two bots are allowed by an explicit list (`github-actions[bot]`, `dependabot[bot]`), and `tests/test_publication_check.py`, `tests/test_doc_facts.py` and `tests/test_make_site.py` of this repository, which hold sample keys, addresses and e-mails on purpose, are not scanned for them (the same file in another repository, or any other file here, still is). The README test count follows the tests.
- **The file tree of every README is generated from the structure source:** the sources in `tools/readme_src/repos` no longer type the tree; `structure(lg, repo)` leaves a `{{tree:LG:REPO}}` marker and `make_readmes.py` draws the tree of the repository's `docs/structure.json` (the same file that draws its picture) in all eight languages, so the text tree and the picture cannot drift apart. `make_readmes.py --check` fails when a source types a tree by hand or when a README differs from the generated one, the picture text is now in the language of each README, and the tests cover the marker, the detection and the comparison with the repositories next to this one.
- **The README sources count sixteen voice commands, not fifteen:** the eight READMEs of ARMOR-VOICE-AI name the `last_camera` question (eleven that ask, five that act, 450 phrases), the capability matrix says sixteen, and the shared picture tool rounds its coordinates to two decimals.
- **The README sources carry the new lines of the repository trees:** `firmware_base.lock` in the five node repositories, the movement model, the learning of areas to ignore and the radar geometry in the server AI, and the full list of modules in the voice service, in the eight languages.
- **The catalogue, the compatibility page and its lock, and the computed manifest facts follow the repositories again:** the shared contracts at 0.8.1.6, the deployment repository at 0.7.7 and the evidence of eight manifests now reading simulator.
- **The shared tools of the manifest and the status lights gain an opt-in strict check of the evidence:** `sync_manifests.py` and `status_lights.py` take `--strict-evidence` (off by default; `ARMOR_STRICT_EVIDENCE=1` switches it on for `armor_ci_validate.py`).
- **The README sources follow what the repositories gained:** the lights that went down with the evidence of eight manifests, the settings that sign the orders to the radar node and the wall panel, the node panels on an origin of their own (server and Studio) and the test counts of the server and Studio.
- **The project catalogue lists the newest version of the deployment repository.**
- **The publication check allows the sample keys of the conformance vectors:** a value such as the counting sequence `0123456789ab...` in `conformance/`, in the tool that writes the vectors or in a test is no longer listed for review; any other value in those files is still reviewed, and a private key, an address, a personal e-mail or a secret in a build setting still blocks there. Four tests cover it.
- **The sentences about the code are checked against the code, not against its comments:** `doc_claims.py` takes the comments out of the file before it looks for the expression (an entry can opt out with `code_only: false`), an entry can ask for several matches (`min_matches`), and `--coverage` counts the bullets of the security baseline that carry no claim marker. The scrypt entry now looks for the call itself.
- **The security table of the ARMOR-SERVER README says how a disarm under duress is handled and what is left to chance:** a new row in the eight languages (the option `alarm.duress_hide_trail`, who is told, who reads the record apart, and that a wall panel shows the alarm to whoever stands in front of it).
- **The README source of the electrical node says no PUBLISHED firmware image includes the switching layer:** the switching image is built on request and never published; the sentence says so in the seven languages that carry it.
- **The compatibility page says it is the photograph of a train, and `make_compatibility.py --check` lists what moved on:** the page no longer calls the contracts version "current"; the new check (informational, `--strict` to fail) compares the lock with the manifests, runs in the nightly comparison and skips when the family is not next to this repository; three tests cover it.
- **The claim about password hashing is tied to the code, not to a comment:** `users.scrypt` matches a call of `scrypt` or `scryptSync` instead of the word anywhere in the file.

## [0.8.2.1] - The README sources tell about the Apple Watch app and the phone apps

- **The README sources tell about the Apple Watch app:** the sentences of ARMOR-WATCH (honesty check, glance table, status lights, file tree with `watchos/` and limits) say that the Wear OS app, the Apple Watch app and the senders of the two phone apps are built and tested in CI and never run on a watch, in the eight languages; the Android README no longer says the iPhone has no counterpart, and the iPhone README has its own bullet for the option of the Apple Watch.
- **The README of ARMOR-ANDROID-CONTROL tells about the alarms on a Wear OS watch:** a bullet in the eight languages (off by default, only title and text, the confirmation of the watch acted on once and with the session of the phone, never run with a real watch, no counterpart on the iPhone).
- **The README source of ARMOR-WATCH says what the repository has now:** the Wear OS app and the sending side of the Android app are written, compile and pass their tests in CI, nothing has run on a real watch, and the iPhone has no counterpart because it does not pair with a Wear OS watch; the file tree lists `wear/`. In the eight languages.
- **The README of the electrical node and of the wall panel follow what the two repositories gained:** the file trees list the settings file of the switching image (electrical node) and the screen simulator (wall panel), and the configuration table of the electrical node has the row of the switching image and its pins and times, in the eight languages.
- **The README of the two phone apps speaks to you in the familiar form in German, French and Portuguese, as the apps do:** the sources `ARMOR_ANDROID_CONTROL.py` and `ARMOR_IOS_CONTROL.py` now say du, tu and tu (second person, informal) instead of Sie, vous and the formal third person, in the steps, the warnings and the troubleshooting tables; the other languages and the parts that speak of the node or the server are as they were.

## [0.8.2.0] - ARMOR-WATCH in the generators, documentation site, install guide in three levels, update profiles and wider tests

- **The deployment to GitHub Pages is retried when the service fails to create it:** the deploy step of the `site` workflow makes up to three attempts, 30 s and 90 s apart, and only that step is retried (the build of the site is not); a third failure still fails the run.
- **ARMOR-WATCH is part of the family in the generators:** its README source, its shield, its place in the catalogue and the family picture, its line in every list of related projects, and its clone in the nightly comparison.
- **The documentation site is deployed to GitHub Pages:** the `site` workflow (by hand and on every push to main) builds the site, which still refuses to write a page that carries anything that must not go public, keeps it as an artifact and deploys it with a job of its own that is the only one with the right to write to Pages (the build job only reads). The site is public and in English, as the documents are. Pages has to be switched on once in the settings of the repository with the source "GitHub Actions".
- **A guide to installing in three levels and the sequence diagrams of the critical flows:** `docs/INSTALL_LEVELS.md` (the bench, the pilot house and production, each with what may be connected and its exit test, linked to the bench acceptance and to a measurement record) and `docs/SEQUENCES.md` (arming and disarming with a PIN, a signed firmware update, closing a switch in two steps and adding a node); `tools/check_sequences.py` fails when a route or topic named in the diagrams is not in the OpenAPI file or the AsyncAPI document of the shared contracts, and the nightly run executes it.
- **A static documentation site and a drift report are built from what is already public:** `tools/make_site.py` writes a small site (the documents of this repository, the contract documents of ARMOR-COMMON and tables of the REST paths and MQTT channels) and stops when a page would carry something the publication check blocks; the manual workflow `site` keeps it as an artifact and publishes nothing. `tools/drift_report.py` runs the checks of the nightly run and writes `drift.json` (name and result of each check, and the counts, without any output), which the nightly run keeps as an artifact for a dashboard panel; tests for both.
- **The update profiles `data/update-profiles.json` hold the three confirmed tiers:** Minimal (server, shared contracts, Studio), Standard (plus the field nodes, the Android and iPhone apps and the vision service) and Complete (plus voice, AI, simulator, hardware, network and DevOps), with texts in the eight languages; it is the same file the updater ships.
- **The floor of the test coverage of `tools/` goes up to lines 87.0, branches 82.5** (measured by the workflow: 87.32 and 82.82 after the tests of the command lines of the checkers and of the status lights).
- **Tests of the status lights:** what the answer of the CI becomes (the last completed run of the main branch decides; no gh, a timeout or no run is unknown), the refusal of a repository without a manifest or with one that is not JSON, what counts as a CI and as a test, and the suggestions of `--suggest`.
- **Tests of the command lines of the two checkers of sentences that depend on the code:** `doc_claims.py` and `doc_facts.py` are run over a folder of documents made for the test (a marker without an entry, an entry without a marker, a repository that is not there, an entry without one of its keys, a figure that means nothing, a verified version newer than the repository, the stale list, the fix that keeps the line ends and the check that leaves the file alone).

## [0.8.1.9] - The floor of the test coverage of `tools/` goes up to lines 85.4, branches 80.3 (measured 85.92 and 80.87; before: 50.2 and 45.3): the shared tools this repository carries now have the tests they have in ARMOR-COMMON (the README pictures, t

- **The floor of the test coverage of `tools/` goes up to lines 85.4, branches 80.3 (measured 85.92 and 80.87; before: 50.2 and 45.3):** the shared tools this repository carries now have the tests they have in ARMOR-COMMON (the README pictures, the lights of the status table, the run panel, the workflow tool, the manifest facts and the layout check of the README). The typed totals of checks in the READMEs of the five nodes count the new shared host tests.

- **A floor for the test coverage:** the workflow `coverage-floor.yml` runs the Python tests under coverage and fails when the lines or the branches of `tools/` (not the sources of the READMEs) fall below `docs/coverage_threshold.json` (floor: lines 49.5, branches 44.8; measured 50.16 and 45.34). Raising the floor is a change of that file, made with a figure measured by the workflow.

- **The README sources follow three repositories:** ARMOR-NODE-HMI (the wake word is optional and off by default, and the number of the spoken challenge is shown on the screen), ARMOR-SERVER (the fourth value `challenge` of the voice silence option) and ARMOR-HARDWARE (the model files are made from the sources, the shared file of the enclosures and the one table of the pins), in the eight languages; the figures of the capability matrix and the interfaces follow the conformance vectors.

- **The update profiles name the three CM5 tiers:** `data/update-profiles.json` gains "cm5-minimal", "cm5-standard" and "cm5-complete" (texts in eight languages; the copy bundled in ARMOR-UPDATER is the same file), and the test of the profiles checks their composition.

- **The update of the machine from the phone is written down and checked:** the security baseline says it is off unless `ARMOR_CM5_UPDATE=1`, that it needs an administrator and a fresh proof of identity, that the plan of the preview is good once for five minutes and that one update is accepted every five minutes, each sentence with its marker against the code; the interfaces and capability tables get their row, with what has not been tried on the real helper.
- **Six more sentences of the security pages are checked against the code:** the limit on the size of an ordinary request body, the time a diagnostic token lives (five minutes to twenty-four hours, two hours when none is said) and how many may be active at a time, the limits on the sign-in tries of each person and place, and how long a Studio session lasts.

## [0.8.1.8] - The test counters of the READMEs are read, not typed: {{fact:unittest:ARMOR-X}} (the same count as tests:), {{fact:ctestcpp:ARMOR-NODE-X}} (the host test programs a node registers with CTest) and... (and 1 more changes)

- **The test counters of the READMEs are read, not typed:** `{{fact:unittest:ARMOR-X}}` (the same count as `tests:`), `{{fact:ctest_cpp:ARMOR-NODE-X}}` (the host test programs a node registers with CTest) and `{{fact:ctest_python:ARMOR-NODE-X}}` (its Python checks) join the figures `make_readmes.py` fills in; the sources of the simulator, network, hardware, server-AI and documentation repositories and of four of the five nodes use them, and the counts of ARMOR-DOCS and ARMOR-SERVER-AI that had drifted are corrected.
- **Four more sentences of the security pages are checked against the code:** the least length of a Studio password, the three wrong PINs that lock a user for a minute, then five, then fifteen, and the bounds of a pause and of the maintenance mode each carry a marker and an expression in `docs/claims.json`.

## [0.8.1.7] - Five more sentences of the security pages are checked against the code: discovery of cameras scans only a private /24 and runs one scan at a time, live sessions and video tickets are bounded in number, and sign-in is limited... (and 2 more changes)

- **Five more sentences of the security pages are checked against the code:** discovery of cameras scans only a private /24 and runs one scan at a time, live sessions and video tickets are bounded in number, and sign-in is limited per person and place, per place and for the whole server (19 checked in all).
- **The figures of the READMEs are read, not typed:** a source writes `{{fact:vectors}}`, `{{fact:openapi_paths}}`, `{{fact:openapi_operations}}`, `{{fact:schemas}}`, `{{fact:vectors:a+b}}` or `{{fact:tests:ARMOR-X}}` and `make_readmes.py` puts in the value from the repositories (as committed); a number typed before the words for conformance vectors, or for the paths and operations of the OpenAPI file, in any of the eight languages, that is not the real count fails `make_readmes.py --check`. The README sources of the common, server and network repositories use them, which also corrects the counts they had drifted to.
- **The typed figures of the READMEs of ARMOR-COMMON and ARMOR-STUDIO match their repositories:** vectors, schemas, HTTP paths and operations, conformance files and test counts.

## [0.8.1.6] - The family has a compatibility table and a lock file (docs/COMPATIBILITY.md, docs/ecosystem.lock.json): tools/makecompatibility.py writes the version of every repository next to the version of the contracts it was last checked... (and 5 more changes)

- **The family has a compatibility table and a lock file (`docs/COMPATIBILITY.md`, `docs/ecosystem.lock.json`):** `tools/make_compatibility.py` writes the version of every repository next to the version of the contracts it was last checked against (the pins of ARMOR-COMMON) and marks a pin that is behind; it is run when a version of the family is prepared, with tests in `tests/test_make_compatibility.py`.
- **The launchers find the shared repository through `ARMOR_COMMON_DIR`:** `build`, `build-test`, `test` and `run` (`.sh` and `.bat`) use the folder named by that variable when it is set and the sibling `ARMOR-COMMON` folder otherwise, so a checkout with another layout builds without changing a file.
- **More sentences of the security pages are checked against the code:** the ONVIF address that must stay on the camera's host, the refused redirects of camera requests and of alarm webhooks, the strict Content-Security-Policy of Studio and the 12 hours / 30 minutes of a session from outside now carry a claim marker with the expression that has to match in the code (14 claims in all).
- **The documents follow the one numbering of the ports:** the pages and the README sources of the server, Studio, the simulator, the network node and the deployment repository name 18080 (server) and 18081 (Studio) instead of the numbers the Docker stack used.
- **Architecture page:** the boundary between the clients and a node's own endpoint now says what exists: the server's authenticated proxy to a node's panel, the firmware update pushed by the server after the signature check, the panel opened by the Android app when the phone can reach the node, and the Bluetooth set-up.
- **Update profiles by machine role:** `data/update-profiles.json` (schema 1.0, texts in the eight languages) lists the components of the CM5, an operator PC and a development PC for the updater's profile selector. The composition is marked in the file as a proposal to be confirmed, and a test keeps its schema, its languages and its component names in step with the family registry.

## [0.8.1.5] - Tools that rewrite the figures of the documents and check the security claims against the code, a stricter publication check with a pre-commit hook and a check of the tables and diagrams

- **The figures of the documents are read, not typed:** `tools/doc_facts.py` rewrites every `<!--fact:vectors-->` marker of `docs/*.md` from the repositories (the conformance vectors of ARMOR-COMMON, in total or per schema, its schemas, the paths of the OpenAPI file, the version in any manifest), reading what is committed so that a file being edited does not move a page; `--check` fails when a figure is out of date. The vector counts of the capability matrix and the interfaces page were behind the contracts and now follow them.
- **Sentences about the code are checked against the code:** a sentence of the security pages that states a fact carries a `<!-- claim: id -->` marker, `docs/claims.json` says in which repository, file and expression the fact lives, and `tools/doc_claims.py` fails when the marker has no entry, an entry has no marker or the code no longer says it (nine claims: the Bluetooth pairing, the length of the tokens, the cap on nodes, the encryption of the camera vault, the visual policy that never acts, the password hash and the three switches that are off by default).
- **The tables and the Mermaid diagrams are parsed:** `tools/doc_markdown.py` checks that every row of a table has the cells of its header and that a Mermaid block has a known type, paired subgraphs and no open bracket or quote, in this repository's documents and, with `--all`, in every README. It found a pipe inside a code span that split a table cell in the READMEs of ARMOR-DOCS, ARMOR-NODE-RADAR and ARMOR-VISION; the sources now escape it.
- **A row of the capability matrix can say in which version it was verified:** `<!--verified:ARMOR-NODE-RADAR 0.8.0.1-->` after the evidence; `doc_facts.py --check` fails on a version newer than the repository's and `--stale` lists the rows whose repository has moved on since.
- **The three security pages say each thing once:** the rules for writing to a battery and for ordering the nodes live in the threat model, and the architecture and the baseline link to them instead of repeating them in a slightly different way.
- **`publication_check.py` is stricter and easier to run:** it blocks a fleet secret or a broker password set in a build configuration or compiled into a firmware image or an archive, reads only what is staged with `--staged`, prints one JSON document with `--json`, and `tools/install_hooks.sh` installs it as the pre-commit hook of one repository or of all of them.
- The nightly job and `check_all.sh` run the new checks.
- **The READMEs can show screenshots from a manifest:** a repository that lists its pictures in `docs/screenshots.json` (a file name, a short name and a caption in the eight languages for each) gets a Screenshots section after the architecture, with the picture and its caption one under the other, the same format as the other families; `tools/screenshots_check.py` checks that each file exists, is a PNG of at most 400 KB, that there are at most eight, and that the file tree mentions them (it runs in `tools/check_all.sh`).

## [0.8.1.4] - A lint and type-check step that covers the tools of every repository, the shared CI tools and READMEs that follow the code and the news of the repositories

- **The lint and type-check step covers the tools of every repository:** `sync_ci_tools.py` distributes a project tool whose `lint` also type-checks `tools/` and `scripts/` (with the same settings everywhere) next to `src/`, so this repository's own tools and README sources are now checked in CI; the README sources import the names they use instead of `import *`, and the generated READMEs are byte-for-byte what they were.
- **`sync_ci_tools.py` distributes the lint and type-check step:** the vendored workflow and project tool run ruff and mypy at pinned versions in the repositories that carry a mypy configuration; the tests of the project tool cover when the step runs, is skipped or is switched off.
- **`status_lights.py` is part of the shared CI tools:** `sync_ci_tools.py` copies it to every repository and the nightly `check_all.sh` runs it through each validator; every manifest now carries `evidence`.
- **The shared workflow installs Mosquitto in the node repositories:** `sync_ci_tools.py` writes the updated workflow and project tool everywhere; the test counts of the Studio, Server and Android READMEs follow the code.
- **The READMEs follow the code and the news of the repositories:** the sources describe the node sign-in limit in the five nodes, the routes and the 17 switches of the server and of Studio, the notice settings of the phones, the watch pace of the Android app, the type check of NETWORK, UPDATER and SERVER-AI, the download progress of the maintenance helper, and the figures (tests, paths, operations, vectors) of every repository; the capability matrix and the interfaces guide say 1228 vectors. `test.sh` and `test.bat` are versioned like in the other repositories.

## [0.8.1.3] - The README generator writes the universal layout for every repository

- **The README of ARMOR-COMMON, ARMOR-SERVER, ARMOR-STUDIO, ARMOR-SERVER-AI, ARMOR-NETWORK, ARMOR-UPDATER, ARMOR-DEVOPS and of this repository follow the universal layout:** their sources in `tools/readme_src/repos/` hold the 14 required sections and the optional ones in eight languages, built with the new shared helpers of `tools/readme_src/_kit.py` (tables, code blocks, the Architecture and Repository Structure pictures read from `docs/architecture.json` and `docs/structure.json`). The capability matrix and the interfaces guide now say 1225 conformance vectors, and the catalogue shows the versions of the manifests.
- **The pictures of the README come from shared tools:** `tools/make_architecture.py` draws `images/architecture.svg` from `docs/architecture.json` and `tools/make_structure.py` draws the Repository Structure (the text tree and the animated picture) from `docs/structure.json`; both measure every text, and `--check` fails when a picture, its description or the code it points to disagree. They are vendored from ARMOR-COMMON like the shared CI checks.
- **The generator writes the README in the universal layout:** a repository whose source says `"layout": "universal"` (ARMOR-VOICE-AI is the first) is rendered with the 22 sections in their fixed order, the header, At a glance with its "Jump to" line and Project status, from `tools/readme_src/repos/<REPOSITORY>.py`; the names, icons and shared sentences of the sections are in `ui.py` in the eight languages. The hand-written README folder is no longer used for ARMOR-VOICE-AI.
- **The README of seven repositories no longer runs two bullets together in the Overview** (ARMOR-ANDROID-CONTROL, ARMOR-DEVOPS, ARMOR-NODE-ALARM, ARMOR-NODE-ELECTRICAL, ARMOR-NODE-HMI, ARMOR-NODE-SOLAR, ARMOR-STUDIO), and the README of this repository counts nineteen repositories.
- **The universal README check** (`tools/universal_readme_check.py`, canonical in ARMOR-COMMON) is vendored with the other shared tools and runs from the validator as a warning.

## [0.8.1.2] - The tools read the repositories from the registry of ARMOR-COMMON and the banners are written by the generator again

- **The tools read the repositories from the registry of ARMOR-COMMON:** the order of the READMEs, the brand pictures and the map of the family, the repositories that get the shared tools and the workflow of Studio and the server, and the catalogue no longer keep lists of their own; a test compares what is left (the script that checks everything, the firmware sync, the shared project tool) with the registry.
- **The banners are written by the generator again:** one animated drawing for the family with the name, kind, group and technologies of each repository (the technologies of the five nodes brought up to date, a long list loses whole technologies instead of a name cut in half), so `make_brand.py --check` passes against the banners of the repositories.
- The sync tool also vendors the workflow that tries Studio and the server together (`e2e.yml`) into ARMOR-STUDIO and ARMOR-SERVER, and lists the iPhone client in the family of the READMEs, the family map, the brand assets and the shared tools.

- **The security baseline records the way to HTTPS for the phones:** the house's own authority, the pin shown in Studio, the pairing in the app, the check and the order of the steps before plain http can be forbidden.
- **The README source of the Android app carries what the app now does:** the lock with the phone, the access from outside the house (two addresses, the key of the certificate remembered, push as data only), the files of the lock in the structure and the test count, in the eight languages, so that rendering the READMEs does not take them out.
- **README sources brought up to date with the repositories they describe:** the test and vector counts of ARMOR-COMMON, ARMOR-SERVER, ARMOR-STUDIO and ARMOR-NETWORK, the name check of ARMOR-NETWORK (`--dns-name`) and the room the maintenance helper of ARMOR-DEVOPS makes on a nearly full disk, in the eight languages.
- The repository has a security policy, a code of conduct, a contributing guide and a support file.
- The banner follows the animated style of the ecosystem banners, with the name, the kind and the technologies of the project.
## [0.8.1.1] - README sources for the new node versions, requirements and tests per language

- **README sources for the live channel and the binary voice turn:** the touch panel's README says that it listens to the server's live channel and sends the spoken turn as raw bytes, the server's README describes the channel, and the test counts follow the programs.
- **The interfaces table** lists the live channel of the wall panel and the binary voice turn (and says the older request is used also when the answer is 400 or 422).
- **The Android app's README source** counts 281 tests and says the key of the saved session can optionally be tied to unlocking the phone.
- **The README generator words the requirements and the test counts in each language** instead of copying the English line, and the family list is refreshed.
- **README sources for the new work:** diagnostics, the perimeter engine, reading quality and held values, and ESP-IDF 5.5.5 as the one toolchain.
- **The catalog says that ARMOR-VISION is a library no service imports yet,** and the VISION README commands are written for bash.
- **Threat model and capability matrix** cover the node diagnostics and the read-only diagnostic token.

## [0.8.1.0] - Live status, the alarm window and the table of routes in the READMEs, and a stricter check of the family list

- **Live status, the alarm window and the designers' keys in the READMEs:** the sources of the READMEs of Studio, the phone app and the server describe the live channel of the status, the alarm window of the open app, the keys of the designers and the table of routes, in the eight languages, and the test counters of the three are refreshed.
- **A check that no README draws an image twice or leaves a repository out of the family list:** every README of every repository in every language is rendered and counted.
- **The CI validator speaks eight languages:** the shared copy that every repository carries recognises the Portuguese labels of the version in the prose of a README.

## [0.8.0.9] - The self-protection of the nodes in the capability matrix and the threat model

- The capability matrix and the threat model describe how a node protects itself when its internal memory runs short, and the retained last will and birth of a node.

## [0.8.0.8] - Controlling the nodes: architecture, interfaces, security baseline, threat model and capability matrix

- **Controlling the nodes in the architecture and the interfaces:** a new section describes the eight operations an administrator can order (restart, pause, resume, standby, identify, diagnostics, maintenance on and off) for one node or for all, the topics, the two steps with a one-time token bound to the operation, the three states of a node (running, paused with its timer, standby kept across a restart) and the maintenance flag, what each kind of node does while paused or on standby, and what the server shows. Standby is described as the work off while the node stays connected, never as a power-off; there is no factory reset, no erase and no deep sleep. The interfaces table lists the two topics and the three server routes, and the contracts list names the two new messages.
- **Threat model and security baseline:** a new section of the threat model says what a stolen administrator session could do with node control (a restart storm, an alarm panel or a radar paused or on standby leaving the house unprotected, maintenance mode hiding an outage, a forged or replayed order, a node commanding the others) and what is done about each (administrator and fresh proof of identity, the node's name or a word typed again, a one-time token bound to the operation that lives thirty seconds, the broker's access list, rate limits, rolling restarts with the alarm panels last, a pause that ends by itself, a standby shown on the node and in the node health, the history and the audit trail) and what is left. The security baseline lists the capability.
- **Capability matrix:** two new rows, one for the control of the nodes through the server and the phone and one for the state machine shared by the five kinds of node, both local, with the honest note that nothing has run on a board or against real nodes.
- **READMEs:** the sources of the READMEs of the five field nodes, the server, the broker rules, Studio and the phone app carry a bullet about the control of the nodes in the eight languages, and the phone app's test counter and file list are refreshed.

## [0.8.0.7] - Writing to Pylontech batteries: architecture, security baseline, threat model and capability matrix

- **Writing to Pylontech batteries in the architecture, the security baseline and the threat model:** the statement that the solar and electrical nodes only read their equipment now says that a battery can be written to through typed operations, off by default in the node, the server and the broker, with a fresh proof of identity and the battery's serial number typed; a new section of the threat model lists what is done about each threat of that capability (a stolen or replayed order, the wrong battery, writing while the battery works, a harmful value, firmware that destroys it, the service password, a change that leaves no trace) and what is left.
- **Capability matrix:** two new rows, one for writing to a battery through its console (local, not activated, with the honest note that the form of several console lines is inferred and that nothing was tried on a real battery) and one for sending it firmware (simulated).
- **READMEs:** the README of the node, the server, Studio and the phone app mention the capability in the eight languages, and the test counters of those four are refreshed.

## [0.8.0.6] - Refresh the counters and the catalogue

- **The test counters and the versions** of the field nodes, the server, the app and the common library are refreshed, and the catalogue lists the new versions.

## [0.8.0.5] - Node test counters

- The test counters in the README of the five field nodes follow the new host tests.

## [0.8.0.4] - Test counts and node pages current

- The README sources of the five field nodes carry the counts of their host tests as they are now, and the catalogue the versions of the new node releases.
- The radar node's page says that one node covers up to 270 degrees with up to three radars, in the eight languages.

## [0.8.0.3] - The project catalogue is current again

- The project catalogue lists the versions the projects have now, and the README sources carry the new test counts of the server and the network watcher.
- The threat model describes using the system from outside the house (sign-in guessing, a stolen session, a new place, the panels of the nodes and what is not covered), and the capability matrix and the interfaces page state the number of conformance vectors of the contracts as it is.

## [0.8.0.2] - READMEs for the history of connections and the sign-in form

- The README sources of ARMOR-COMMON, ARMOR-SERVER, ARMOR-STUDIO and ARMOR-ANDROID-CONTROL describe the connection and system events of the history, the Connections list and the sign-in form for password managers, in the eight languages, with the counts of tests, vectors and routes brought up to date.

## [0.8.0.1] - README sources for health and arming profiles

- The README sources of ARMOR-COMMON, SERVER, ALARM, RADAR, SOLAR, ELECTRICAL, HMI, STUDIO, ANDROID-CONTROL and DEVOPS describe the node health report and the arming profiles in the eight languages, and the test count of ARMOR-NODE-ALARM.

## [0.8.0.0] - The README sources describe the optional encrypted link to the broker

- The sources of the READMEs of ARMOR-DEVOPS, ARMOR-COMMON, the five nodes, ARMOR-SERVER and ARMOR-STUDIO have a bullet in the eight languages about the optional encrypted link to the broker (TLS), and the file trees list the new script, tests and modules; the number of tests of the server is updated.

## [0.7.9] - The publication check no longer flags example addresses written in test fixtures

- The history scan of the publication check ignores public-looking addresses that only appear in lines removed from tests and conformance fixtures (they are there to stand for outside the house); keys, e-mail addresses and every other finding are still reported.

## [0.7.8] - The wall panel in the interfaces, and the READMEs of this batch

- **Interfaces:** the touch panel's own conversation with the server (its account, its four routes, its broker identity, the voice route) is in the table.
- **Catalogue and READMEs:** the versions of this batch of releases, and the pages of the projects that moved (the test counts, the honest lines and the structure of each).
- The generators of ARMOR-NETWORK, ARMOR-SERVER-AI, ARMOR-VISION, ARMOR-VOICE-AI, ARMOR-SIMULATOR, ARMOR-HARDWARE, ARMOR-DEVOPS, ARMOR-SERVER and ARMOR-UPDATER carry the new numbers and wording in the eight languages.

## [0.7.7] - The pages say what the code does, and the whole family is compared every night

- **Security pages brought up to date:** firmware is signed as a manifest (project, board, version, hash) and the server checks it too; Bluetooth pairing uses a PIN derived from the set-up code and what that leaves open is said; the nodes' relays and switch channel are named instead of "only read"; every command is an allow-list and the unknown-field rule says who drops and who rejects; the core machine is the CM5 of the bench, with the AI planned for a Jetson-class machine; and the CI is described as it is.
- **Architecture and interfaces:** the alarm, network and touch-panel nodes are in the diagram, Bluetooth set-up is listed for every node, time may be the node's uptime stamped by the server, the Zigbee feed and the orders of the network answer are interfaces, and the contract counts are 17 schemas and 523 vectors.
- **Capability matrix:** the counts match the vectors and the host programs, a table that was cut in two is whole, and the legend names the levels the table really uses.
- **Tools:** `sync_ci_tools.py` includes ARMOR-VISION and a check writes nothing; `check_all.sh` runs every host test a node registers (also the alarm node's), the vision and updater repositories, and the catalogue and tool checks; the publication check accepts both spellings of the author's name and follows renames; the history made for publishing says "Initial commit"; the catalogue and the READMEs know the maturity "production"; the family map and the banners include the alarm panel and the vision repository; the README of this repository shows the family picture once.
- **Nightly run:** `.github/workflows/nightly.yml` fetches every repository next to this one, compares what is generated and shared, runs the checks and opens an issue when something does not agree.

## [0.7.6] - Catalog versions and the alarm designer

- The project catalog carries the new versions, and the description of ARMOR-STUDIO mentions the Alarm Designer.

## [0.7.5] - Versions of the catalog

- The project catalog carries the versions of the projects changed in this batch of releases.

## [0.7.4] - The PIN to disarm, the restart that keeps the house armed and ARMOR-VISION in the documentation

- `docs/PROJECT_CATALOG.md` lists every version as its manifest says and the new ARMOR-VISION; `docs/CAPABILITY_MATRIX.md` has the rows of the PIN to disarm, the alarm node that keeps its mode through a restart, the publish queue and watchdog, the recovery of damaged files and ARMOR-VISION; `docs/INTERFACES.md` lists the alarm, info, electrical and relay topics and says that the node command topic is reserved; `docs/THREAT_MODEL.md` and `docs/SECURITY_BASELINE.md` say what the PIN, the recovery and the watchdog do and what they leave.

## [0.7.3] - The alarm node's radio takeover, and the solar board's ten ports

- **Capability matrix:** ARMOR-NODE-ALARM's firmware now says that it takes the Zigbee radio over itself (and what has and has not been tried: only frames on a computer), and the solar base board's row says ten ports in 4, 4 and 2, the LEDs (eight on a shift register, two on a pin each) and the warning for a pair that mixes hardware.
- **Threat model** (`docs/THREAT_MODEL.md`): what the system protects, from whom, where its pieces trust each other, what each piece does about each threat, what is left and what to do first, written from what the code does and honest that it is not an audit.
- **Catalogue:** the versions that moved (ARMOR-COMMON 0.4.4, ARMOR-NODE-SOLAR 0.3.2, ARMOR-NODE-ALARM 0.2.0) and ARMOR-NODE-ALARM's description.

## [0.7.2] - The alarm node joins the matrix

- **Capability matrix:** ARMOR-NODE-ALARM's firmware, its messages in the shared contract, the server's alarm nodes (commands off by default) and the Alarm panels of Studio and the phone, each with what has and has not been proven; nothing has run on a board.
- **Catalogue:** the versions of the projects that moved (ARMOR-COMMON 0.4.3, ARMOR-NODE-ALARM 0.1.0, the server, Studio, the phone, the electrical, solar, radar and touch-panel nodes and DevOps), and the interface file's new name.

## [0.7.1] - What has run on real hardware, said the same way everywhere

- The capability matrix, the security baseline and the ARMOR-NODE-RADAR pages said, in different places, that the radar firmware had never run on a board or had run on one board without radars. Two real nodes (Waveshare ESP32-S3-ETH) run it: the firmware row and the link from Studio to a node's panel are now *Verified*, and what is still not recorded on a real node (the Wi-Fi bridge, mapped pins, joining a router's Wi-Fi, Bluetooth between a board and a phone, real targets for the track identities) is worded as "not yet recorded" instead of "never".

## [0.7.0] - The documentation follows what the system does today

- The capability matrix lists what was added: the node firmware update from a file or from GitHub (seen on a real radar board), the live map of a radar node, the weather radar of the app, the motion watching, the fifteen voice commands, the alarms to Telegram and Home Assistant, the configurator of a node in the app and Studio's administration of the machine - each at the honest level it has reached.
- `docs/INTERFACES.md` lists the new links (firmware to the nodes, Telegram and Home Assistant, the observation service, the administration agent) and points at the current OpenAPI file; the architecture says a spoken command is carried out with the session of the person who gave it.
- The catalogue's descriptions of SERVER, STUDIO, ANDROID-CONTROL, DEVOPS, RADAR, SERVER-AI and VOICE-AI name their new features.

## [0.6.9] - Catalog with the voice commands and the node configurator

- `docs/PROJECT_CATALOG.md` lists VOICE-AI 0.2.5, SERVER 0.5.0, SERVER-AI 0.2.3, COMMON 0.4.1 and ANDROID-CONTROL 0.4.9.

## [0.6.8] - Catalog with the observation service work

- `docs/PROJECT_CATALOG.md` lists SERVER 0.4.9, STUDIO 0.6.5, COMMON 0.4.0, DEVOPS 0.4.0 and SERVER-AI 0.2.2.

## [0.6.7] - Catalog with the notifications work

- `docs/PROJECT_CATALOG.md` lists SERVER 0.4.8, STUDIO 0.6.4 and COMMON 0.3.9.

## [0.6.6] - Catalog with the services fix

- `docs/PROJECT_CATALOG.md` lists ARMOR-SERVER 0.4.7.

## [0.6.5] - Catalog with the voice work

- `docs/PROJECT_CATALOG.md` lists SERVER 0.4.6, VOICE-AI 0.2.4 (its earlier 0.3.0 was renumbered, it skipped a minor), DEVOPS 0.3.9 and ANDROID-CONTROL 0.4.8.


## [0.6.4] - Catalog with the firmware progress work

- `docs/PROJECT_CATALOG.md` lists SERVER 0.4.5 and STUDIO 0.6.3.


## [0.6.3] - Catalog with the voice gateway version

- `docs/PROJECT_CATALOG.md` lists ARMOR-VOICE-AI 0.3.0 (seven languages).


## [0.6.2] - Catalog with the node firmware work

- `docs/PROJECT_CATALOG.md` lists SERVER 0.4.4, STUDIO 0.6.2 and COMMON 0.3.7 (updating the firmware of the nodes from Studio).


## [0.6.1] - Catalog with the Android and radar versions

- `docs/PROJECT_CATALOG.md` lists ARMOR-ANDROID-CONTROL 0.4.7 and ARMOR-NODE-RADAR 0.5.4.


## [0.6.0] - Catalog with the Android client version

- `docs/PROJECT_CATALOG.md` lists ARMOR-ANDROID-CONTROL 0.4.6 and this project's own row at 0.6.0.


## [0.5.9] - The catalog row of this project

- `docs/PROJECT_CATALOG.md` listed this project with a version several releases old; the row now carries the current one.


## [0.5.8] - Project catalog with the current versions

- The catalog also lists the versions of SERVER, VOICE-AI, UPDATER and ANDROID-CONTROL after their latest changes.

- `docs/PROJECT_CATALOG.md` lists the current versions of COMMON, RADAR, ELECTRICAL, HMI, DEVOPS, UPDATER and ANDROID-CONTROL.


## [0.5.6] - The version table, and what the capability matrix says about hardware

- **PROJECT_CATALOG.md:** every version number brought up to date.
- **CAPABILITY_MATRIX.md:** it said no radar or field-node board had ever been connected; one ARMOR-NODE-RADAR board with its LD2450 radars has been flashed and run on a bench, so it now says that (and that nothing else of the kind has).
- **Manifest:** `native_version` was behind `version`, which the CI check refuses; they are equal again.

## [0.5.5] - The version table catches up once more

- **PROJECT_CATALOG.md:** every version number brought up to date (ARMOR-NODE-RADAR 0.4.3, ARMOR-NODE-SOLAR 0.1.9, ARMOR-NODE-ELECTRICAL 0.1.5, ARMOR-NODE-HMI 0.0.9).

## [0.5.4] - The version table catches up once more

- **PROJECT_CATALOG.md:** every version number brought up to date (ARMOR-NODE-RADAR 0.3.9, ARMOR-NODE-SOLAR 0.1.7, ARMOR-NODE-ELECTRICAL 0.1.3, ARMOR-NODE-HMI 0.0.7).

## [0.5.3] - The version table catches up once more

- **PROJECT_CATALOG.md:** every version number brought up to date (ARMOR-COMMON 0.3.4, ARMOR-NODE-RADAR 0.3.8, ARMOR-NODE-SOLAR 0.1.6, ARMOR-NODE-ELECTRICAL 0.1.2, ARMOR-NODE-HMI 0.0.6, ARMOR-SERVER 0.4.1, ARMOR-STUDIO 0.6.0, ARMOR-DEVOPS 0.3.6).

## [0.5.2] - The version table catches up again, this time including itself

- **PROJECT_CATALOG.md:** every version number brought up to date (ARMOR-COMMON 0.3.3, ARMOR-NODE-RADAR 0.3.6, ARMOR-NODE-HMI 0.0.4, ARMOR-STUDIO 0.5.9, ARMOR-DEVOPS 0.3.5), and its own row corrected to 0.5.2 - 0.5.1's refresh had updated every other project but forgot to update the row for ARMOR-DOCS itself.

## [0.5.1] - The version table catches up

- **PROJECT_CATALOG.md:** every version number brought up to date (ARMOR-COMMON 0.3.2, ARMOR-NODE-RADAR 0.3.5, ARMOR-NODE-SOLAR 0.1.4, ARMOR-NODE-ELECTRICAL 0.1.0, ARMOR-NODE-HMI 0.0.3, ARMOR-SERVER 0.4.0, ARMOR-STUDIO 0.5.8, ARMOR-ANDROID-CONTROL 0.4.0), and the Server and Studio descriptions now mention the electrical, network, services and weather menus.

## [0.5.0] - Working notes leave the public repository

- Three working documents (in Spanish, dated, with working notes) sat in the root of this repository; they were never part of the documentation. They are removed from the repository. The capability matrix and the catalogue are the public record.

## [0.4.9] - The matrix and the catalog caught up

- **Capability matrix:** the touch panel's firmware now builds (it has not run on a board), the ESP32-S3-ETH firmware has run on one real board, the network node's orders on request and `inspect` with a device login, the machine metrics, the connection settings and the device logins have rows of their own.
- **Project catalog:** nine versions that had fallen behind are read again from each project's manifest.

## [0.4.8] - A CI baseline for the whole family, and ARMOR-UPDATER joins it

- **The new project ARMOR-UPDATER** (detects, installs and updates the ecosystem's repositories on the machine it runs on; the same atomic-by-verification install/update design as an established open ecosystem's updater, adapted for a private one) in the catalogue, the architecture and the capability matrix.

- **`tools/sync_ci_tools.py`**: vendors ARMOR-COMMON's canonical `armor_ci_validate.py`, `_armor_readme_parity.py`, `armor_project_tool.py` and `.github/workflows/ci.yml` into every one of the other fourteen repositories - the same "canonical here, vendored everywhere" pattern this file's own `make_readmes.py`/`publication_check.py` rules already use.

- Every repository's version bumped once for this shared addition; four real manifest/build drifts found and fixed along the way (ARMOR-NODE-RADAR, ARMOR-NODE-SOLAR, ARMOR-NODE-ELECTRICAL, ARMOR-SIMULATOR).

- A GitHub Actions CI baseline (`.github/workflows/ci.yml`) for this repository itself: validates the manifest, the version, CHANGELOG.md's heading, the seven README translations' structure and its own local Markdown links, then runs this project's real build/test through `tools/armor_project_tool.py build-test .`.

## [0.4.7] - ARMOR-NETWORK joins the family

- The new project **ARMOR-NETWORK** (the local network: devices, the internet and what changes) in the catalogue, the architecture, the interfaces and the capability matrix, in its README in the seven languages and in the brand (an icon, a banner and a place in the map of the family); the commands `armor_project_tool.py` runs for it and `tools/check_all.sh`, which runs its tests. The vector count is 330 now.

## [0.4.6] - The commands to a switch in the documentation and in the checks

- The READMEs of ARMOR-COMMON (266 conformance vectors and 36 tests now, the new topics `command` and `result`), ARMOR-NODE-ELECTRICAL (the commands to a switch, tested and not activated) and ARMOR-DEVOPS (the ACL step that makes a switch reachable) in the seven languages; the capability matrix has a row for electrical switching, marked local and not activated, and the interfaces guide the new vector count.

- `tools/check_all.sh` also runs `ARMOR-DEVOPS/scripts/test_mqtt_identity.sh`.

## [0.4.5] - The solar base board, the electrical screen and the batch of software that followed

- The capability matrix, the catalogue and the READMEs (seven languages) describe the mux profile of ARMOR-NODE-SOLAR 0.0.8, the second PV input and the parallel units (contract 0.2.3, 193 vectors), the electrical alarms and the Android screen (ARMOR-ANDROID-CONTROL 0.3.3), the simulator's `--electrical` (0.2.2) and the versions of the family.

## [0.4.4] - The documentation of the whole family checked against the code

- **The counts are the real ones:** ARMOR-SERVER 168 tests, ARMOR-STUDIO 203, ARMOR-COMMON 21 (and 177 vectors), ARMOR-NODE-SOLAR 765 host checks, ARMOR-NODE-ELECTRICAL 135,990 (254 apart from the switching rules), ARMOR-NODE-RADAR 859. The Italian README of ARMOR-SERVER said 159, and the ARMOR-NODE-SOLAR build block said 600 and patched "83 checks" into "100": both were wrong and the patch is gone.

- **The structure blocks match the trees:** ARMOR-NODE-SOLAR, ARMOR-NODE-RADAR, ARMOR-NODE-ELECTRICAL, ARMOR-ANDROID-CONTROL, ARMOR-DEVOPS, ARMOR-SIMULATOR, ARMOR-SERVER, ARMOR-STUDIO and ARMOR-COMMON list the files and folders they have now (the Bluetooth files, the electrical node, the Electrical Designer, the solar and electrical schemas). The Spanish structure block of ARMOR-NODE-SOLAR was in English. A `FIXES` table in `readme_data/meta_new.py` corrects the first-generation blocks, in English and in Spanish.

- **Bluetooth for the three kinds of node:** the matrix, the catalogue and the READMEs of ARMOR-NODE-SOLAR and ARMOR-NODE-ELECTRICAL (seven languages) say that a phone can set them up like the radar node.

- **The core documents know the whole family:** the architecture (solar and electrical nodes, the Bluetooth set-up boundary), the interfaces, the security baseline (read-only equipment, the Bluetooth channel), the contracts guide (the electrical message) and the server's integration notes (the solar and electrical topics and routes).

- **The server's broker ACL:** the documents say what ARMOR-DEVOPS now installs: `armor-server` reads `armor/electrical/#` too.

## [0.4.3] - Inverter dialects and the model catalogue in the matrix

- The capability matrix and the ARMOR-NODE-SOLAR README (seven languages) say that the node reads three inverter dialects and the newer Pylontech console layout, and that the catalogue lists more inverter families and battery models; the check counts are 684.

- The matrix and the READMEs say the battery health is in the shared contract (147 vectors) and that the console's `info` and `stat` are tested with text real batteries printed; the check counts of the solar node are 697.

- The matrix and the ARMOR-STUDIO README (seven languages) describe the Electrical Designer; Studio has 201 tests.

- The matrix and the READMEs count the 177 conformance vectors of the contract, which now has the electrical message.

- A new repository, **ARMOR-NODE-ELECTRICAL** (0.0.1, scaffolding), in the family map, the catalogue, the matrix, the READMEs (seven languages) and the check script.

## [0.4.2] - Reading an ANT-BMS's settings in the matrix

- The capability matrix and the ARMOR-NODE-SOLAR README (seven languages) say that the node can read an ANT-BMS's model, version and settings (read only, never tried on a BMS) and that writing to BMSs and inverters is not implemented on purpose; the check counts are 600.

## [0.4.1] - Solar alarms on the phone in the matrix

- The capability matrix and the Android README (seven languages) say that solar alarms are announced on the phone like device alarms (unit-tested, never on a phone); the catalogue has the new versions.

- The matrix, the security baseline and ARMOR-DEVOPS's README (seven languages) describe the core machine's host firewall (rules tested as text, never loaded) and keep the VLANs as a design; `check_all.sh` runs its tests.

## [0.4.0] - The four firmwares in the matrix

- The capability matrix and the READMEs of ARMOR-NODE-RADAR and ARMOR-NODE-SOLAR (seven languages) say that each node has a version for each board (with Ethernet on the Waveshare ESP32-S3-ETH, and Wi-Fi only on the ESP32-S3-WROOM-1 N16R8) and that none has run on a board; `check_all.sh` runs the tests of both board profiles.

## [0.3.9] - The Android app's solar screen in the matrix

- The capability matrix and the Android README (seven languages) say what the app's Solar screen is and how much was checked (unit tests and an emulator with example readings, never real equipment); the catalogue has the new versions.

## [0.3.8] - The solar node's firmware in the matrix

- The capability matrix says what the solar node's firmware, its panel, its ten ports, its ANT-BMS decoder and its emulated UART are and how much was checked (builds, host-tested with stand-in equipment, never on a board); the catalogue has the new versions and `check_all.sh` runs the node's tests.

## [0.3.7] - Declaring solar equipment in the matrix

- The capability matrix says what declaring equipment, the example readings and the simulator's solar scenario are and how much was checked; the catalogue has the new versions.

## [0.3.6] - The READMEs in seven languages, a banner and an icon for every project

- **Every repository has its README in English, Spanish, French, Italian, German, Chinese and Japanese** (`README.md` and `README_spa`, `_fra`, `_ita`, `_deu`, `_zho`, `_jpn`), all written by `tools/make_readmes.py` from `tools/readme_data/` (one module per language) with the same sections: overview, the architecture and the security model where they apply, the repository structure, the development environment, the family of projects, the documentation and the author. The four READMEs that used to be written by hand are generated too, with their numbers brought up to date (tests, vectors, menus, the solar readings).

- **A banner and an icon for every project**, each with its own drawing inside the shield (a radar sweep, a sun, a rack, a monitor, a phone, an eye, a microphone, a cube, a gear, a flask, braces, a book), and `images/ARMOR_FAMILY.svg`, a map of who feeds whom. `tools/make_brand.py` writes them and escapes the `&` that broke four of the old banners.

- The matrix no longer says that nothing has met hardware (the cameras and the CM5 bench have) and counts the 142 conformance vectors; the catalogue describes the solar work of the server and of Studio.

## [0.3.5] - Solar in the matrix and the catalogue

- The capability matrix says what the solar contract, the server's ingestion and alarms and Studio's two menus are and how much was checked (all with generated readings, none with a real inverter or battery); the catalogue has the new versions; the interfaces document counts the vectors and names the current OpenAPI file.

## [0.3.4] - ARMOR-NODE-SOLAR enters the family

- **ARMOR-NODE-SOLAR** enters the catalogue, the README generator and `check_all.sh`; the matrix says what its protocols are and that nothing solar has met a real device. `check_all.sh` and the shared project tool now run every host test of ARMOR-NODE-RADAR (they only ran one of three).

## [0.3.3] - HTTPS, stable tracks, the new Android look and two tools for publishing

- The capability matrix says what the node's HTTPS panel, the stable track identities and the device states checked against the server are, and how much was checked; the Android rows describe the redesigned app, its live radar tab and what was exercised in an emulator; the catalogue and the READMEs carry the new versions and counts.

- **`tools/clean_history.py`** makes a publishable copy of a repository: its current files as one commit, on a new branch, by the project's author, with no history behind it (the working history is not touched, and nothing is pushed). It refuses a repository with uncommitted changes or with findings in its files, and checks the new branch. **`tools/publication_check.py`** (0.3.2) can now check only what one branch reaches.

## [0.3.2] - Six sensor models and the buttons of Studio

- The capability matrix says what the LD2461 and the four presence sensors are (decoded from the manufacturers' documents and tested against their worked examples, none connected), the per-port sensor model of the node's panel, and drops the row that said the LD2461 had no document; the catalogue has the new versions; the README generator says the new counts and the six models.

## [0.3.1] - Bluetooth configuration and the Wi-Fi station in the documentation

- The capability matrix says what the Wi-Fi station with a network search and the Bluetooth configuration (firmware and app) are, and how much was checked; the catalogue has the new versions; the README of ARMOR-NODE-RADAR and of the Android client describe them.

## [0.3.0] - The node panel, the information message and the new versions

- The capability matrix says what the node's web panel, the shared Wi-Fi, the mapped pins, the update path, the radar command channel, the panel link in Studio and the public-address login are, and how much of each was checked (all of it on a computer, none on a board).

- ARMOR-NODE-RADAR's README (English and Spanish) describes the panel and the new tools; the catalogue and the interfaces page carry the new versions and the 68 conformance vectors.

## [0.2.9] - Catalogue versions

- Studio 0.2.5 and DevOps 0.2.5 in the project catalogue.

## [0.2.8] - Colours and camera view in the capability matrix

- One row for the designer's colours, names and per-camera field of view, with what was checked (tests and a rendered session) and that the 2D plan shows only some of the colours.

## [0.2.7] - Firmware and the 270° node in the capability matrix

- The field-node rows say what now exists (a firmware image that builds in the ESP-IDF container, the W5500 and VEML7700 drivers, the 270° node in Studio) and, unchanged, that none of it has run on a board.

## [0.2.6] - Android with alarms, devices and arming in the capability matrix

- The Android rows say what the phone can do now (arm and disarm, alarms, devices, device-alarm notifications) and what was checked, and the client boundary no longer says it cannot arm.

## [0.2.5] - Devices, alarms, automations and the shared design in the capability matrix

- Capability matrix rows for devices, alarms, automations, arm and disarm from Studio, the design kept on the server and the radar configuration, each with what it was checked against and what was not; the project catalogue shows the new versions.

## [0.2.4] - Studio users, the radar map and the designer in the capability matrix

- Capability matrix rows for user management, the radar map and the redesigned site designer, with what each was checked against and what was not; the project catalogue shows the new versions.

## [0.2.3] - PTZ, history and designer verified

- The capability matrix records PTZ against the real cameras (one answers, one refuses the stored login, two have no PTZ), the history management and the new designer.

## [0.2.2] - Second review

- The capability matrix and interfaces follow the new behaviour.

## [0.2.1] - One-command checks

- `tools/check_all.sh` runs every check of every repository and prints one PASS, FAIL or SKIP line each.

- Updated the capability matrix, catalogue and interfaces.

## [0.2.0]

- Architecture, security baseline, project catalogue, interfaces, first vertical slice and capability matrix.

- Shared README generator for the family and brand tool with a `--check` mode.

