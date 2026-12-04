# Compatibility of the family

Release train: **eco-1** (a number that only goes up, one by one; `python tools/make_compatibility.py --new-train` starts the next one).

Version of the contracts (ARMOR-COMMON) when the train was prepared: **0.8.2.3**.

This table is a photograph of the train, not of today: the versions are those of the repositories when it was prepared, and `python tools/make_compatibility.py --check` lists the ones that have moved on since. A repository is listed with its own version and the version of the contracts it was last checked against by the reverse-dependency run of ARMOR-COMMON. A pin below the version of the contracts is marked `(behind)`: that repository had not been checked against those contracts yet. `docs/ecosystem.lock.json` carries the same table for tools. Both are written by `tools/make_compatibility.py` when a version of the family is prepared.

| Repository | Version | Contracts it was checked against |
|---|---|---|
| ARMOR-COMMON | 0.8.2.3 | - |
| ARMOR-NODE-RADAR | 0.8.1.9 | 0.8.1.6 (behind) |
| ARMOR-NODE-SOLAR | 0.8.0.5 | 0.8.1.6 (behind) |
| ARMOR-NODE-ELECTRICAL | 0.6.5 | 0.8.1.6 (behind) |
| ARMOR-NODE-ALARM | 0.6.4 | 0.8.1.6 (behind) |
| ARMOR-NODE-HMI | 0.5.6 | 0.8.1.6 (behind) |
| ARMOR-NODE-SOLAR-HMI | 0.1.1 | 0.8.1.6 (behind) |
| ARMOR-NETWORK | 0.2.0 | 0.8.1.6 (behind) |
| ARMOR-SERVER | 0.8.3.9 | 0.8.1.6 (behind) |
| ARMOR-STUDIO | 0.8.3.9 | 0.8.1.6 (behind) |
| ARMOR-ANDROID-CONTROL | 0.8.1.4 | 0.8.1.6 (behind) |
| ARMOR-IOS-CONTROL | 0.1.1 | 0.8.1.6 (behind) |
| ARMOR-WATCH | 0.0.4 | 0.8.1.6 (behind) |
| ARMOR-SERVER-AI | 0.3.6 | 0.8.1.6 (behind) |
| ARMOR-VISION | 0.2.0 | 0.8.1.6 (behind) |
| ARMOR-VOICE-AI | 0.3.9 | 0.8.1.6 (behind) |
| ARMOR-HARDWARE | 0.3.1 | 0.8.1.6 (behind) |
| ARMOR-DEVOPS | 0.8.0.0 | 0.8.1.6 (behind) |
| ARMOR-SIMULATOR | 0.4.1 | 0.8.1.6 (behind) |
| ARMOR-UPDATER | 0.2.6 | 0.8.1.6 (behind) |
| ARMOR-DOCS | 0.8.2.7 | 0.8.1.6 (behind) |
