# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.19.2](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.19.1...microsoft-kiota-serialization-text-v1.19.2) (2026-12-23)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.19.1](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.19.0...microsoft-kiota-serialization-text-v1.19.1) (2026-12-08)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.19.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.18.0...microsoft-kiota-serialization-text-v1.19.0) (2026-11-26)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.18.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.17.0...microsoft-kiota-serialization-text-v1.18.0) (2026-11-16)


### Bug Fixes

* **abstractions:** parse native timedelta output ([2372830](https://github.com/microsoft/kiota-python/commit/23728306d9f15ae0ee83d9ee2f7a2bb42c810d29))
* **serialization:** format ISO durations without extra dependencies ([c2ee61d](https://github.com/microsoft/kiota-python/commit/c2ee61d88816b89b9179ec938a4de2d05e7d5be3))
* **serialization:** resolve declared enum wire values ([806ae5f](https://github.com/microsoft/kiota-python/commit/806ae5fe54ac18919bcfe9f573da3321fb1d47ca))
* **serialization:** resolve declared enum wire values ([d5d90f2](https://github.com/microsoft/kiota-python/commit/d5d90f215e28dcc58a38ea13d73c6fd61a666b0a))
* **serialization:** use ISO 8601 durations on the wire ([d6b0021](https://github.com/microsoft/kiota-python/commit/d6b0021c9d693f0cc679116a66cad264757bbbaa))
* **serialization:** use ISO durations and deprecate legacy parsing ([433b684](https://github.com/microsoft/kiota-python/commit/433b684521dd9255cf0c0fd33db47c83950a27dc))
* **text:** serialize falsy enum values ([c0ef1d0](https://github.com/microsoft/kiota-python/commit/c0ef1d0c74b2abf6a73347c85fecbb1979444b89))
* **text:** serialize falsy enum values ([f1af711](https://github.com/microsoft/kiota-python/commit/f1af711dc0fdc79c9e0d0bf112789e1473c606fc))

## [1.17.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.16.0...microsoft-kiota-serialization-text-v1.17.0) (2026-11-05)


### Bug Fixes

* **serialization-text:** preserve empty string and bytes values and handle malformed inputs ([d277b5b](https://github.com/microsoft/kiota-python/commit/d277b5b266abdf3fe7b81550e5dbd29f74cf6704))
* **serialization-text:** preserve empty string and bytes values and handle malformed inputs ([63ce3f4](https://github.com/microsoft/kiota-python/commit/63ce3f4d745117498c0f629b200790fa897c2ece))
* **serialization-text:** propagate errors on malformed scalar parsing ([b90a043](https://github.com/microsoft/kiota-python/commit/b90a04381de11b87b6b3763ff027d689c65420cd))
* **serialization-text:** validate base64 decoding and isolate factory registry test ([0368634](https://github.com/microsoft/kiota-python/commit/03686347d4ecedcae1b412de415f676249875efe))
* **serialization:** allow empty content in factory guards and empty bytes deserialization ([8631a40](https://github.com/microsoft/kiota-python/commit/8631a405e4dea20a66efd7fb152a1907fbb8d710))

## [1.16.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.15.0...microsoft-kiota-serialization-text-v1.16.0) (2026-10-26)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.15.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.14.4...microsoft-kiota-serialization-text-v1.15.0) (2026-10-21)


### Features

* add Python 3.15 support to all packages ([0815ace](https://github.com/microsoft/kiota-python/commit/0815acee3423b7b186d5a144272e81a4e5504881))


### Bug Fixes

* **serialization-text:** parse "none" as the None_ enum member ([8e67b12](https://github.com/microsoft/kiota-python/commit/8e67b1212b994fa5f0efa1fd59c586093d175e54))
* **serialization-text:** parse "none" as the None_ enum member ([224a795](https://github.com/microsoft/kiota-python/commit/224a795b2c47eaf563c0bea5bbfbc2e086ce253b))
* **serialization-text:** write zero int, float and timedelta values ([0c05596](https://github.com/microsoft/kiota-python/commit/0c0559664503b12cbd69727667c5f48656590606))
* **serialization-text:** write zero int, float and timedelta values ([db5be5a](https://github.com/microsoft/kiota-python/commit/db5be5a378df32dc4d7a8185894b71cfa4a4b350))

## [1.14.4](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.14.3...microsoft-kiota-serialization-text-v1.14.4) (2026-10-14)


### Bug Fixes

* pass mypy --strict in the small packages and read "false" as False in text ([70a6190](https://github.com/microsoft/kiota-python/commit/70a61903afd0e126eea79ad9140a883f2eb999a0))

## [1.14.3](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.14.2...microsoft-kiota-serialization-text-v1.14.3) (2026-10-13)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.14.2](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.14.1...microsoft-kiota-serialization-text-v1.14.2) (2026-10-05)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.14.1](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.14.0...microsoft-kiota-serialization-text-v1.14.1) (2026-09-25)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.14.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.13.0...microsoft-kiota-serialization-text-v1.14.0) (2026-09-21)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.13.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.12.3...microsoft-kiota-serialization-text-v1.13.0) (2026-09-18)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.12.3](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.12.2...microsoft-kiota-serialization-text-v1.12.3) (2026-09-11)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.12.2](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.12.1...microsoft-kiota-serialization-text-v1.12.2) (2026-09-10)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.12.1](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.12.0...microsoft-kiota-serialization-text-v1.12.1) (2026-09-04)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.12.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.11.9...microsoft-kiota-serialization-text-v1.12.0) (2026-08-27)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.11.9](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.11.8...microsoft-kiota-serialization-text-v1.11.9) (2026-08-14)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.11.8](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.11.7...microsoft-kiota-serialization-text-v1.11.8) (2026-08-10)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.11.7](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.11.6...microsoft-kiota-serialization-text-v1.11.7) (2026-06-30)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.11.6](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.11.5...microsoft-kiota-serialization-text-v1.11.6) (2026-06-23)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.11.5](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.11.4...microsoft-kiota-serialization-text-v1.11.5) (2026-06-19)


### Bug Fixes

* update pytest constraint from 9.1.1 to 9.1.0 - pytest 9.1.1 does not exist ([#634](https://github.com/microsoft/kiota-python/issues/634)) ([2fd2f85](https://github.com/microsoft/kiota-python/commit/2fd2f85f6fc3b8aaedafd1249b7bf16e9dbf056c))

## [1.11.4](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.11.3...microsoft-kiota-serialization-text-v1.11.4) (2026-06-19)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.11.3](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.11.2...microsoft-kiota-serialization-text-v1.11.3) (2026-06-19)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.11.2](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.11.1...microsoft-kiota-serialization-text-v1.11.2) (2026-06-18)


### Bug Fixes

* **version:** bump version to 1.11.1 for all packages and update dependencies accordingly ([89cc424](https://github.com/microsoft/kiota-python/commit/89cc42432d8aeec3577153642bc74e81c013e944))
* **version:** bump version to 1.11.1 for all packages and update dependencies accordingly ([cfa9aab](https://github.com/microsoft/kiota-python/commit/cfa9aabf11152f515907ffaa176dd7be508a76aa))

## [1.11.1](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.11.0...microsoft-kiota-serialization-text-v1.11.1) (2026-06-16)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.11.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.10.3...microsoft-kiota-serialization-text-v1.11.0) (2026-06-16)


### Features

* **pipeline:** add Azure Pipelines configuration for building and publishing Kiota Python packages to PyPI ([#562](https://github.com/microsoft/kiota-python/issues/562)) ([a0e7a88](https://github.com/microsoft/kiota-python/commit/a0e7a883162da618219dc758a94dd058d05526f1))

## [1.10.3](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.10.2...microsoft-kiota-serialization-text-v1.10.3) (2026-06-07)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.10.2](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.10.1...microsoft-kiota-serialization-text-v1.10.2) (2026-05-28)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.10.1](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.10.0...microsoft-kiota-serialization-text-v1.10.1) (2026-04-08)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.10.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.9.10...microsoft-kiota-serialization-text-v1.10.0) (2026-04-07)


### Features

* drop support for Python 3.9 ([b1c6835](https://github.com/microsoft/kiota-python/commit/b1c6835912dc26e22f3e70534772762a49504c22))
* drop support for Python 3.9 ([f7e066f](https://github.com/microsoft/kiota-python/commit/f7e066f7defb6d265bfc5079b6a8ea96481f4e0a))


### Bug Fixes

* add Python 3.14 classifier to all pyproject.toml files ([6c13439](https://github.com/microsoft/kiota-python/commit/6c13439e4e514d08dadf5f7f4a2242556ba512e9))

## [1.9.10](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.9.9...microsoft-kiota-serialization-text-v1.9.10) (2026-03-12)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.9.9](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.9.8...microsoft-kiota-serialization-text-v1.9.9) (2026-03-02)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.9.8](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.9.7...microsoft-kiota-serialization-text-v1.9.8) (2025-12-29)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.9.7](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.9.6...microsoft-kiota-serialization-text-v1.9.7) (2025-09-09)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.9.6](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.9.5...microsoft-kiota-serialization-text-v1.9.6) (2025-08-21)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.9.5](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.9.4...microsoft-kiota-serialization-text-v1.9.5) (2025-07-18)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.9.4](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.9.3...microsoft-kiota-serialization-text-v1.9.4) (2025-06-27)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.9.3](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.9.2...microsoft-kiota-serialization-text-v1.9.3) (2025-03-24)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.9.2](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.9.1...microsoft-kiota-serialization-text-v1.9.2) (2025-02-06)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.9.1](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.9.0...microsoft-kiota-serialization-text-v1.9.1) (2025-01-29)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.9.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.8.0...microsoft-kiota-serialization-text-v1.9.0) (2025-01-20)


### Features

* adds support for python 13 ([f16ca00](https://github.com/microsoft/kiota-python/commit/f16ca0048b2408f3fe008f78afac3c67dd4a056d))
* adds support for python 13 ([0b49df0](https://github.com/microsoft/kiota-python/commit/0b49df04c0885d233044bd34affe3356af798fba))

## [1.8.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.7.1...microsoft-kiota-serialization-text-v1.8.0) (2025-01-17)


### Features

* remove pendulum from dependencies to prepare for 3.13 support ([8a66dc4](https://github.com/microsoft/kiota-python/commit/8a66dc486eccc10d370a2f0e6459b1c91757ddfa))

## [1.7.1](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.7.0...microsoft-kiota-serialization-text-v1.7.1) (2025-01-15)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.7.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.6.8...microsoft-kiota-serialization-text-v1.7.0) (2025-01-13)


### Features

* drop support for python 3.8 ([63e157b](https://github.com/microsoft/kiota-python/commit/63e157b2f90d92e360e94670fdaf01095f81e5c8))
* drop support for python 3.8 ([59f284b](https://github.com/microsoft/kiota-python/commit/59f284bb4dff90e468a97c15f2b9bba2fde529db))

## [1.6.8](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.6.7...microsoft-kiota-serialization-text-v1.6.8) (2025-01-02)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.6.7](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.6.6...microsoft-kiota-serialization-text-v1.6.7) (2024-12-17)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.6.6](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.6.5...microsoft-kiota-serialization-text-v1.6.6) (2024-12-05)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.6.5](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.6.4...microsoft-kiota-serialization-text-v1.6.5) (2024-12-05)


### Bug Fixes

* outdated documentation links ([f298ba2](https://github.com/microsoft/kiota-python/commit/f298ba2cf9d6fa3874bc248873f7270fb9499b7f))

## [1.6.4](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.6.3...microsoft-kiota-serialization-text-v1.6.4) (2024-12-04)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.6.3](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.6.2...microsoft-kiota-serialization-text-v1.6.3) (2024-12-02)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.6.2](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.6.1...microsoft-kiota-serialization-text-v1.6.2) (2024-11-11)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.6.1](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.6.0...microsoft-kiota-serialization-text-v1.6.1) (2024-11-09)


### Bug Fixes

* fixes typing issues discovered from github api generation ([92cf4c5](https://github.com/microsoft/kiota-python/commit/92cf4c5a33e67406f8f38d255c1ed990d95a7892))
* fixes typing issues discovered from github api generation ([6e68068](https://github.com/microsoft/kiota-python/commit/6e6806880b1fa0a43d63a97b937461d688e62ea0))

## [1.6.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.5.0...microsoft-kiota-serialization-text-v1.6.0) (2024-10-28)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.5.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.4.6...microsoft-kiota-serialization-text-v1.5.0) (2024-10-22)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.4.6](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.4.5...microsoft-kiota-serialization-text-v1.4.6) (2024-10-18)


### Bug Fixes

* fixes typing errors from integration tests for optional parameters ([87e036d](https://github.com/microsoft/kiota-python/commit/87e036d3dc56b2dfff9dd93134ea1aba66918b18))
* fixes typing errors from integration tests for optional parameters ([caea6f9](https://github.com/microsoft/kiota-python/commit/caea6f9e43d60434d7088f0c6499a6ddb9d7dc14))

## [1.4.5](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.4.4...microsoft-kiota-serialization-text-v1.4.5) (2024-10-16)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.4.4](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.4.3...microsoft-kiota-serialization-text-v1.4.4) (2024-10-16)


### Miscellaneous Chores

* **microsoft-kiota-serialization-text:** Synchronize microsoft-kiota versions

## [1.4.3](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-text-v1.4.1...microsoft-kiota-serialization-text-v1.4.3) (2024-10-16)


### Bug Fixes

* fixed type variable in enum writer method to align to reader methods ([d5ce1ec](https://github.com/microsoft/kiota-python/commit/d5ce1ec226b804dd949a2f3b52d1b0cb042fc062))
* include licence file in distribution package. ([645af28](https://github.com/microsoft/kiota-python/commit/645af285a6f97848b190c51199fda9f541e9027a))

## [1.4.1](https://github.com/microsoft/kiota-python/compare/v1.4.0...v1.4.1) (2024-10-15)


### Bug Fixes

* fixed type variable in enum writer method to align to reader methods ([d5ce1ec](https://github.com/microsoft/kiota-python/commit/d5ce1ec226b804dd949a2f3b52d1b0cb042fc062))
* include licence file in distribution package. ([645af28](https://github.com/microsoft/kiota-python/commit/645af285a6f97848b190c51199fda9f541e9027a))

## [1.4.0](https://github.com/microsoft/kiota-python/compare/v1.3.4...v1.4.0) (2024-10-14)


### Features

* setup release please. ([5411d15](https://github.com/microsoft/kiota-python/commit/5411d156ef08a623c6a463c09f1215a2b83ce3f0))
* setup release please. ([6842de0](https://github.com/microsoft/kiota-python/commit/6842de04a25552852b514c402b864c871ff2d6c6))

## [1.0.0] - 2023-10-31

### Added

### Changed

- GA release.

## [0.3.0] - 2023-10-19

### Added

### Changed

- Changed serialization callback methods to properties.

## [0.2.1] - 2023-06-14

### Added

- Added support for composed types serialization.

### Changed

- Changed writer from array to string to prevent writing of multiple values.
- Fixed bug with serializing enums.
