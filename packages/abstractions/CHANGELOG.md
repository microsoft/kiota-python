# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.19.2](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.19.1...microsoft-kiota-abstractions-v1.19.2) (2026-12-23)


### Bug Fixes

* **authentication:** enforce API-key transport and redirect boundaries ([2049984](https://github.com/microsoft/kiota-python/commit/20499847987e6afc07b72587dbc52ae9995eb20c))
* **authentication:** enforce API-key transport and redirect boundaries ([7737654](https://github.com/microsoft/kiota-python/commit/7737654d5e9f82a9e68e76a89b08957e4263dbf2))

## [1.19.1](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.19.0...microsoft-kiota-abstractions-v1.19.1) (2026-12-08)


### Bug Fixes

* **abstractions:** enumerate stored list values ([d4519ac](https://github.com/microsoft/kiota-python/commit/d4519ac93da838551670dff2d73de438e2674f45))
* **abstractions:** enumerate stored list values ([6fed47b](https://github.com/microsoft/kiota-python/commit/6fed47baa7aa5e74d24e01b1b503ab959e17ce30))
* **abstractions:** preserve empty string header values ([044ca4c](https://github.com/microsoft/kiota-python/commit/044ca4c44c572d8d87f9d9b749df55c8197f114c))
* **abstractions:** serialize timedelta path and query parameters as ISO 8601 durations ([d26d813](https://github.com/microsoft/kiota-python/commit/d26d8134f96568b745236667de2ac85ec324cdd6))
* **abstractions:** serialize timedelta path and query parameters as ISO 8601 durations ([cc56c11](https://github.com/microsoft/kiota-python/commit/cc56c113e0f8b882679748212aa69e657d83be7c)), closes [#924](https://github.com/microsoft/kiota-python/issues/924)
* **abstractions:** tolerate subscribers removed during notification ([32fd503](https://github.com/microsoft/kiota-python/commit/32fd503f21c91cc4cd1dd6b7ca3f5291b73dbf19))
* **abstractions:** tolerate subscribers removed during notification ([c1664bf](https://github.com/microsoft/kiota-python/commit/c1664bf6c55001ec5a376d2d7d0ba8a249465702))
* **abstractions:** trim registry media types before lookup ([3ce8f87](https://github.com/microsoft/kiota-python/commit/3ce8f879012f4c022a8a7b485588fd7d67ae1c17))
* **abstractions:** trim registry media types before lookup ([0627c5c](https://github.com/microsoft/kiota-python/commit/0627c5c068f90839ab6a0eb58d8d90240e996776))

## [1.19.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.18.0...microsoft-kiota-abstractions-v1.19.0) (2026-11-26)


### Bug Fixes

* **abstractions:** keep the caller's path parameters when a raw url i… ([1b5e479](https://github.com/microsoft/kiota-python/commit/1b5e4798d246f2c38a5aaaa75e4bdbc32797b906))
* **abstractions:** keep the caller's path parameters when a raw url is set ([7f054a4](https://github.com/microsoft/kiota-python/commit/7f054a4fea2815ef8922cd3afb1a057d88cfad8b))
* **abstractions:** keep the original part name in multipart bodies ([da31e65](https://github.com/microsoft/kiota-python/commit/da31e654802af6c4c60a678fdefcc1f57b410b26))
* **abstractions:** keep the original part name in multipart bodies ([ec93289](https://github.com/microsoft/kiota-python/commit/ec932892e89c11f70253eccca145ceab63a01cdb))

## [1.18.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.17.0...microsoft-kiota-abstractions-v1.18.0) (2026-11-16)


### Bug Fixes

* **abstractions:** filter None elements in parameter collection sanitization ([21ba298](https://github.com/microsoft/kiota-python/commit/21ba298922094e37dd07a6a44fd7e86163c9e0b4))
* **abstractions:** generate a new multipart boundary for each instance ([45012c1](https://github.com/microsoft/kiota-python/commit/45012c132fd9d996718e6a50fe16d507a3562b8e))
* **abstractions:** generate a new multipart boundary for each instance ([6d274c2](https://github.com/microsoft/kiota-python/commit/6d274c2dbd73ccf79e36117451743c34d85a1b20))
* **abstractions:** improve parameter collection sanitization and ISO duration validation ([80718a1](https://github.com/microsoft/kiota-python/commit/80718a12c1147fa5dcb29f10b0d0ee125460488c))
* **abstractions:** match registered media types case-insensitively ([bc0f4bf](https://github.com/microsoft/kiota-python/commit/bc0f4bf272ceaf30fb16e25be2f5db5fbaeebee6))
* **abstractions:** normalize enum collections regardless of None entries ([f452a14](https://github.com/microsoft/kiota-python/commit/f452a140e09cd3e3b773fe24b38dbd890a27dcd5))
* **abstractions:** normalize factory registration without registry scans ([22ed9d6](https://github.com/microsoft/kiota-python/commit/22ed9d609aec5615e8d5ee3df4bd7e06acacdd6e))
* **abstractions:** normalize media types during registration ([dff1133](https://github.com/microsoft/kiota-python/commit/dff11331b004dea9595b658dce2bd14ed4ae2118))
* **abstractions:** parse native timedelta output ([2372830](https://github.com/microsoft/kiota-python/commit/23728306d9f15ae0ee83d9ee2f7a2bb42c810d29))
* **abstractions:** preserve datetime fold in request parameters ([37ed438](https://github.com/microsoft/kiota-python/commit/37ed43879765136059eaa3b85a205c817ef978be))
* **abstractions:** preserve datetime fold in request parameters ([718e81a](https://github.com/microsoft/kiota-python/commit/718e81adcbe12eb7e379b494dcffa7a5f264b7c5))
* **abstractions:** reject duration strings without components in ISO duration parser ([0cfe6ae](https://github.com/microsoft/kiota-python/commit/0cfe6ae39559d852a7f80bb48e502cd13c96de28))
* **abstractions:** validate allowed hosts and access token provider in BaseBearerTokenAuthenticationProvider ([b97fdd0](https://github.com/microsoft/kiota-python/commit/b97fdd0486f28db520a6f8ca9d29e90d20877fee))
* **abstractions:** validate allowed hosts and access token provider in BaseBearerTokenAuthenticationProvider ([a1be7b6](https://github.com/microsoft/kiota-python/commit/a1be7b68ea3a0990c175227b63b4af7f10ba4fd4))
* **serialization:** use ISO 8601 durations on the wire ([d6b0021](https://github.com/microsoft/kiota-python/commit/d6b0021c9d693f0cc679116a66cad264757bbbaa))
* **serialization:** use ISO durations and deprecate legacy parsing ([433b684](https://github.com/microsoft/kiota-python/commit/433b684521dd9255cf0c0fd33db47c83950a27dc))

## [1.17.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.16.0...microsoft-kiota-abstractions-v1.17.0) (2026-11-05)


### Bug Fixes

* **abstractions:** allow empty byte and string values in MultipartBody.add_or_replace_part ([ad0e411](https://github.com/microsoft/kiota-python/commit/ad0e4111c538d4d75787c3cdc1a7086c4d4bf75e))
* **abstractions:** allow empty part values and relax adapter requirement in MultipartBody ([08d0694](https://github.com/microsoft/kiota-python/commit/08d069428eb3046b4723395e8a40cffd300d04d0))
* **abstractions:** eliminate mutable defaults and preserve blank query params in ApiKeyAuthenticationProvider ([367c1b6](https://github.com/microsoft/kiota-python/commit/367c1b6a8dcb66d3a38aa6525b050f08843a950a))
* **abstractions:** fix typo in _get_content_disposition and only require request_adapter for parsable parts ([dcce492](https://github.com/microsoft/kiota-python/commit/dcce49293ed08b67a8c46d36e806c045a0eaf437))
* **abstractions:** improve authentication providers robustness and allowed hosts handling ([7f0ea78](https://github.com/microsoft/kiota-python/commit/7f0ea78ffe1784fabd5d7619d07227b9f9c240e1))
* **abstractions:** improve headers initialization and error handling in BaseBearerTokenAuthenticationProvider ([cb507a8](https://github.com/microsoft/kiota-python/commit/cb507a8d20ac1fa55f81e09906485134ea1c4e57))
* **abstractions:** remove private method alias _get_comtent_disposition ([3c38789](https://github.com/microsoft/kiota-python/commit/3c3878957b59f9eba6d78a9452dafb8bd3616357))
* **abstractions:** return early on unallowed hosts in ApiKeyAuthenticationProvider ([cd3576e](https://github.com/microsoft/kiota-python/commit/cd3576e2fd614aa2dc40416d804e4e80c5a8bc02))
* **abstractions:** safely handle missing header values and normalize return in remove_value ([99e64dd](https://github.com/microsoft/kiota-python/commit/99e64ddfa0705f638f82b2b9bd2121bf31d453cb))
* **abstractions:** safely handle missing values and normalize return in HeadersCollection.remove_value ([ec30d23](https://github.com/microsoft/kiota-python/commit/ec30d232052648fbe21df80d6bd0edd2a59f50ba))
* **serialization-text:** preserve empty string and bytes values and handle malformed inputs ([d277b5b](https://github.com/microsoft/kiota-python/commit/d277b5b266abdf3fe7b81550e5dbd29f74cf6704))
* **serialization-text:** validate base64 decoding and isolate factory registry test ([0368634](https://github.com/microsoft/kiota-python/commit/03686347d4ecedcae1b412de415f676249875efe))
* **serialization:** allow empty content in factory guards and empty bytes deserialization ([8631a40](https://github.com/microsoft/kiota-python/commit/8631a405e4dea20a66efd7fb152a1907fbb8d710))

## [1.16.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.15.0...microsoft-kiota-abstractions-v1.16.0) (2026-10-26)


### Features

* **abstractions:** enhance HeadersCollection usability and dict interoperability ([745dfee](https://github.com/microsoft/kiota-python/commit/745dfee8b19e7edf92aa4917c2df3c4970abd6f2))
* **abstractions:** enhance HeadersCollection usability and dict interoperability ([f4c60bd](https://github.com/microsoft/kiota-python/commit/f4c60bdb39717ae0d59f34fad221f2acd788bb9e)), closes [#208](https://github.com/microsoft/kiota-python/issues/208)


### Bug Fixes

* **abstractions:** enhance request information sanitization, span naming, and option removal ([b06fe42](https://github.com/microsoft/kiota-python/commit/b06fe4270f78c084c7e438973233241aff4053a0))
* **abstractions:** enhance request information sanitization, span naming, and option removal ([1456681](https://github.com/microsoft/kiota-python/commit/1456681749456fa1c3103493957cc9b8a7fdbcd5))
* **abstractions:** include Enum in set_content_from_scalar values type annotation ([051931a](https://github.com/microsoft/kiota-python/commit/051931a451b72d18f783124b0b94fa96264e4361))
* **abstractions:** normalize allowed hosts, reject userinfo, and validate URL structure ([babb5fd](https://github.com/microsoft/kiota-python/commit/babb5fd0f2dbc742f4ab3f72b456fbf0bd043448))
* **abstractions:** normalize allowed hosts, reject userinfo, and validate URL structure ([0fa72db](https://github.com/microsoft/kiota-python/commit/0fa72dbe2addcb6d31c3f6bdba26023387bf28e9))
* **abstractions:** reject blank hosts and malformed userinfo, update azure provider tests ([e4f3228](https://github.com/microsoft/kiota-python/commit/e4f3228bdbaf5a3ab40d8e0f99f785a47e26f580))

## [1.15.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.14.4...microsoft-kiota-abstractions-v1.15.0) (2026-10-21)


### Features

* add Python 3.15 support to all packages ([0815ace](https://github.com/microsoft/kiota-python/commit/0815acee3423b7b186d5a144272e81a4e5504881))


### Bug Fixes

* **abstractions:** keep single value headers to one value when added as a string ([bfa3c9b](https://github.com/microsoft/kiota-python/commit/bfa3c9b7e5efe320874320d87a3631f1cc71ba70))
* **abstractions:** keep single value headers to one value when added as a string ([2b04343](https://github.com/microsoft/kiota-python/commit/2b043437ffb559f3572bb61d63f0ce1743dd653f)), closes [#818](https://github.com/microsoft/kiota-python/issues/818)
* **abstractions:** loop over the store keys in the initialization setter ([0fa3b1f](https://github.com/microsoft/kiota-python/commit/0fa3b1f7b75d729f0bdc43421a5f25675c1d2907))
* **abstractions:** pass mypy --strict in request_information and the small modules ([7a50266](https://github.com/microsoft/kiota-python/commit/7a50266881c78e59a0444b72c1a5e535e2a46dfa))
* **abstractions:** pass mypy --strict in request_information and the small modules ([3141cf8](https://github.com/microsoft/kiota-python/commit/3141cf8f490f8c6b385f1bec35a255d16b09c000))
* **abstractions:** pass mypy --strict in store and fix the backing store bugs it shows ([213fe0a](https://github.com/microsoft/kiota-python/commit/213fe0a1f14812a539a491cbb9a9ecc45bf8b38f))
* **abstractions:** pass mypy --strict in store and fix the backing store bugs it shows ([650235a](https://github.com/microsoft/kiota-python/commit/650235a1723f7c272fd445d411c5a11f5208b919))
* **abstractions:** pass mypy --strict in the proxy factories and turn on strict for kiota_abstractions ([511be47](https://github.com/microsoft/kiota-python/commit/511be4712410a6eedbb47c254ca20ec418bc36cd))
* **abstractions:** pass mypy --strict in the proxy factories and turn on strict for kiota_abstractions ([3926998](https://github.com/microsoft/kiota-python/commit/3926998d79418a2948f3d5898b7ea8ffe4af7756))
* **abstractions:** subscribe list items once and keep list sizes fresh in the backing store ([76720dc](https://github.com/microsoft/kiota-python/commit/76720dc0d950c70b8dc37dbf1a9c9b7be722c944))
* **abstractions:** subscribe list items once and keep list sizes fresh in the backing store ([723f291](https://github.com/microsoft/kiota-python/commit/723f291cf341f3f5d71ea651ec30de6397984e9b))

## [1.14.4](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.14.3...microsoft-kiota-abstractions-v1.14.4) (2026-10-14)


### Bug Fixes

* **abstractions:** default the type params of RequestAdapter and ParsableFactory ([47b8104](https://github.com/microsoft/kiota-python/commit/47b8104025a0bf60de004ea1406a32433e8fff38))
* keep RequestType importable and make HttpxRequestAdapter a RequestAdapter[httpx.Request] ([0ad6349](https://github.com/microsoft/kiota-python/commit/0ad634987cd847b33a6f797242e77849a91e5f55))
* pass mypy --strict in the small packages and read "false" as False in text ([70a6190](https://github.com/microsoft/kiota-python/commit/70a61903afd0e126eea79ad9140a883f2eb999a0))

## [1.14.3](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.14.2...microsoft-kiota-abstractions-v1.14.3) (2026-10-13)


### Bug Fixes

* declare public exports for strict type checkers and ship py.typed in bundle ([cf69dc3](https://github.com/microsoft/kiota-python/commit/cf69dc39e530affebb05cde8f7613f0412c09dcb))
* declare public exports for strict type checkers and ship py.typed in bundle ([8a657b4](https://github.com/microsoft/kiota-python/commit/8a657b4756583a81a8213fa7cee7fe70ac4a34e3))

## [1.14.2](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.14.1...microsoft-kiota-abstractions-v1.14.2) (2026-10-05)


### Bug Fixes

* **abstractions:** raise ValueError for out-of-range timedelta strings ([#760](https://github.com/microsoft/kiota-python/issues/760)) ([2658939](https://github.com/microsoft/kiota-python/commit/26589398ff5ada8e8a35cb423afe64276991aad1))

## [1.14.1](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.14.0...microsoft-kiota-abstractions-v1.14.1) (2026-09-25)


### Bug Fixes

* **abstractions:** give each RequestInformation its own path_parameters dict ([e336ff8](https://github.com/microsoft/kiota-python/commit/e336ff8887fbe3e56f154760ac75442984769d4b))
* **abstractions:** give each RequestInformation its own path_parameters dict ([3ca6799](https://github.com/microsoft/kiota-python/commit/3ca6799377761a83c9facb9e38474902a0b98b29))
* **json:** preserve empty property names during serialization ([6071049](https://github.com/microsoft/kiota-python/commit/6071049b6ce675d63a92a17dd867d8d4802c5846))
* **multipart:** serialize JSON parts as root objects ([79455e0](https://github.com/microsoft/kiota-python/commit/79455e0f7d57d05f8b37d27bcb4a431ed039621d))

## [1.14.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.13.0...microsoft-kiota-abstractions-v1.14.0) (2026-09-21)


### Features

* add support for the HTTP QUERY verb (RFC 10008) ([ade9630](https://github.com/microsoft/kiota-python/commit/ade96300e1bdb7899a13ec87a1506f84bd40036f))
* Add support for the HTTP QUERY verb (RFC 10008) ([6fbde05](https://github.com/microsoft/kiota-python/commit/6fbde052933da03d5ce3078a567bf744ab45a017))

## [1.13.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.12.3...microsoft-kiota-abstractions-v1.13.0) (2026-09-18)


### Miscellaneous Chores

* **microsoft-kiota-abstractions:** Synchronize microsoft-kiota versions

## [1.12.3](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.12.2...microsoft-kiota-abstractions-v1.12.3) (2026-09-11)


### Miscellaneous Chores

* **microsoft-kiota-abstractions:** Synchronize microsoft-kiota versions

## [1.12.2](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.12.1...microsoft-kiota-abstractions-v1.12.2) (2026-09-10)


### Bug Fixes

* give each request configuration and headers inspection handler its own HeadersCollection ([e1d47d6](https://github.com/microsoft/kiota-python/commit/e1d47d66cab7f356ce6f495268816917c15b255c))
* lead APIError's string form with the error message ([b306b55](https://github.com/microsoft/kiota-python/commit/b306b55fe1f2dd0eda0d735acb5d4527f4257d77))

## [1.12.1](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.12.0...microsoft-kiota-abstractions-v1.12.1) (2026-09-04)


### Miscellaneous Chores

* **microsoft-kiota-abstractions:** Synchronize microsoft-kiota versions

## [1.12.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.11.9...microsoft-kiota-abstractions-v1.12.0) (2026-08-27)


### Features

* Add wildcard host matching to AllowedHostsValidator ([386e7b9](https://github.com/microsoft/kiota-python/commit/386e7b97f45ead68f58ea040d86ea1ec37cfd02d))

## [1.11.9](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.11.8...microsoft-kiota-abstractions-v1.11.9) (2026-08-14)


### Bug Fixes

* **multipart:** strip stray CRLF appended to string part values in MultipartBody.serialize ([bb6764a](https://github.com/microsoft/kiota-python/commit/bb6764a9b848a4107ae7382839ef864e77683d48))

## [1.11.8](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.11.7...microsoft-kiota-abstractions-v1.11.8) (2026-08-10)


### Miscellaneous Chores

* **microsoft-kiota-abstractions:** Synchronize microsoft-kiota versions

## [1.11.7](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.11.6...microsoft-kiota-abstractions-v1.11.7) (2026-06-30)


### Miscellaneous Chores

* **microsoft-kiota-abstractions:** Synchronize microsoft-kiota versions

## [1.11.6](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.11.5...microsoft-kiota-abstractions-v1.11.6) (2026-06-23)


### Miscellaneous Chores

* **microsoft-kiota-abstractions:** Synchronize microsoft-kiota versions

## [1.11.5](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.11.4...microsoft-kiota-abstractions-v1.11.5) (2026-06-19)


### Bug Fixes

* update pytest constraint from 9.1.1 to 9.1.0 - pytest 9.1.1 does not exist ([#634](https://github.com/microsoft/kiota-python/issues/634)) ([2fd2f85](https://github.com/microsoft/kiota-python/commit/2fd2f85f6fc3b8aaedafd1249b7bf16e9dbf056c))

## [1.11.4](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.11.3...microsoft-kiota-abstractions-v1.11.4) (2026-06-19)


### Miscellaneous Chores

* **microsoft-kiota-abstractions:** Synchronize microsoft-kiota versions

## [1.11.3](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.11.2...microsoft-kiota-abstractions-v1.11.3) (2026-06-19)


### Miscellaneous Chores

* **microsoft-kiota-abstractions:** Synchronize microsoft-kiota versions

## [1.11.2](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.11.1...microsoft-kiota-abstractions-v1.11.2) (2026-06-18)


### Bug Fixes

* **version:** bump version to 1.11.1 for all packages and update dependencies accordingly ([89cc424](https://github.com/microsoft/kiota-python/commit/89cc42432d8aeec3577153642bc74e81c013e944))
* **version:** bump version to 1.11.1 for all packages and update dependencies accordingly ([cfa9aab](https://github.com/microsoft/kiota-python/commit/cfa9aabf11152f515907ffaa176dd7be508a76aa))

## [1.11.1](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.11.0...microsoft-kiota-abstractions-v1.11.1) (2026-06-16)


### Bug Fixes

* **abstractions:** trigger release ([#576](https://github.com/microsoft/kiota-python/issues/576)) ([619bb4b](https://github.com/microsoft/kiota-python/commit/619bb4b65131ea2b60f2a53d640a638a359d9a0f))

## [1.11.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.10.3...microsoft-kiota-abstractions-v1.11.0) (2026-06-16)


### Features

* **pipeline:** add Azure Pipelines configuration for building and publishing Kiota Python packages to PyPI ([#562](https://github.com/microsoft/kiota-python/issues/562)) ([a0e7a88](https://github.com/microsoft/kiota-python/commit/a0e7a883162da618219dc758a94dd058d05526f1))


### Bug Fixes

* validate URL host against allowed hosts whitelist ([#573](https://github.com/microsoft/kiota-python/issues/573)) ([8755f70](https://github.com/microsoft/kiota-python/commit/8755f7026763e0cf30d13d01ac46f48fd26798ff))

## [1.10.3](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.10.2...microsoft-kiota-abstractions-v1.10.3) (2026-06-07)


### Miscellaneous Chores

* **microsoft-kiota-abstractions:** Synchronize microsoft-kiota versions

## [1.10.2](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.10.1...microsoft-kiota-abstractions-v1.10.2) (2026-05-28)


### Miscellaneous Chores

* **microsoft-kiota-abstractions:** Synchronize microsoft-kiota versions

## [1.10.1](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.10.0...microsoft-kiota-abstractions-v1.10.1) (2026-04-08)


### Miscellaneous Chores

* **microsoft-kiota-abstractions:** Synchronize microsoft-kiota versions

## [1.10.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.9.10...microsoft-kiota-abstractions-v1.10.0) (2026-04-07)


### Features

* drop support for Python 3.9 ([b1c6835](https://github.com/microsoft/kiota-python/commit/b1c6835912dc26e22f3e70534772762a49504c22))
* drop support for Python 3.9 ([f7e066f](https://github.com/microsoft/kiota-python/commit/f7e066f7defb6d265bfc5079b6a8ea96481f4e0a))


### Bug Fixes

* add Python 3.14 classifier to all pyproject.toml files ([6c13439](https://github.com/microsoft/kiota-python/commit/6c13439e4e514d08dadf5f7f4a2242556ba512e9))

## [1.9.10](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.9.9...microsoft-kiota-abstractions-v1.9.10) (2026-03-12)


### Miscellaneous Chores

* **microsoft-kiota-abstractions:** Synchronize microsoft-kiota versions

## [1.9.9](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.9.8...microsoft-kiota-abstractions-v1.9.9) (2026-03-02)


### Miscellaneous Chores

* **microsoft-kiota-abstractions:** Synchronize microsoft-kiota versions

## [1.9.8](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.9.7...microsoft-kiota-abstractions-v1.9.8) (2025-12-29)


### Miscellaneous Chores

* **microsoft-kiota-abstractions:** Synchronize microsoft-kiota versions

## [1.9.7](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.9.6...microsoft-kiota-abstractions-v1.9.7) (2025-09-09)


### Miscellaneous Chores

* **microsoft-kiota-abstractions:** Synchronize microsoft-kiota versions

## [1.9.6](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.9.5...microsoft-kiota-abstractions-v1.9.6) (2025-08-21)


### Miscellaneous Chores

* **microsoft-kiota-abstractions:** Synchronize microsoft-kiota versions

## [1.9.5](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.9.4...microsoft-kiota-abstractions-v1.9.5) (2025-07-18)


### Miscellaneous Chores

* **microsoft-kiota-abstractions:** Synchronize microsoft-kiota versions

## [1.9.4](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.9.3...microsoft-kiota-abstractions-v1.9.4) (2025-06-27)


### Bug Fixes

* optional type definition for on before event in parse node ([d3806ca](https://github.com/microsoft/kiota-python/commit/d3806ca766412eb7390c8376b0e0337e9f6cce9e))
* optional type definition for on before event in parse node ([d832cdc](https://github.com/microsoft/kiota-python/commit/d832cdcdb693288fadff62e4f867414cb1679de0))

## [1.9.3](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.9.2...microsoft-kiota-abstractions-v1.9.3) (2025-03-24)


### Miscellaneous Chores

* **microsoft-kiota-abstractions:** Synchronize microsoft-kiota versions

## [1.9.2](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.9.1...microsoft-kiota-abstractions-v1.9.2) (2025-02-06)


### Miscellaneous Chores

* **microsoft-kiota-abstractions:** Synchronize microsoft-kiota versions

## [1.9.1](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.9.0...microsoft-kiota-abstractions-v1.9.1) (2025-01-29)


### Bug fixes

* ensure valid hosts do no contain a scheme (http or https) ([9a69be4](https://github.com/microsoft/kiota-python/pull/461/commits/9a69be445d18f4205811fc6ea000ccfb27f8e07a))

### Miscellaneous Chores

* **microsoft-kiota-abstractions:** Synchronize microsoft-kiota versions

## [1.9.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.8.0...microsoft-kiota-abstractions-v1.9.0) (2025-01-20)


### Features

* adds support for python 13 ([f16ca00](https://github.com/microsoft/kiota-python/commit/f16ca0048b2408f3fe008f78afac3c67dd4a056d))
* adds support for python 13 ([0b49df0](https://github.com/microsoft/kiota-python/commit/0b49df04c0885d233044bd34affe3356af798fba))

## [1.8.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.7.1...microsoft-kiota-abstractions-v1.8.0) (2025-01-17)


### Features

* remove pendulum from dependencies to prepare for 3.13 support ([8a66dc4](https://github.com/microsoft/kiota-python/commit/8a66dc486eccc10d370a2f0e6459b1c91757ddfa))

## [1.7.1](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.7.0...microsoft-kiota-abstractions-v1.7.1) (2025-01-15)


### Miscellaneous Chores

* **microsoft-kiota-abstractions:** Synchronize microsoft-kiota versions

## [1.7.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.6.8...microsoft-kiota-abstractions-v1.7.0) (2025-01-13)


### Features

* drop support for python 3.8 ([63e157b](https://github.com/microsoft/kiota-python/commit/63e157b2f90d92e360e94670fdaf01095f81e5c8))
* drop support for python 3.8 ([59f284b](https://github.com/microsoft/kiota-python/commit/59f284bb4dff90e468a97c15f2b9bba2fde529db))

## [1.6.8](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.6.7...microsoft-kiota-abstractions-v1.6.8) (2025-01-02)


### Miscellaneous Chores

* **microsoft-kiota-abstractions:** Synchronize microsoft-kiota versions

## [1.6.7](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.6.6...microsoft-kiota-abstractions-v1.6.7) (2024-12-17)


### Miscellaneous Chores

* **microsoft-kiota-abstractions:** Synchronize microsoft-kiota versions

## [1.6.6](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.6.5...microsoft-kiota-abstractions-v1.6.6) (2024-12-05)


### Miscellaneous Chores

* **microsoft-kiota-abstractions:** Synchronize microsoft-kiota versions

## [1.6.5](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.6.4...microsoft-kiota-abstractions-v1.6.5) (2024-12-05)


### Bug Fixes

* outdated documentation links ([f298ba2](https://github.com/microsoft/kiota-python/commit/f298ba2cf9d6fa3874bc248873f7270fb9499b7f))

## [1.6.4](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.6.3...microsoft-kiota-abstractions-v1.6.4) (2024-12-04)


### Miscellaneous Chores

* **microsoft-kiota-abstractions:** Synchronize microsoft-kiota versions

## [1.6.3](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.6.2...microsoft-kiota-abstractions-v1.6.3) (2024-12-02)


### Miscellaneous Chores

* **microsoft-kiota-abstractions:** Synchronize microsoft-kiota versions

## [1.6.2](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.6.1...microsoft-kiota-abstractions-v1.6.2) (2024-11-11)


### Bug Fixes

* fixes date-time in requests to align with std-uritemplate 2.0.0 ([58be436](https://github.com/microsoft/kiota-python/commit/58be43668cd55e4a3adb8ad01181841ca4e14a40))
* fixes date-time in requests to align with std-uritemplate 2.0.0 ([35ff436](https://github.com/microsoft/kiota-python/commit/35ff4364bfa00cb828c5f233da039a76a808e43d))

## [1.6.1](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.6.0...microsoft-kiota-abstractions-v1.6.1) (2024-11-09)


### Bug Fixes

* fixes typing issues discovered from github api generation ([92cf4c5](https://github.com/microsoft/kiota-python/commit/92cf4c5a33e67406f8f38d255c1ed990d95a7892))
* fixes typing issues discovered from github api generation ([6e68068](https://github.com/microsoft/kiota-python/commit/6e6806880b1fa0a43d63a97b937461d688e62ea0))
* type information for collection of primitives ([b3afe83](https://github.com/microsoft/kiota-python/commit/b3afe83e8ee979a246ed15d24490f6ac8df546bb))

## [1.6.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.5.0...microsoft-kiota-abstractions-v1.6.0) (2024-10-28)


### Features

* add support for MultipartBody filename parameter ([50aa7e3](https://github.com/microsoft/kiota-python/commit/50aa7e3149e9c2b13360463e129a9db20e9987ab))

## [1.5.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.4.6...microsoft-kiota-abstractions-v1.5.0) (2024-10-22)


### Miscellaneous Chores

* **microsoft-kiota-abstractions:** Synchronize microsoft-kiota versions

## [1.4.6](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.4.5...microsoft-kiota-abstractions-v1.4.6) (2024-10-18)


### Bug Fixes

* fixes typing errors from integration tests for optional parameters ([87e036d](https://github.com/microsoft/kiota-python/commit/87e036d3dc56b2dfff9dd93134ea1aba66918b18))
* fixes typing errors from integration tests for optional parameters ([caea6f9](https://github.com/microsoft/kiota-python/commit/caea6f9e43d60434d7088f0c6499a6ddb9d7dc14))

## [1.4.5](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.4.4...microsoft-kiota-abstractions-v1.4.5) (2024-10-16)


### Miscellaneous Chores

* **microsoft-kiota-abstractions:** Synchronize microsoft-kiota versions

## [1.4.4](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.4.3...microsoft-kiota-abstractions-v1.4.4) (2024-10-16)


### Miscellaneous Chores

* **microsoft-kiota-abstractions:** Synchronize microsoft-kiota versions

## [1.4.3](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-abstractions-v1.4.2...microsoft-kiota-abstractions-v1.4.3) (2024-10-16)


### Bug Fixes

* fixed missing install command before release ([4b02a38](https://github.com/microsoft/kiota-python/commit/4b02a38abfa30897431a92815a6eb1f7b5824803))
* fixed missing install command before release ([1928ba1](https://github.com/microsoft/kiota-python/commit/1928ba157a05036b4fb1c7868cf0d54b0949f58d))
* fixed type variable in enum writer method to align to reader methods ([d5ce1ec](https://github.com/microsoft/kiota-python/commit/d5ce1ec226b804dd949a2f3b52d1b0cb042fc062))
* include licence file in distribution package. ([645af28](https://github.com/microsoft/kiota-python/commit/645af285a6f97848b190c51199fda9f541e9027a))

## [1.4.2](https://github.com/microsoft/kiota-python/compare/v1.4.1...v1.4.2) (2024-10-15)


### Bug Fixes

* fixed missing install command before release ([4b02a38](https://github.com/microsoft/kiota-python/commit/4b02a38abfa30897431a92815a6eb1f7b5824803))
* fixed missing install command before release ([1928ba1](https://github.com/microsoft/kiota-python/commit/1928ba157a05036b4fb1c7868cf0d54b0949f58d))

## [1.4.1](https://github.com/microsoft/kiota-python/compare/v1.4.0...v1.4.1) (2024-10-15)


### Bug Fixes

* fixed type variable in enum writer method to align to reader methods ([d5ce1ec](https://github.com/microsoft/kiota-python/commit/d5ce1ec226b804dd949a2f3b52d1b0cb042fc062))
* include licence file in distribution package. ([645af28](https://github.com/microsoft/kiota-python/commit/645af285a6f97848b190c51199fda9f541e9027a))

## [1.4.0](https://github.com/microsoft/kiota-python/compare/v1.3.4...v1.4.0) (2024-10-14)


### Features

* setup release please. ([5411d15](https://github.com/microsoft/kiota-python/commit/5411d156ef08a623c6a463c09f1215a2b83ce3f0))
* setup release please. ([6842de0](https://github.com/microsoft/kiota-python/commit/6842de04a25552852b514c402b864c871ff2d6c6))


### Bug Fixes

* bumps required open telemetry version ([2b8cee1](https://github.com/microsoft/kiota-python/commit/2b8cee10db7ca87545d18b37d8d60af4474e0dd4))
* bumps required open telemetry version ([7f5bc94](https://github.com/microsoft/kiota-python/commit/7f5bc940ec748ca17c4118e75e81e1efff52642f))

## [1.3.3] - 2024-05-21

### Added

### Changed

- Adds support for guid and date parameters in the url. [#245](https://github.com/microsoft/kiota-abstractions-python/issues/245)

## [1.3.2] - 2024-03-25

### Added

### Changed

- Moved DeprecationWarning to __post_init__ of BaseRequestConfiguration. [microsoft/kiota#250](https://github.com/microsoft/kiota-abstractions-python/pull/250)

## [1.3.1] - 2024-03-05

### Added

### Changed

- Fixed a bug with serialization of parsable multipart body due to unsubscriptable argument type.

## [1.3.0] - 2024-02-28

### Added

- Added multipart body class to support multipart serialization. [microsoft/kiota#3030](https://github.com/microsoft/kiota/issues/3030)

### Changed

## [1.2.0] - 2024-01-31

### Added

- Added methods in request information to reduce the amount of code being generated. [microsoft/kiota#3695](https://github.com/microsoft/kiota/issues/3695)

### Changed

- Fixed an issue where path and query parameters of enum type would not be expanded properly. [microsoft/kiota#3783](https://github.com/microsoft/kiota/issues/3783)

## [1.1.0] - 2024-01-25

### Added

- Added an abstract class to mark composed type wrappers and facilitate serialization.

### Changed

## [1.0.0] - 2023-10-31

### Added

### Changed

- GA release

## [0.9.1] - 2023-10-25

### Added

### Changed

- Initialize headers in BaseRequestConfiguration to a HeadersCollection instance

## [0.9.0] - 2023-10-10

### Added

- Added a content type parameter to the set stream content method in request information.

### Changed

- Added dedicated HeadersCollection class to manage request headers.

## [0.8.7] - 2023-10-05

### Added

- Added a try_add method for request headers

### Changed

## [0.8.6] - 2023-09-19

### Added

### Changed

- Updated BaseRequestBuilder to set the raw url value if provided.

## [0.8.5] - 2023-09-15

### Added

### Changed

- Fix error where updating an attribute of a nested backed model marks all other attributes as changed.

## [0.8.4] - 2023-09-14

### Added

### Changed

- Fix error when instantiating BackedModel using positional and keyword arguments

## [0.8.3] - 2023-09-13

### Added

### Changed

- Fix error representation when APIError class has no error attribute.

## [0.8.2] - 2023-09-13

### Added

### Changed

- Switched from uritemplate to std-uritemplate for URI templating.
- Handles exception thrown when APIError class has no error attribute.

## [0.8.1] - 2023-09-01

### Added

- Added opentelemetry to project dependencies.

### Changed

## [0.8.0] - 2023-08-24

### Added

- Added opentelemetry to support observability.
- Added an additional parameter to authentication methods to carry contextual information.

### Changed

## [0.7.1] - 2023-08-09

### Added

### Changed

- Set the default value for the `is_initialization_completed` parameter in the `InMemoryBackingStore` class to be `False` and use the
`__post_init__` method of backed model to set it to `True`.
- Changed the string representation of the `APIError` class to be more descriptive.

## [0.7.0] - 2023-07-27

### Added

- Added an abstract translator method that should convert a `RequestInformation` object into the native client HTTP request object.
- Enable backing store for Python.

### Changed

## [0.6.0] - 2023-06-27

### Added

- API key authentication provider.

### Changed

## [0.5.5] - 2023-06-26

### Added

### Changed

- Changed BaseRequestBuilder class to be instantiable.
- Renamed RequestConfiguration class to BaseRequestConfiguration.

## [0.5.4] - 2023-06-22

### Added

- Added a base request builder and a request configuration class to reduce the amount of code being generated.

### Changed

## [0.5.2] - 2023-06-05

### Added

### Changed

- Changed Parsable and APIError to dataclasses.
- Added support for merging of object values for intersection types

## [0.5.1] - 2023-04-29

### Added

- Adds the response headers to the APIError class.

### Changed

## [0.5.0] - 2023-02-07

### Added

- Added support for multi-valued request headers.

### Changed

## [0.4.0] - 2023-02-06

### Added

### Changed

- Added a response status code property to the API exception class.

## [0.2.3] - 2023-01-17

### Added

### Changed

- Changes the ResponseHandler parameter in RequestAdapter to be a RequestOption
