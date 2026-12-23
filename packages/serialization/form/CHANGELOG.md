# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## Unreleased

### Added

### Changed

## [1.19.2](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.19.1...microsoft-kiota-serialization-form-v1.19.2) (2026-12-23)


### Miscellaneous Chores

* **microsoft-kiota-serialization-form:** Synchronize microsoft-kiota versions

## [1.19.1](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.19.0...microsoft-kiota-serialization-form-v1.19.1) (2026-12-08)


### Bug Fixes

* **form:** do not strip whitespace in boolean values ([fc57cb7](https://github.com/microsoft/kiota-python/commit/fc57cb76498a8dc722d8843a99235cd602b93a4a))
* **form:** keep unset and keyless object writes working ([b0d3ecf](https://github.com/microsoft/kiota-python/commit/b0d3ecfb8fa079303ce16409944419765cc80267))
* **form:** only convert canonical date-time, date and UUID strings ([e011afa](https://github.com/microsoft/kiota-python/commit/e011afa2e1c1459aa4852ff1a5bd5a63b28d21cf))
* **form:** only convert unambiguous date/datetime/UUID strings in additional data ([71d9e18](https://github.com/microsoft/kiota-python/commit/71d9e18fc8a09c55768cee6a8219668a14c4f5b4))
* **form:** only convert unambiguous date/datetime/UUID strings in additional data ([60a0e30](https://github.com/microsoft/kiota-python/commit/60a0e30198de184c608f9b5a23872f8d0a2bfe82))
* **form:** preserve whitespace in parsed field values ([f34e776](https://github.com/microsoft/kiota-python/commit/f34e776e36a5ace7baa975e770fb78597d8c5bd8))
* **form:** preserve whitespace in parsed field values ([03eddb2](https://github.com/microsoft/kiota-python/commit/03eddb26b69e6b2792c579ed33d16c2bc1ea48fa))
* **form:** raise for nested objects instead of writing them into the parent body ([d939776](https://github.com/microsoft/kiota-python/commit/d939776e3e94fc8865af14bb7b4f777bc222e75c))
* **form:** raise for nested objects instead of writing them into the parent body ([0b19f9b](https://github.com/microsoft/kiota-python/commit/0b19f9b9c1bd2b7ef46b12995ffa740d304bacab)), closes [#946](https://github.com/microsoft/kiota-python/issues/946)
* **form:** restore writer depth when a nested object is rejected ([41ed42a](https://github.com/microsoft/kiota-python/commit/41ed42a65854a99a9bb8bcc0e801b7aaf4013118))
* **form:** return None for invalid boolean values ([e556b60](https://github.com/microsoft/kiota-python/commit/e556b60c36eb45bd2f0ccae62b51ab8e46049b4e))
* **form:** return None for values that are not true or false in get_bool_value ([5085c2d](https://github.com/microsoft/kiota-python/commit/5085c2d981c017b436281de01eeffb92e1d8745e))

## [1.19.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.18.0...microsoft-kiota-serialization-form-v1.19.0) (2026-11-26)


### Miscellaneous Chores

* **microsoft-kiota-serialization-form:** Synchronize microsoft-kiota versions

## [1.18.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.17.0...microsoft-kiota-serialization-form-v1.18.0) (2026-11-16)


### Bug Fixes

* **abstractions:** parse native timedelta output ([2372830](https://github.com/microsoft/kiota-python/commit/23728306d9f15ae0ee83d9ee2f7a2bb42c810d29))
* **form:** preserve whitespace in field names ([1cc664f](https://github.com/microsoft/kiota-python/commit/1cc664f190aa0bac36eaf6902c982cb4f6b122a0))
* **form:** preserve whitespace in field names ([ad320e1](https://github.com/microsoft/kiota-python/commit/ad320e1449e90ab3e6f6ae99323a8e669ee95060))
* **serialization:** format ISO durations without extra dependencies ([c2ee61d](https://github.com/microsoft/kiota-python/commit/c2ee61d88816b89b9179ec938a4de2d05e7d5be3))
* **serialization:** use ISO 8601 durations on the wire ([d6b0021](https://github.com/microsoft/kiota-python/commit/d6b0021c9d693f0cc679116a66cad264757bbbaa))
* **serialization:** use ISO durations and deprecate legacy parsing ([433b684](https://github.com/microsoft/kiota-python/commit/433b684521dd9255cf0c0fd33db47c83950a27dc))

## [1.17.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.16.0...microsoft-kiota-serialization-form-v1.17.0) (2026-11-05)


### Bug Fixes

* **form:** base64-decode bytes values on deserialization ([69a040a](https://github.com/microsoft/kiota-python/commit/69a040a3e083f927fcaa1af6873f4980c130c639))
* **form:** base64-decode bytes values on deserialization ([acbf899](https://github.com/microsoft/kiota-python/commit/acbf899bb2f72db5855fe9c2848d0504481d07f7))
* **serialization-form:** handle OverflowError safely in FormParseNode.try_get_anything ([b7eff3b](https://github.com/microsoft/kiota-python/commit/b7eff3b888ba115dcfac9c9d46d87591624d26f2))
* **serialization-form:** refine value presence guards and lifecycle dispatch in FormSerializationWriter ([f7095f5](https://github.com/microsoft/kiota-python/commit/f7095f56c613ef3e33331eab0ac53fbc98b158e5))
* **serialization-form:** support bytes in write_collection_of_primitive_values and write_any_value ([3cd7885](https://github.com/microsoft/kiota-python/commit/3cd7885e539ea96128142442987afe4324d88ac8))
* **serialization-form:** support bytes serialization and zero duration handling ([99380ea](https://github.com/microsoft/kiota-python/commit/99380ea6d86d83d13d11ccb858ece485dae1d46b))
* **serialization-form:** support zero timedelta in write_timedelta_value ([28d4497](https://github.com/microsoft/kiota-python/commit/28d44979d5fbfe8c2f640105934f1a8e5cae6964))

## [1.16.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.15.0...microsoft-kiota-serialization-form-v1.16.0) (2026-10-26)


### Miscellaneous Chores

* **microsoft-kiota-serialization-form:** Synchronize microsoft-kiota versions

## [1.15.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.14.4...microsoft-kiota-serialization-form-v1.15.0) (2026-10-21)


### Features

* add Python 3.15 support to all packages ([0815ace](https://github.com/microsoft/kiota-python/commit/0815acee3423b7b186d5a144272e81a4e5504881))


### Bug Fixes

* **serialization-form:** serialize enum members consistently ([88ff81a](https://github.com/microsoft/kiota-python/commit/88ff81a0a7399109e2b2d4ced059de7852e59ad7))
* **serialization-form:** serialize enum members consistently ([da8bdb7](https://github.com/microsoft/kiota-python/commit/da8bdb7e5874d1bf563eadefa4ec66e5cddf2aee))

## [1.14.4](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.14.3...microsoft-kiota-serialization-form-v1.14.4) (2026-10-14)


### Bug Fixes

* pass mypy --strict in the small packages and read "false" as False in text ([70a6190](https://github.com/microsoft/kiota-python/commit/70a61903afd0e126eea79ad9140a883f2eb999a0))
* **serialization-form:** preserve additional data values ([d672077](https://github.com/microsoft/kiota-python/commit/d6720770727d46b73a91408905af107d3abd4595))
* **serialization-form:** preserve additional data values ([dd04035](https://github.com/microsoft/kiota-python/commit/dd040358e25342684a7690ba839c11d94af5eaf6))

## [1.14.3](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.14.2...microsoft-kiota-serialization-form-v1.14.3) (2026-10-13)


### Bug Fixes

* **serialization-form:** decode collection elements exactly once ([83be2e2](https://github.com/microsoft/kiota-python/commit/83be2e2fe012182b1f1b74428adf6d48ca920ab1))
* **serialization-form:** decode collection elements exactly once ([22893db](https://github.com/microsoft/kiota-python/commit/22893db6a351c05335d9913ce3f61d633e4d5ae7))
* **serialization-form:** preserve whitespace in string values ([06e7026](https://github.com/microsoft/kiota-python/commit/06e70261aadfea43d5e5e96c5640c9345f8ff3be))
* **serialization-form:** preserve whitespace in string values ([3dc5580](https://github.com/microsoft/kiota-python/commit/3dc5580abe640436b521e0449fc0c4ace9834755))

## [1.14.2](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.14.1...microsoft-kiota-serialization-form-v1.14.2) (2026-10-05)


### Bug Fixes

* **abstractions:** raise ValueError for out-of-range timedelta strings ([#760](https://github.com/microsoft/kiota-python/issues/760)) ([2658939](https://github.com/microsoft/kiota-python/commit/26589398ff5ada8e8a35cb423afe64276991aad1))

## [1.14.1](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.14.0...microsoft-kiota-serialization-form-v1.14.1) (2026-09-25)


### Miscellaneous Chores

* **microsoft-kiota-serialization-form:** Synchronize microsoft-kiota versions

## [1.14.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.13.0...microsoft-kiota-serialization-form-v1.14.0) (2026-09-21)


### Miscellaneous Chores

* **microsoft-kiota-serialization-form:** Synchronize microsoft-kiota versions

## [1.13.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.12.3...microsoft-kiota-serialization-form-v1.13.0) (2026-09-18)


### Miscellaneous Chores

* **microsoft-kiota-serialization-form:** Synchronize microsoft-kiota versions

## [1.12.3](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.12.2...microsoft-kiota-serialization-form-v1.12.3) (2026-09-11)


### Bug Fixes

* **serialization-form:** omit the root object assignment prefix ([be31baf](https://github.com/microsoft/kiota-python/commit/be31baf206e8a8255e26fec96628e19efef0c93d))

## [1.12.2](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.12.1...microsoft-kiota-serialization-form-v1.12.2) (2026-09-10)


### Miscellaneous Chores

* **microsoft-kiota-serialization-form:** Synchronize microsoft-kiota versions

## [1.12.1](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.12.0...microsoft-kiota-serialization-form-v1.12.1) (2026-09-04)


### Miscellaneous Chores

* **microsoft-kiota-serialization-form:** Synchronize microsoft-kiota versions

## [1.12.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.11.9...microsoft-kiota-serialization-form-v1.12.0) (2026-08-27)


### Miscellaneous Chores

* **microsoft-kiota-serialization-form:** Synchronize microsoft-kiota versions

## [1.11.9](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.11.8...microsoft-kiota-serialization-form-v1.11.9) (2026-08-14)


### Miscellaneous Chores

* **microsoft-kiota-serialization-form:** Synchronize microsoft-kiota versions

## [1.11.8](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.11.7...microsoft-kiota-serialization-form-v1.11.8) (2026-08-10)


### Miscellaneous Chores

* **microsoft-kiota-serialization-form:** Synchronize microsoft-kiota versions

## [1.11.7](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.11.6...microsoft-kiota-serialization-form-v1.11.7) (2026-06-30)


### Miscellaneous Chores

* **microsoft-kiota-serialization-form:** Synchronize microsoft-kiota versions

## [1.11.6](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.11.5...microsoft-kiota-serialization-form-v1.11.6) (2026-06-23)


### Miscellaneous Chores

* **microsoft-kiota-serialization-form:** Synchronize microsoft-kiota versions

## [1.11.5](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.11.4...microsoft-kiota-serialization-form-v1.11.5) (2026-06-19)


### Bug Fixes

* update pytest constraint from 9.1.1 to 9.1.0 - pytest 9.1.1 does not exist ([#634](https://github.com/microsoft/kiota-python/issues/634)) ([2fd2f85](https://github.com/microsoft/kiota-python/commit/2fd2f85f6fc3b8aaedafd1249b7bf16e9dbf056c))

## [1.11.4](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.11.3...microsoft-kiota-serialization-form-v1.11.4) (2026-06-19)


### Miscellaneous Chores

* **microsoft-kiota-serialization-form:** Synchronize microsoft-kiota versions

## [1.11.3](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.11.2...microsoft-kiota-serialization-form-v1.11.3) (2026-06-19)


### Miscellaneous Chores

* **microsoft-kiota-serialization-form:** Synchronize microsoft-kiota versions

## [1.11.2](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.11.1...microsoft-kiota-serialization-form-v1.11.2) (2026-06-18)


### Bug Fixes

* **version:** bump version to 1.11.1 for all packages and update dependencies accordingly ([89cc424](https://github.com/microsoft/kiota-python/commit/89cc42432d8aeec3577153642bc74e81c013e944))
* **version:** bump version to 1.11.1 for all packages and update dependencies accordingly ([cfa9aab](https://github.com/microsoft/kiota-python/commit/cfa9aabf11152f515907ffaa176dd7be508a76aa))

## [1.11.1](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.11.0...microsoft-kiota-serialization-form-v1.11.1) (2026-06-16)


### Miscellaneous Chores

* **microsoft-kiota-serialization-form:** Synchronize microsoft-kiota versions

## [1.11.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.10.3...microsoft-kiota-serialization-form-v1.11.0) (2026-06-16)


### Features

* **pipeline:** add Azure Pipelines configuration for building and publishing Kiota Python packages to PyPI ([#562](https://github.com/microsoft/kiota-python/issues/562)) ([a0e7a88](https://github.com/microsoft/kiota-python/commit/a0e7a883162da618219dc758a94dd058d05526f1))

## [1.10.3](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.10.2...microsoft-kiota-serialization-form-v1.10.3) (2026-06-07)


### Miscellaneous Chores

* **microsoft-kiota-serialization-form:** Synchronize microsoft-kiota versions

## [1.10.2](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.10.1...microsoft-kiota-serialization-form-v1.10.2) (2026-05-28)


### Miscellaneous Chores

* **microsoft-kiota-serialization-form:** Synchronize microsoft-kiota versions

## [1.10.1](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.10.0...microsoft-kiota-serialization-form-v1.10.1) (2026-04-08)


### Bug Fixes

* reduce parse node allocations when deserializing primitive types for JSON and form formats ([9245692](https://github.com/microsoft/kiota-python/commit/9245692276ae16d2dde92f8bc3b0d563082b3a33))

## [1.10.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.9.10...microsoft-kiota-serialization-form-v1.10.0) (2026-04-07)


### Features

* drop support for Python 3.9 ([b1c6835](https://github.com/microsoft/kiota-python/commit/b1c6835912dc26e22f3e70534772762a49504c22))
* drop support for Python 3.9 ([f7e066f](https://github.com/microsoft/kiota-python/commit/f7e066f7defb6d265bfc5079b6a8ea96481f4e0a))


### Bug Fixes

* add Python 3.14 classifier to all pyproject.toml files ([6c13439](https://github.com/microsoft/kiota-python/commit/6c13439e4e514d08dadf5f7f4a2242556ba512e9))

## [1.9.10](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.9.9...microsoft-kiota-serialization-form-v1.9.10) (2026-03-12)


### Miscellaneous Chores

* **microsoft-kiota-serialization-form:** Synchronize microsoft-kiota versions

## [1.9.9](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.9.8...microsoft-kiota-serialization-form-v1.9.9) (2026-03-02)


### Miscellaneous Chores

* **microsoft-kiota-serialization-form:** Synchronize microsoft-kiota versions

## [1.9.8](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.9.7...microsoft-kiota-serialization-form-v1.9.8) (2025-12-29)


### Miscellaneous Chores

* **microsoft-kiota-serialization-form:** Synchronize microsoft-kiota versions

## [1.9.7](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.9.6...microsoft-kiota-serialization-form-v1.9.7) (2025-09-09)


### Miscellaneous Chores

* **microsoft-kiota-serialization-form:** Synchronize microsoft-kiota versions

## [1.9.6](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.9.5...microsoft-kiota-serialization-form-v1.9.6) (2025-08-21)


### Miscellaneous Chores

* **microsoft-kiota-serialization-form:** Synchronize microsoft-kiota versions

## [1.9.5](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.9.4...microsoft-kiota-serialization-form-v1.9.5) (2025-07-18)


### Miscellaneous Chores

* **microsoft-kiota-serialization-form:** Synchronize microsoft-kiota versions

## [1.9.4](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.9.3...microsoft-kiota-serialization-form-v1.9.4) (2025-06-27)


### Bug Fixes

* events assignments should be checked ([2bc2908](https://github.com/microsoft/kiota-python/commit/2bc29087d1860a6ad3212a18888e928930979cc2))
* optional type definition for on before event in parse node ([d3806ca](https://github.com/microsoft/kiota-python/commit/d3806ca766412eb7390c8376b0e0337e9f6cce9e))

## [1.9.3](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.9.2...microsoft-kiota-serialization-form-v1.9.3) (2025-03-24)


### Miscellaneous Chores

* **microsoft-kiota-serialization-form:** Synchronize microsoft-kiota versions

## [1.9.2](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.9.1...microsoft-kiota-serialization-form-v1.9.2) (2025-02-06)


### Miscellaneous Chores

* **microsoft-kiota-serialization-form:** Synchronize microsoft-kiota versions

## [1.9.1](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.9.0...microsoft-kiota-serialization-form-v1.9.1) (2025-01-29)


### Miscellaneous Chores

* **microsoft-kiota-serialization-form:** Synchronize microsoft-kiota versions

## [1.9.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.8.0...microsoft-kiota-serialization-form-v1.9.0) (2025-01-20)


### Features

* adds support for python 13 ([f16ca00](https://github.com/microsoft/kiota-python/commit/f16ca0048b2408f3fe008f78afac3c67dd4a056d))
* adds support for python 13 ([0b49df0](https://github.com/microsoft/kiota-python/commit/0b49df04c0885d233044bd34affe3356af798fba))

## [1.8.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.7.1...microsoft-kiota-serialization-form-v1.8.0) (2025-01-17)


### Features

* remove pendulum from dependencies to prepare for 3.13 support ([8a66dc4](https://github.com/microsoft/kiota-python/commit/8a66dc486eccc10d370a2f0e6459b1c91757ddfa))

## [1.7.1](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.7.0...microsoft-kiota-serialization-form-v1.7.1) (2025-01-15)


### Bug Fixes

* bumps pendulum to a stable version ([dbda749](https://github.com/microsoft/kiota-python/commit/dbda749947f630a03bcd5b0311fbc072182ba355))
* bumps pendulum to a stable version ([75b302f](https://github.com/microsoft/kiota-python/commit/75b302f9a8763ee7f674a627478cd19491c1d555))

## [1.7.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.6.8...microsoft-kiota-serialization-form-v1.7.0) (2025-01-13)


### Features

* drop support for python 3.8 ([63e157b](https://github.com/microsoft/kiota-python/commit/63e157b2f90d92e360e94670fdaf01095f81e5c8))
* drop support for python 3.8 ([59f284b](https://github.com/microsoft/kiota-python/commit/59f284bb4dff90e468a97c15f2b9bba2fde529db))

## [1.6.8](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.6.7...microsoft-kiota-serialization-form-v1.6.8) (2025-01-02)


### Miscellaneous Chores

* **microsoft-kiota-serialization-form:** Synchronize microsoft-kiota versions

## [1.6.7](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.6.6...microsoft-kiota-serialization-form-v1.6.7) (2024-12-17)


### Miscellaneous Chores

* **microsoft-kiota-serialization-form:** Synchronize microsoft-kiota versions

## [1.6.6](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.6.5...microsoft-kiota-serialization-form-v1.6.6) (2024-12-05)


### Miscellaneous Chores

* **microsoft-kiota-serialization-form:** Synchronize microsoft-kiota versions

## [1.6.5](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.6.4...microsoft-kiota-serialization-form-v1.6.5) (2024-12-05)


### Bug Fixes

* outdated documentation links ([f298ba2](https://github.com/microsoft/kiota-python/commit/f298ba2cf9d6fa3874bc248873f7270fb9499b7f))

## [1.6.4](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.6.3...microsoft-kiota-serialization-form-v1.6.4) (2024-12-04)


### Miscellaneous Chores

* **microsoft-kiota-serialization-form:** Synchronize microsoft-kiota versions

## [1.6.3](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.6.2...microsoft-kiota-serialization-form-v1.6.3) (2024-12-02)


### Miscellaneous Chores

* **microsoft-kiota-serialization-form:** Synchronize microsoft-kiota versions

## [1.6.2](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.6.1...microsoft-kiota-serialization-form-v1.6.2) (2024-11-11)


### Miscellaneous Chores

* **microsoft-kiota-serialization-form:** Synchronize microsoft-kiota versions

## [1.6.1](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.6.0...microsoft-kiota-serialization-form-v1.6.1) (2024-11-09)


### Bug Fixes

* fixes typing issues discovered from github api generation ([92cf4c5](https://github.com/microsoft/kiota-python/commit/92cf4c5a33e67406f8f38d255c1ed990d95a7892))
* fixes typing issues discovered from github api generation ([6e68068](https://github.com/microsoft/kiota-python/commit/6e6806880b1fa0a43d63a97b937461d688e62ea0))

## [1.6.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.5.0...microsoft-kiota-serialization-form-v1.6.0) (2024-10-28)


### Miscellaneous Chores

* **microsoft-kiota-serialization-form:** Synchronize microsoft-kiota versions

## [1.5.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.4.6...microsoft-kiota-serialization-form-v1.5.0) (2024-10-22)


### Miscellaneous Chores

* **microsoft-kiota-serialization-form:** Synchronize microsoft-kiota versions

## [1.4.6](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.4.5...microsoft-kiota-serialization-form-v1.4.6) (2024-10-18)


### Bug Fixes

* fixes typing errors from integration tests for optional parameters ([87e036d](https://github.com/microsoft/kiota-python/commit/87e036d3dc56b2dfff9dd93134ea1aba66918b18))
* fixes typing errors from integration tests for optional parameters ([caea6f9](https://github.com/microsoft/kiota-python/commit/caea6f9e43d60434d7088f0c6499a6ddb9d7dc14))

## [1.4.5](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.4.4...microsoft-kiota-serialization-form-v1.4.5) (2024-10-16)


### Miscellaneous Chores

* **microsoft-kiota-serialization-form:** Synchronize microsoft-kiota versions

## [1.4.4](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.4.3...microsoft-kiota-serialization-form-v1.4.4) (2024-10-16)


### Miscellaneous Chores

* **microsoft-kiota-serialization-form:** Synchronize microsoft-kiota versions

## [1.4.3](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-form-v1.4.1...microsoft-kiota-serialization-form-v1.4.3) (2024-10-16)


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

## [0.1.1] - 2024-02-21

### Added

- Added a check to prevent form serialization from supporting nested

### Removed

- Removed a null check for keys during the serialization process.

### Changed

## [0.1.0] - 2024-02-21

### Added

- Added support for URI-form encoded serialization for Python.

### Changed
