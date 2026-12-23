# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.19.2](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.19.1...microsoft-kiota-serialization-json-v1.19.2) (2026-12-23)


### Miscellaneous Chores

* **microsoft-kiota-serialization-json:** Synchronize microsoft-kiota versions

## [1.19.1](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.19.0...microsoft-kiota-serialization-json-v1.19.1) (2026-12-08)


### Bug Fixes

* **abstractions:** trim registry media types before lookup ([3ce8f87](https://github.com/microsoft/kiota-python/commit/3ce8f879012f4c022a8a7b485588fd7d67ae1c17))
* **abstractions:** trim registry media types before lookup ([0627c5c](https://github.com/microsoft/kiota-python/commit/0627c5c068f90839ab6a0eb58d8d90240e996776))
* **json:** reject booleans in numeric getters ([9ee867e](https://github.com/microsoft/kiota-python/commit/9ee867e102e77c036218bbe22b869c2b5f7500c1))
* **json:** reject booleans in numeric getters ([38a0ca7](https://github.com/microsoft/kiota-python/commit/38a0ca7b2f98df9845d1f390f48d4a91ed89162e))

## [1.19.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.18.0...microsoft-kiota-serialization-json-v1.19.0) (2026-11-26)


### Bug Fixes

* **json:** serialize falsy Parsable models ([b14a0a4](https://github.com/microsoft/kiota-python/commit/b14a0a4882cdd6146d9ca85c9bfdb589bf1d0d81))
* **json:** serialize falsy Parsable models ([b941221](https://github.com/microsoft/kiota-python/commit/b941221646e0edff5ea930413e752cac77c2b9a4))

## [1.18.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.17.0...microsoft-kiota-serialization-json-v1.18.0) (2026-11-16)


### Bug Fixes

* **abstractions:** parse native timedelta output ([2372830](https://github.com/microsoft/kiota-python/commit/23728306d9f15ae0ee83d9ee2f7a2bb42c810d29))
* **serialization:** format ISO durations without extra dependencies ([c2ee61d](https://github.com/microsoft/kiota-python/commit/c2ee61d88816b89b9179ec938a4de2d05e7d5be3))
* **serialization:** resolve declared enum wire values ([806ae5f](https://github.com/microsoft/kiota-python/commit/806ae5fe54ac18919bcfe9f573da3321fb1d47ca))
* **serialization:** resolve declared enum wire values ([d5d90f2](https://github.com/microsoft/kiota-python/commit/d5d90f215e28dcc58a38ea13d73c6fd61a666b0a))
* **serialization:** use ISO 8601 durations on the wire ([d6b0021](https://github.com/microsoft/kiota-python/commit/d6b0021c9d693f0cc679116a66cad264757bbbaa))
* **serialization:** use ISO durations and deprecate legacy parsing ([433b684](https://github.com/microsoft/kiota-python/commit/433b684521dd9255cf0c0fd33db47c83950a27dc))

## [1.17.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.16.0...microsoft-kiota-serialization-json-v1.17.0) (2026-11-05)


### Miscellaneous Chores

* **microsoft-kiota-serialization-json:** Synchronize microsoft-kiota versions

## [1.16.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.15.0...microsoft-kiota-serialization-json-v1.16.0) (2026-10-26)


### Miscellaneous Chores

* **microsoft-kiota-serialization-json:** Synchronize microsoft-kiota versions

## [1.15.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.14.4...microsoft-kiota-serialization-json-v1.15.0) (2026-10-21)


### Features

* add Python 3.15 support to all packages ([0815ace](https://github.com/microsoft/kiota-python/commit/0815acee3423b7b186d5a144272e81a4e5504881))


### Bug Fixes

* **json:** give on_start the object's own writer and pass the hooks to nested parse nodes ([a94454e](https://github.com/microsoft/kiota-python/commit/a94454eb5a9deac129c57f15a267198f2ed3e8fa))
* **json:** give on_start the object's own writer and pass the hooks to nested parse nodes ([7561811](https://github.com/microsoft/kiota-python/commit/75618111fcd836f23d6540a5007c13a5b43c0896))

## [1.14.4](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.14.3...microsoft-kiota-serialization-json-v1.14.4) (2026-10-14)


### Bug Fixes

* pass mypy --strict in the small packages and read "false" as False in text ([70a6190](https://github.com/microsoft/kiota-python/commit/70a61903afd0e126eea79ad9140a883f2eb999a0))

## [1.14.3](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.14.2...microsoft-kiota-serialization-json-v1.14.3) (2026-10-13)


### Miscellaneous Chores

* **microsoft-kiota-serialization-json:** Synchronize microsoft-kiota versions

## [1.14.2](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.14.1...microsoft-kiota-serialization-json-v1.14.2) (2026-10-05)


### Bug Fixes

* **abstractions:** raise ValueError for out-of-range timedelta strings ([#760](https://github.com/microsoft/kiota-python/issues/760)) ([2658939](https://github.com/microsoft/kiota-python/commit/26589398ff5ada8e8a35cb423afe64276991aad1))
* **json:** distinguish null from the none enum member ([9f98830](https://github.com/microsoft/kiota-python/commit/9f98830571512a6ec3053d62c1def91ac842ce6e))
* **json:** distinguish null from the none enum member ([7669fec](https://github.com/microsoft/kiota-python/commit/7669fec5210b89abf9e0e6d913e4437db817093b))

## [1.14.1](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.14.0...microsoft-kiota-serialization-json-v1.14.1) (2026-09-25)


### Bug Fixes

* **json:** preserve empty property names during serialization ([6071049](https://github.com/microsoft/kiota-python/commit/6071049b6ce675d63a92a17dd867d8d4802c5846))
* **json:** preserve falsy root values in serialized content ([8336f05](https://github.com/microsoft/kiota-python/commit/8336f0584be441a26659379372ea356aeddfc56d))

## [1.14.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.13.0...microsoft-kiota-serialization-json-v1.14.0) (2026-09-21)


### Miscellaneous Chores

* **microsoft-kiota-serialization-json:** Synchronize microsoft-kiota versions

## [1.13.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.12.3...microsoft-kiota-serialization-json-v1.13.0) (2026-09-18)


### Miscellaneous Chores

* **microsoft-kiota-serialization-json:** Synchronize microsoft-kiota versions

## [1.12.3](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.12.2...microsoft-kiota-serialization-json-v1.12.3) (2026-09-11)


### Bug Fixes

* **serialization-json:** serialize nested arrays recursively ([72ac184](https://github.com/microsoft/kiota-python/commit/72ac18414f60c578092520ea6f24489b61459c19))

## [1.12.2](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.12.1...microsoft-kiota-serialization-json-v1.12.2) (2026-09-10)


### Miscellaneous Chores

* **microsoft-kiota-serialization-json:** Synchronize microsoft-kiota versions

## [1.12.1](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.12.0...microsoft-kiota-serialization-json-v1.12.1) (2026-09-04)


### Miscellaneous Chores

* **microsoft-kiota-serialization-json:** Synchronize microsoft-kiota versions

## [1.12.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.11.9...microsoft-kiota-serialization-json-v1.12.0) (2026-08-27)


### Miscellaneous Chores

* **microsoft-kiota-serialization-json:** Synchronize microsoft-kiota versions

## [1.11.9](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.11.8...microsoft-kiota-serialization-json-v1.11.9) (2026-08-14)


### Miscellaneous Chores

* **microsoft-kiota-serialization-json:** Synchronize microsoft-kiota versions

## [1.11.8](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.11.7...microsoft-kiota-serialization-json-v1.11.8) (2026-08-10)


### Bug Fixes

* **json:** only convert unambiguous date/datetime/UUID strings in additional data ([b6a2c69](https://github.com/microsoft/kiota-python/commit/b6a2c69c96f17e74f605c928f4c9da4f66556af1))

## [1.11.7](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.11.6...microsoft-kiota-serialization-json-v1.11.7) (2026-06-30)


### Bug Fixes

* **json:** base64-decode bytes values on deserialization ([d5acedb](https://github.com/microsoft/kiota-python/commit/d5acedbc1c0f46470100b8e18adb3a5cd8755f75))
* **json:** base64-decode bytes values on deserialization ([d5acedb](https://github.com/microsoft/kiota-python/commit/d5acedbc1c0f46470100b8e18adb3a5cd8755f75))

## [1.11.6](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.11.5...microsoft-kiota-serialization-json-v1.11.6) (2026-06-23)


### Miscellaneous Chores

* **microsoft-kiota-serialization-json:** Synchronize microsoft-kiota versions

## [1.11.5](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.11.4...microsoft-kiota-serialization-json-v1.11.5) (2026-06-19)


### Bug Fixes

* update pytest constraint from 9.1.1 to 9.1.0 - pytest 9.1.1 does not exist ([#634](https://github.com/microsoft/kiota-python/issues/634)) ([2fd2f85](https://github.com/microsoft/kiota-python/commit/2fd2f85f6fc3b8aaedafd1249b7bf16e9dbf056c))

## [1.11.4](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.11.3...microsoft-kiota-serialization-json-v1.11.4) (2026-06-19)


### Miscellaneous Chores

* **microsoft-kiota-serialization-json:** Synchronize microsoft-kiota versions

## [1.11.3](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.11.2...microsoft-kiota-serialization-json-v1.11.3) (2026-06-19)


### Miscellaneous Chores

* **microsoft-kiota-serialization-json:** Synchronize microsoft-kiota versions

## [1.11.2](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.11.1...microsoft-kiota-serialization-json-v1.11.2) (2026-06-18)


### Bug Fixes

* **version:** bump version to 1.11.1 for all packages and update dependencies accordingly ([89cc424](https://github.com/microsoft/kiota-python/commit/89cc42432d8aeec3577153642bc74e81c013e944))
* **version:** bump version to 1.11.1 for all packages and update dependencies accordingly ([cfa9aab](https://github.com/microsoft/kiota-python/commit/cfa9aabf11152f515907ffaa176dd7be508a76aa))

## [1.11.1](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.11.0...microsoft-kiota-serialization-json-v1.11.1) (2026-06-16)


### Miscellaneous Chores

* **microsoft-kiota-serialization-json:** Synchronize microsoft-kiota versions

## [1.11.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.10.3...microsoft-kiota-serialization-json-v1.11.0) (2026-06-16)


### Features

* **pipeline:** add Azure Pipelines configuration for building and publishing Kiota Python packages to PyPI ([#562](https://github.com/microsoft/kiota-python/issues/562)) ([a0e7a88](https://github.com/microsoft/kiota-python/commit/a0e7a883162da618219dc758a94dd058d05526f1))

## [1.10.3](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.10.2...microsoft-kiota-serialization-json-v1.10.3) (2026-06-07)


### Miscellaneous Chores

* **microsoft-kiota-serialization-json:** Synchronize microsoft-kiota versions

## [1.10.2](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.10.1...microsoft-kiota-serialization-json-v1.10.2) (2026-05-28)


### Bug Fixes

* **json:** remove redundant guard in get_child_node ([b07b151](https://github.com/microsoft/kiota-python/commit/b07b1510a3e07a728b34cee1c5bf211f86b12e4c))
* **json:** remove redundant guard in get_child_node ([1230131](https://github.com/microsoft/kiota-python/commit/1230131d7a2d0c7a6e2f87ddeb68de4d71da7232)), closes [#559](https://github.com/microsoft/kiota-python/issues/559)

## [1.10.1](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.10.0...microsoft-kiota-serialization-json-v1.10.1) (2026-04-08)


### Bug Fixes

* reduce parse node allocations when deserializing primitive types for JSON and form formats ([9245692](https://github.com/microsoft/kiota-python/commit/9245692276ae16d2dde92f8bc3b0d563082b3a33))

## [1.10.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.9.10...microsoft-kiota-serialization-json-v1.10.0) (2026-04-07)


### Features

* drop support for Python 3.9 ([b1c6835](https://github.com/microsoft/kiota-python/commit/b1c6835912dc26e22f3e70534772762a49504c22))
* drop support for Python 3.9 ([f7e066f](https://github.com/microsoft/kiota-python/commit/f7e066f7defb6d265bfc5079b6a8ea96481f4e0a))


### Bug Fixes

* add Python 3.14 classifier to all pyproject.toml files ([6c13439](https://github.com/microsoft/kiota-python/commit/6c13439e4e514d08dadf5f7f4a2242556ba512e9))

## [1.9.10](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.9.9...microsoft-kiota-serialization-json-v1.9.10) (2026-03-12)


### Bug Fixes

* **serialization-json:** handle CSV string in get_collection_of_enum_values for flags enums ([a839f94](https://github.com/microsoft/kiota-python/commit/a839f94ba891b2ff5cb101145eb61092058d0fb5))
* **serialization-json:** handle CSV string in get_collection_of_enum_values for flags enums ([40e91b8](https://github.com/microsoft/kiota-python/commit/40e91b85e5501c21fd1378be644498d4efb12e36))

## [1.9.9](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.9.8...microsoft-kiota-serialization-json-v1.9.9) (2026-03-02)


### Miscellaneous Chores

* **microsoft-kiota-serialization-json:** Synchronize microsoft-kiota versions

## [1.9.8](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.9.7...microsoft-kiota-serialization-json-v1.9.8) (2025-12-29)


### Bug Fixes

* **json:** Fix composed type (oneOf) serialization returning empty object ([08e3cbf](https://github.com/microsoft/kiota-python/commit/08e3cbf5b7ecee1383285408c2c96da0e76b82f8))
* **json:** Fix composed type (oneOf) serialization returning empty object ([41d1397](https://github.com/microsoft/kiota-python/commit/41d1397e82a285d1a43cc439c437edb83a22361c))

## [1.9.7](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.9.6...microsoft-kiota-serialization-json-v1.9.7) (2025-09-09)


### Bug Fixes

* Allow ints to be written as floats in json_serializer ([f821d56](https://github.com/microsoft/kiota-python/commit/f821d56c7c4001bda30e38c1a68990cc7fb52296))

## [1.9.6](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.9.5...microsoft-kiota-serialization-json-v1.9.6) (2025-08-21)


### Miscellaneous Chores

* **microsoft-kiota-serialization-json:** Synchronize microsoft-kiota versions

## [1.9.5](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.9.4...microsoft-kiota-serialization-json-v1.9.5) (2025-07-18)


### Miscellaneous Chores

* **microsoft-kiota-serialization-json:** Synchronize microsoft-kiota versions

## [1.9.4](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.9.3...microsoft-kiota-serialization-json-v1.9.4) (2025-06-27)


### Bug Fixes

* events assignments should be checked ([2bc2908](https://github.com/microsoft/kiota-python/commit/2bc29087d1860a6ad3212a18888e928930979cc2))
* optional type definition for on before event in parse node ([d3806ca](https://github.com/microsoft/kiota-python/commit/d3806ca766412eb7390c8376b0e0337e9f6cce9e))

## [1.9.3](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.9.2...microsoft-kiota-serialization-json-v1.9.3) (2025-03-24)


### Bug Fixes

* serialize objects to bytes in a JSON compatible way ([060e361](https://github.com/microsoft/kiota-python/commit/060e361cb983f37302038dd08c8bc757d397c1f7))

## [1.9.2](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.9.1...microsoft-kiota-serialization-json-v1.9.2) (2025-02-06)


### Miscellaneous Chores

* **microsoft-kiota-serialization-json:** Synchronize microsoft-kiota versions

## [1.9.1](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.9.0...microsoft-kiota-serialization-json-v1.9.1) (2025-01-29)


### Miscellaneous Chores

* **microsoft-kiota-serialization-json:** Synchronize microsoft-kiota versions

## [1.9.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.8.0...microsoft-kiota-serialization-json-v1.9.0) (2025-01-20)


### Features

* adds support for python 13 ([f16ca00](https://github.com/microsoft/kiota-python/commit/f16ca0048b2408f3fe008f78afac3c67dd4a056d))
* adds support for python 13 ([0b49df0](https://github.com/microsoft/kiota-python/commit/0b49df04c0885d233044bd34affe3356af798fba))

## [1.8.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.7.1...microsoft-kiota-serialization-json-v1.8.0) (2025-01-17)


### Features

* remove pendulum from dependencies to prepare for 3.13 support ([8a66dc4](https://github.com/microsoft/kiota-python/commit/8a66dc486eccc10d370a2f0e6459b1c91757ddfa))

## [1.7.1](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.7.0...microsoft-kiota-serialization-json-v1.7.1) (2025-01-15)


### Bug Fixes

* bumps pendulum to a stable version ([dbda749](https://github.com/microsoft/kiota-python/commit/dbda749947f630a03bcd5b0311fbc072182ba355))
* bumps pendulum to a stable version ([75b302f](https://github.com/microsoft/kiota-python/commit/75b302f9a8763ee7f674a627478cd19491c1d555))

## [1.7.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.6.8...microsoft-kiota-serialization-json-v1.7.0) (2025-01-13)


### Features

* drop support for python 3.8 ([63e157b](https://github.com/microsoft/kiota-python/commit/63e157b2f90d92e360e94670fdaf01095f81e5c8))
* drop support for python 3.8 ([59f284b](https://github.com/microsoft/kiota-python/commit/59f284bb4dff90e468a97c15f2b9bba2fde529db))

## [1.6.8](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.6.7...microsoft-kiota-serialization-json-v1.6.8) (2025-01-02)


### Miscellaneous Chores

* **microsoft-kiota-serialization-json:** Synchronize microsoft-kiota versions

## [1.6.7](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.6.6...microsoft-kiota-serialization-json-v1.6.7) (2024-12-17)


### Bug Fixes

* numerical strings parsing ([ab1a6c1](https://github.com/microsoft/kiota-python/commit/ab1a6c11bd41139220dc5c6fc75979c8ea8475b5))

## [1.6.6](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.6.5...microsoft-kiota-serialization-json-v1.6.6) (2024-12-05)


### Miscellaneous Chores

* **microsoft-kiota-serialization-json:** Synchronize microsoft-kiota versions

## [1.6.5](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.6.4...microsoft-kiota-serialization-json-v1.6.5) (2024-12-05)


### Bug Fixes

* outdated documentation links ([f298ba2](https://github.com/microsoft/kiota-python/commit/f298ba2cf9d6fa3874bc248873f7270fb9499b7f))

## [1.6.4](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.6.3...microsoft-kiota-serialization-json-v1.6.4) (2024-12-04)


### Miscellaneous Chores

* **microsoft-kiota-serialization-json:** Synchronize microsoft-kiota versions

## [1.6.3](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.6.2...microsoft-kiota-serialization-json-v1.6.3) (2024-12-02)


### Miscellaneous Chores

* **microsoft-kiota-serialization-json:** Synchronize microsoft-kiota versions

## [1.6.2](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.6.1...microsoft-kiota-serialization-json-v1.6.2) (2024-11-11)


### Miscellaneous Chores

* **microsoft-kiota-serialization-json:** Synchronize microsoft-kiota versions

## [1.6.1](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.6.0...microsoft-kiota-serialization-json-v1.6.1) (2024-11-09)


### Bug Fixes

* fixes typing issues discovered from github api generation ([92cf4c5](https://github.com/microsoft/kiota-python/commit/92cf4c5a33e67406f8f38d255c1ed990d95a7892))
* fixes typing issues discovered from github api generation ([6e68068](https://github.com/microsoft/kiota-python/commit/6e6806880b1fa0a43d63a97b937461d688e62ea0))

## [1.6.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.5.0...microsoft-kiota-serialization-json-v1.6.0) (2024-10-28)


### Miscellaneous Chores

* **microsoft-kiota-serialization-json:** Synchronize microsoft-kiota versions

## [1.5.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.4.6...microsoft-kiota-serialization-json-v1.5.0) (2024-10-22)


### Miscellaneous Chores

* **microsoft-kiota-serialization-json:** Synchronize microsoft-kiota versions

## [1.4.6](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.4.5...microsoft-kiota-serialization-json-v1.4.6) (2024-10-18)


### Bug Fixes

* fixes typing errors from integration tests for optional parameters ([87e036d](https://github.com/microsoft/kiota-python/commit/87e036d3dc56b2dfff9dd93134ea1aba66918b18))
* fixes typing errors from integration tests for optional parameters ([caea6f9](https://github.com/microsoft/kiota-python/commit/caea6f9e43d60434d7088f0c6499a6ddb9d7dc14))

## [1.4.5](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.4.4...microsoft-kiota-serialization-json-v1.4.5) (2024-10-16)


### Bug Fixes

* correctly serialize None in a list ([fd975c2](https://github.com/microsoft/kiota-python/commit/fd975c21fe4206796239a6049afa765277efec3f))

## [1.4.4](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.4.3...microsoft-kiota-serialization-json-v1.4.4) (2024-10-16)


### Miscellaneous Chores

* **microsoft-kiota-serialization-json:** Synchronize microsoft-kiota versions

## [1.4.3](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-serialization-json-v1.4.1...microsoft-kiota-serialization-json-v1.4.3) (2024-10-16)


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

## [1.3.3] - 2024-10-03

### Fixed

- Fixed an issue where `pendulum.DateTime` objects were not properly serialized by `JsonSerializationWriter`. Now, `pendulum.DateTime` objects are correctly recognized as subclasses of `datetime.datetime` and serialized accordingly.

## [1.3.2] - 2024-09-10

### Added

- Fixed numeric strings from being parsed as Datetime objects to being parsed as strings.
- Only parse to Datetime objects that conform to ISO 8601 format.

## [1.3.1] - 2024-08-23

### Added

- Fixed 4-digit numeric strings from being parsed as Datetime objects to being parsed as strings.

## [1.3.0] - 2024-07-26

### Added

- Support `dict[str, Any]` and `list[dict[str, Any]]` when writing additional data.

### Changed

- Fixed a bug where date time deserialization would fail because of empty strings.
- Fixed a bug where float deserialization if the number represented qualified as an int.

## [1.2.0] - 2024-04-09

### Added

### Changed

- Enhanced error handling: Enabled silent failure when an enum key is not available

## [1.1.0] - 2024-02-29

### Added

### Changed

- Support objects and collections when writing additional data.

## [1.0.1] - 2023-12-16

### Added

### Changed

- Bump pendulum to v3.0.0b1 for python 3.12 support.

## [1.0.0] - 2023-10-31

### Added

### Changed

- GA release

## [0.4.2] - 2023-10-11

### Added

### Changed

- Switched from python-dateutil to pendulum for parsing datetime types.

## [0.4.1] - 2023-09-21

### Added

### Changed

- Allow passing of valid strings as values for datetime and UUID fields.

## [0.4.0] - 2023-07-27

### Added

### Changed

- Enabled backing store support

## [0.3.7] - 2023-07-04

### Added

### Changed

- Fixes the key assignment to the writer in write_bytes_value.

## [0.3.6] - 2023-06-27

### Added

### Changed

- Fixed a bug with loading json response in method to get root parse node.

## [0.3.5] - 2023-06-14

### Added

- Added support for composed types (de)serialization.

### Changed

- Fixed a bug with assigning field values.

## [0.3.4] - 2023-05-17

### Added

### Changed

- Fixed a bug with assigning field values.

## [0.3.3] - 2023-04-27

### Added

### Changed

- Fixed a bug with deserializing collection of enum values.

## [0.3.2] - 2023-04-27

### Added

### Changed

- Fixed a bug with deserializing models with additional data.

## [0.3.1] - 2023-03-20

### Added

### Changed

- Fixed a bug with deserializing bytes responses.

## [0.3.0] - 2023-03-09

### Added

### Changed

- Switched from snake casing api response keys to prevent mismatch scenarios.
- Fixed a bug with getting child node using deserializer identifier

## [0.2.2] - 2023-02-21

### Added

### Changed

- Fixed a bug with deserializing 'None' string values in enums.
