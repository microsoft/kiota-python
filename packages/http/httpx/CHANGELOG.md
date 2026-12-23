# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.19.2](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.19.1...microsoft-kiota-http-v1.19.2) (2026-12-23)


### Bug Fixes

* **authentication:** enforce API-key transport and redirect boundaries ([2049984](https://github.com/microsoft/kiota-python/commit/20499847987e6afc07b72587dbc52ae9995eb20c))
* **authentication:** enforce API-key transport and redirect boundaries ([7737654](https://github.com/microsoft/kiota-python/commit/7737654d5e9f82a9e68e76a89b08957e4263dbf2))
* **http:** honor custom redirect scrubbers for API-key headers ([d944d02](https://github.com/microsoft/kiota-python/commit/d944d0261e28e99b74e28a4c560a9beba2965bac))
* **http:** make no-content return explicit for linting ([921e717](https://github.com/microsoft/kiota-python/commit/921e717a548c27eecd9fba72a582c22168cacf5d))

## [1.19.1](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.19.0...microsoft-kiota-http-v1.19.1) (2026-12-08)


### Bug Fixes

* close discarded responses on redirect errors ([ee58dcf](https://github.com/microsoft/kiota-python/commit/ee58dcfcf10fdc65dfde5f598236220aaef4c86d))
* close discarded responses on redirect errors ([869f830](https://github.com/microsoft/kiota-python/commit/869f830b009d9431a036974da289739446e4b584))
* **http:** handle the date and time type names generated code passes to send_primitive_async ([a5d415d](https://github.com/microsoft/kiota-python/commit/a5d415de30853c177c74ba1b3186a36512951151))
* **http:** handle the date and time type names generated code passes to send_primitive_async ([1d975b8](https://github.com/microsoft/kiota-python/commit/1d975b8dedcc78e79a779634f720614576f6e57b))
* **http:** interpret asctime retry dates as UTC ([5f084a5](https://github.com/microsoft/kiota-python/commit/5f084a59bb41cf716ebd7d69f547f2ef64aa81a0))
* **http:** interpret asctime retry dates as UTC ([f78f39a](https://github.com/microsoft/kiota-python/commit/f78f39a3153d33ec92589cb7575549cb62514247))
* **http:** reject a negative max_redirect in the option setter ([bf94245](https://github.com/microsoft/kiota-python/commit/bf94245969a81ab1ab96af576b191270e0be8b0c))
* **http:** return None from send_primitive_async for a null body ([dd84a58](https://github.com/microsoft/kiota-python/commit/dd84a581c69d4210f6b76278e541c6622c94309a))
* **http:** return None from send_primitive_async for a null body ([1601799](https://github.com/microsoft/kiota-python/commit/1601799e0e8ad73c18bf79fda786001bba404fc0)), closes [#952](https://github.com/microsoft/kiota-python/issues/952)
* **http:** set the base url in convert_to_native_async ([df9f6ee](https://github.com/microsoft/kiota-python/commit/df9f6ee77618f25c0358f970e9aba2c20e1aae83))
* **http:** set the base url in convert_to_native_async ([6d38919](https://github.com/microsoft/kiota-python/commit/6d389194483d5eebfd57eb8cbc6a2558fb41a4d9))
* **http:** strip the trailing slash from the base url ([9c96d29](https://github.com/microsoft/kiota-python/commit/9c96d2940ce2f9aff72a8962696fa7ef970e4dca))
* **http:** strip the trailing slash from the base url ([c2e3b87](https://github.com/microsoft/kiota-python/commit/c2e3b87dc4e39d24fef3ffc69c5add0df226b3de))

## [1.19.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.18.0...microsoft-kiota-http-v1.19.0) (2026-11-26)


### Features

* **http:** add a compression handler for request bodies ([ddba4b4](https://github.com/microsoft/kiota-python/commit/ddba4b46f9b28dbff783f5f3d818dc37b54aa570))
* **http:** add a compression handler for request bodies ([d222f13](https://github.com/microsoft/kiota-python/commit/d222f136ab884f79e3d0c38164e38b70bffb8ac7))


### Bug Fixes

* **http:** align middleware order and redirect retry scope ([f3d5769](https://github.com/microsoft/kiota-python/commit/f3d57695105ac2637d404f4d98a4490c7073517f))
* **http:** align middleware order and redirect retry scope ([eec204a](https://github.com/microsoft/kiota-python/commit/eec204a9079b4e53d860562e002b0b864b99d39c))
* **http:** compress request bodies off the event loop ([ca79728](https://github.com/microsoft/kiota-python/commit/ca79728b9250e050685b9c35baeb3b39ad67f3e0))
* **http:** retain retry budget in compression fallback ([7864e7c](https://github.com/microsoft/kiota-python/commit/7864e7cb9ecedb9737a6db4f6c1440f841670940))
* **http:** scope compression fallback and retry budgets ([a72ce88](https://github.com/microsoft/kiota-python/commit/a72ce8801c295a6b860450440fb6b4f74e29dd9b))

## [1.18.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.17.0...microsoft-kiota-http-v1.18.0) (2026-11-16)


### Features

* **http:** add option to retry only unprocessed mutations ([17b952f](https://github.com/microsoft/kiota-python/commit/17b952f81ea2a4d46bb44b6fe6b253578a0cf481))
* **http:** add option to retry only unprocessed mutations ([05e2b75](https://github.com/microsoft/kiota-python/commit/05e2b75915ed2014e8425d3bb18647c9da66ad00))

## [1.17.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.16.0...microsoft-kiota-http-v1.17.0) (2026-11-05)


### Miscellaneous Chores

* **microsoft-kiota-http:** Synchronize microsoft-kiota versions

## [1.16.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.15.0...microsoft-kiota-http-v1.16.0) (2026-10-26)


### Features

* **http-httpx:** export ObservabilityOptions and assert __all__ in typing tests ([36b4089](https://github.com/microsoft/kiota-python/commit/36b4089254d85049055c56493468d73766da23f6))


### Bug Fixes

* **http-httpx:** export HttpxRequestAdapter and KiotaClientFactory from kiota_http package ([06f4492](https://github.com/microsoft/kiota-python/commit/06f4492dd93bca98391f4ee0a7dc2672fe557a8e))
* **http-httpx:** export HttpxRequestAdapter and KiotaClientFactory from kiota_http package ([0571b03](https://github.com/microsoft/kiota-python/commit/0571b03a448f87e6e14c730897232b717ca898d2))
* **http:** handle null request, keep span open over call, and isolate options in HeadersInspectionHandler ([5dc3d01](https://github.com/microsoft/kiota-python/commit/5dc3d01eb1d86bb89ba10bd0e56f1292b9732ab7))
* **http:** handle null request, keep span open over call, and isolate options in HeadersInspectionHandler ([1a7350a](https://github.com/microsoft/kiota-python/commit/1a7350a6a9a9efdaa5ee93f4dcf83d1edd15cd4e))
* **http:** improve parameters name decoding precision and span lifecycle ([806a09d](https://github.com/microsoft/kiota-python/commit/806a09d5f0ab65247676b3cdc317785a5766728f))
* **http:** improve parameters name decoding precision and span lifecycle ([f654760](https://github.com/microsoft/kiota-python/commit/f654760efcbae310be6ca23c2868fe7b7f85776f))
* **http:** isolate parent span per request, extend user agent span over transport, and record telemetry errors ([524e2a3](https://github.com/microsoft/kiota-python/commit/524e2a356106a7dd3a716306aea6069b1bb3a786))
* **http:** isolate parent span per request, extend user agent span over transport, and record telemetry errors ([73ff55f](https://github.com/microsoft/kiota-python/commit/73ff55fd4c4703429cd49035acc73b7079f3b645))
* **http:** preserve repeated single value headers and assert span open during transport ([7f2763c](https://github.com/microsoft/kiota-python/commit/7f2763c5ed98b9285a9a9300e4aae098edd8f715))
* **http:** preserve request parent span across retries and transport cleanup ([a73da33](https://github.com/microsoft/kiota-python/commit/a73da334a6948b53674424b1019fe91ed52e89af))

## [1.15.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.14.4...microsoft-kiota-http-v1.15.0) (2026-10-21)


### Features

* add Python 3.15 support to all packages ([0815ace](https://github.com/microsoft/kiota-python/commit/0815acee3423b7b186d5a144272e81a4e5504881))


### Bug Fixes

* **http:** call RedirectHandler.increment again ([8cdbee3](https://github.com/microsoft/kiota-python/commit/8cdbee3f05cb3da690ac992c1845525ebc501b5f))
* **http:** consider port in redirect handler same origin check ([a0a1b72](https://github.com/microsoft/kiota-python/commit/a0a1b72ad36ac16bfc3607b374cc95618086ffcc))
* **http:** consider port in redirect handler same origin check ([69925c0](https://github.com/microsoft/kiota-python/commit/69925c0f14bf1aa2c405b2532da6333a2957d234))
* **http:** count redirects instead of building a history in RedirectHandler ([4127807](https://github.com/microsoft/kiota-python/commit/4127807f9eabe4183e35321d8bb69232bae88bd5))
* **http:** end the deserialization spans in a finally instead of a with block ([f813ad8](https://github.com/microsoft/kiota-python/commit/f813ad883618bd2892b8b12575001ac5e6452829))
* **http:** keep the UrlReplaceHandler span open over the downstream call ([6b43a82](https://github.com/microsoft/kiota-python/commit/6b43a8221748e930c4008e5f130c44c4fbbb119a))
* **http:** pass mypy --strict in middleware options and fix three option bugs ([2d13770](https://github.com/microsoft/kiota-python/commit/2d13770937ee6149fb041404665e4189a19bda18))
* **http:** pass mypy --strict in middleware options and fix three option bugs ([9b813a6](https://github.com/microsoft/kiota-python/commit/9b813a65d9e7d33488ac098c39e82161f1ab40c1))
* **http:** pass mypy --strict in the other middleware handlers and fix four handler bugs ([9ff5c10](https://github.com/microsoft/kiota-python/commit/9ff5c10ceeb09790458e976bf6d67cb8042360d5))
* **http:** pass mypy --strict in the other middleware handlers and fix four handler bugs ([af83c26](https://github.com/microsoft/kiota-python/commit/af83c26dc9ce7588d34c21d8f10e441be2681fb2))
* **http:** pass mypy --strict in the request adapter and end its spans on every path ([9bb22a1](https://github.com/microsoft/kiota-python/commit/9bb22a1774bdaf4d044778326f1dced3e7899e27))
* **http:** pass mypy --strict in the request adapter and end its spans on every path ([6f507de](https://github.com/microsoft/kiota-python/commit/6f507de06ac1ee38d5d83d1335dab96b86d9b4b3))
* **http:** pass mypy --strict in the retry handler and pipeline and fix the bugs it shows ([6ddcf12](https://github.com/microsoft/kiota-python/commit/6ddcf12feff0f8d6ef92d119ef59f8fb4eee9f62))
* **http:** pass mypy --strict in the retry handler and pipeline and fix the bugs it shows ([fb16c11](https://github.com/microsoft/kiota-python/commit/fb16c1180cf387446044a843707ecf68e0c75dd6))
* **http:** scope the adapter's deserialization spans with a with block ([c654d2d](https://github.com/microsoft/kiota-python/commit/c654d2d186b9cd10ec543b552ed035b9caf66c85))
* **http:** trim response media types before parser lookup ([11f2883](https://github.com/microsoft/kiota-python/commit/11f28836773d452cc0dcf829a257e89235613b2b))
* **http:** trim response media types before parser lookup ([03291e1](https://github.com/microsoft/kiota-python/commit/03291e185ea96a2782bf04498388401486e4a21b))

## [1.14.4](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.14.3...microsoft-kiota-http-v1.14.4) (2026-10-14)


### Bug Fixes

* **abstractions:** default the type params of RequestAdapter and ParsableFactory ([47b8104](https://github.com/microsoft/kiota-python/commit/47b8104025a0bf60de004ea1406a32433e8fff38))
* keep RequestType importable and make HttpxRequestAdapter a RequestAdapter[httpx.Request] ([0ad6349](https://github.com/microsoft/kiota-python/commit/0ad634987cd847b33a6f797242e77849a91e5f55))

## [1.14.3](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.14.2...microsoft-kiota-http-v1.14.3) (2026-10-13)


### Bug Fixes

* declare public exports for strict type checkers and ship py.typed in bundle ([cf69dc3](https://github.com/microsoft/kiota-python/commit/cf69dc39e530affebb05cde8f7613f0412c09dcb))
* declare public exports for strict type checkers and ship py.typed in bundle ([8a657b4](https://github.com/microsoft/kiota-python/commit/8a657b4756583a81a8213fa7cee7fe70ac4a34e3))

## [1.14.2](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.14.1...microsoft-kiota-http-v1.14.2) (2026-10-05)


### Bug Fixes

* **http:** honor and deprecate HttpxRequestAdapter's base_url argument ([85c6976](https://github.com/microsoft/kiota-python/commit/85c6976a9804970d07b00b6ce9a9c6a4dcb541ab))
* **http:** honor and deprecate HttpxRequestAdapter's base_url argument ([f2206fd](https://github.com/microsoft/kiota-python/commit/f2206fdc08f1d06c8501e66c1f74fc86246b59fe))
* **http:** warn when base_url is passed as an empty string ([af66edd](https://github.com/microsoft/kiota-python/commit/af66eddd81b1f923b3ef71ecb18a7aa13002b246))

## [1.14.1](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.14.0...microsoft-kiota-http-v1.14.1) (2026-09-25)


### Bug Fixes

* **http:** name the status code for an error without a body and end the get_object_value span ([480ad44](https://github.com/microsoft/kiota-python/commit/480ad44e04fc6f762439b468238d55e037b25ffb))
* **http:** name the status code for an error without a body and end the get_object_value span ([0c94dd8](https://github.com/microsoft/kiota-python/commit/0c94dd871fbc069c1a38237d16e9c908b856b805))
* **http:** set url.uri_template only when the request has a template ([b442a5c](https://github.com/microsoft/kiota-python/commit/b442a5ce44c7d6af877e81dde6baa9049efbfad6))
* **http:** set url.uri_template only when the request has a template ([431540a](https://github.com/microsoft/kiota-python/commit/431540a56e9632c87ff1de687ade357374370cfc))

## [1.14.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.13.0...microsoft-kiota-http-v1.14.0) (2026-09-21)


### Features

* add support for the HTTP QUERY verb (RFC 10008) ([ade9630](https://github.com/microsoft/kiota-python/commit/ade96300e1bdb7899a13ec87a1506f84bd40036f))
* Add support for the HTTP QUERY verb (RFC 10008) ([6fbde05](https://github.com/microsoft/kiota-python/commit/6fbde052933da03d5ce3078a567bf744ab45a017))


### Bug Fixes

* don't turn redirected QUERY requests into GETs ([96b1113](https://github.com/microsoft/kiota-python/commit/96b11134a9a9fedb26a2ad7028b1007a564e1ddb))

## [1.13.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.12.3...microsoft-kiota-http-v1.13.0) (2026-09-18)


### Features

* **http:** implement body inspection handler ([bb78cc0](https://github.com/microsoft/kiota-python/commit/bb78cc0a37f21e5c4a92d6cf2478453a25f82425))
* **http:** implement body inspection handler (closes [#418](https://github.com/microsoft/kiota-python/issues/418)) ([244d00a](https://github.com/microsoft/kiota-python/commit/244d00aaae7cc6210f2e49a8cd4414b125f1b0fb))


### Bug Fixes

* **http:** address body inspection review feedback ([ee0ea54](https://github.com/microsoft/kiota-python/commit/ee0ea54ea78439e08f120cf6735758b446d68a7a))
* **http:** align inspection guard and span lifecycle ([867f2e6](https://github.com/microsoft/kiota-python/commit/867f2e6af848138da9bcbbe25287727e65c15a6a))
* **http:** close the wrapped async transport ([0590bc3](https://github.com/microsoft/kiota-python/commit/0590bc39730e87d3a0f2f64574b5eefa3bebbcbd))
* **http:** close the wrapped async transport ([09acb74](https://github.com/microsoft/kiota-python/commit/09acb746beec27822d6665e0da5f78c458d36218))
* **http:** eliminate request options reflection across middleware handlers in favor of request extensions ([d9180bb](https://github.com/microsoft/kiota-python/commit/d9180bbc143afcd660c22987d798e2810a75d6cc))
* **http:** end redirect and CAE retry spans ([ac310b4](https://github.com/microsoft/kiota-python/commit/ac310b435899d2c3295989303b706f606cd93682))
* **http:** end redirect and CAE retry spans ([ee1682a](https://github.com/microsoft/kiota-python/commit/ee1682a686ceb9587c6ee1fa9ff846d0dc7014c5)), closes [#508](https://github.com/microsoft/kiota-python/issues/508)
* **http:** guard body inspection fast paths ([22d08e5](https://github.com/microsoft/kiota-python/commit/22d08e57aa7ebfc656104207020cf1b90be25d43))
* **http:** isolate captures and byte accounting ([b80f4fc](https://github.com/microsoft/kiota-python/commit/b80f4fc053a372bbe50ca8e47c1dc37b05aa62a4))
* **http:** preserve inspection stream state ([1dc4c07](https://github.com/microsoft/kiota-python/commit/1dc4c078b379516dc3b1ee9c27d81922dad13b30))
* **http:** preserve options with request extensions ([eaa50db](https://github.com/microsoft/kiota-python/commit/eaa50dba45a181b48df0f3694b23ae2a45cacd8b))
* **http:** preserve restored response lifecycle ([ae25c49](https://github.com/microsoft/kiota-python/commit/ae25c4934aba99b88475b28c1c550b86e376e84a))
* **http:** read request extensions in body inspection and fallback to request.options in redirect handler ([925196e](https://github.com/microsoft/kiota-python/commit/925196e35df33875edd15f63c041068c26b79f65))

## [1.12.3](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.12.2...microsoft-kiota-http-v1.12.3) (2026-09-11)


### Miscellaneous Chores

* **microsoft-kiota-http:** Synchronize microsoft-kiota versions

## [1.12.2](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.12.1...microsoft-kiota-http-v1.12.2) (2026-09-10)


### Bug Fixes

* give each request configuration and headers inspection handler its own HeadersCollection ([e1d47d6](https://github.com/microsoft/kiota-python/commit/e1d47d66cab7f356ce6f495268816917c15b255c))

## [1.12.1](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.12.0...microsoft-kiota-http-v1.12.1) (2026-09-04)


### Bug Fixes

* keep the parse-failure APIError message stable and record the cause on the span ([5604794](https://github.com/microsoft/kiota-python/commit/56047948f798715fd68da18b1c0ab2841049024b))
* raise APIError when an error body cannot be parsed ([c6e13cd](https://github.com/microsoft/kiota-python/commit/c6e13cd3e2056ac3351923121eb56a25ce6a737c))
* raise APIError when an error body cannot be parsed ([41fdc28](https://github.com/microsoft/kiota-python/commit/41fdc28b91f9140618128e801e1c1ef84d6505f9))

## [1.12.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.11.9...microsoft-kiota-http-v1.12.0) (2026-08-27)


### Miscellaneous Chores

* **microsoft-kiota-http:** Synchronize microsoft-kiota versions

## [1.11.9](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.11.8...microsoft-kiota-http-v1.11.9) (2026-08-14)


### Miscellaneous Chores

* **microsoft-kiota-http:** Synchronize microsoft-kiota versions

## [1.11.8](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.11.7...microsoft-kiota-http-v1.11.8) (2026-08-10)


### Miscellaneous Chores

* **microsoft-kiota-http:** Synchronize microsoft-kiota versions

## [1.11.7](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.11.6...microsoft-kiota-http-v1.11.7) (2026-06-30)


### Miscellaneous Chores

* **microsoft-kiota-http:** Synchronize microsoft-kiota versions

## [1.11.6](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.11.5...microsoft-kiota-http-v1.11.6) (2026-06-23)


### Miscellaneous Chores

* **microsoft-kiota-http:** Synchronize microsoft-kiota versions

## [1.11.5](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.11.4...microsoft-kiota-http-v1.11.5) (2026-06-19)


### Bug Fixes

* update pytest constraint from 9.1.1 to 9.1.0 - pytest 9.1.1 does not exist ([#634](https://github.com/microsoft/kiota-python/issues/634)) ([2fd2f85](https://github.com/microsoft/kiota-python/commit/2fd2f85f6fc3b8aaedafd1249b7bf16e9dbf056c))

## [1.11.4](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.11.3...microsoft-kiota-http-v1.11.4) (2026-06-19)


### Miscellaneous Chores

* **microsoft-kiota-http:** Synchronize microsoft-kiota versions

## [1.11.3](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.11.2...microsoft-kiota-http-v1.11.3) (2026-06-19)


### Miscellaneous Chores

* **microsoft-kiota-http:** Synchronize microsoft-kiota versions

## [1.11.2](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.11.1...microsoft-kiota-http-v1.11.2) (2026-06-18)


### Bug Fixes

* **version:** bump version to 1.11.1 for all packages and update dependencies accordingly ([89cc424](https://github.com/microsoft/kiota-python/commit/89cc42432d8aeec3577153642bc74e81c013e944))
* **version:** bump version to 1.11.1 for all packages and update dependencies accordingly ([cfa9aab](https://github.com/microsoft/kiota-python/commit/cfa9aabf11152f515907ffaa176dd7be508a76aa))

## [1.11.1](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.11.0...microsoft-kiota-http-v1.11.1) (2026-06-16)


### Miscellaneous Chores

* **microsoft-kiota-http:** Synchronize microsoft-kiota versions

## [1.11.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.10.3...microsoft-kiota-http-v1.11.0) (2026-06-16)


### Features

* **pipeline:** add Azure Pipelines configuration for building and publishing Kiota Python packages to PyPI ([#562](https://github.com/microsoft/kiota-python/issues/562)) ([a0e7a88](https://github.com/microsoft/kiota-python/commit/a0e7a883162da618219dc758a94dd058d05526f1))

## [1.10.3](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.10.2...microsoft-kiota-http-v1.10.3) (2026-06-07)


### Bug Fixes

* close streaming responses before retrying ([d5ac3ee](https://github.com/microsoft/kiota-python/commit/d5ac3eef5272beba5f330e9abfa15081034839e8))
* close streaming responses before retrying ([88fe8fd](https://github.com/microsoft/kiota-python/commit/88fe8fd4ec52ed0931c1ec5dd563011c63d21d1f))

## [1.10.2](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.10.1...microsoft-kiota-http-v1.10.2) (2026-05-28)


### Miscellaneous Chores

* **microsoft-kiota-http:** Synchronize microsoft-kiota versions

## [1.10.1](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.10.0...microsoft-kiota-http-v1.10.1) (2026-04-08)


### Miscellaneous Chores

* **microsoft-kiota-http:** Synchronize microsoft-kiota versions

## [1.10.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.9.10...microsoft-kiota-http-v1.10.0) (2026-04-07)


### Features

* drop support for Python 3.9 ([b1c6835](https://github.com/microsoft/kiota-python/commit/b1c6835912dc26e22f3e70534772762a49504c22))
* drop support for Python 3.9 ([f7e066f](https://github.com/microsoft/kiota-python/commit/f7e066f7defb6d265bfc5079b6a8ea96481f4e0a))


### Bug Fixes

* add Python 3.14 classifier to all pyproject.toml files ([6c13439](https://github.com/microsoft/kiota-python/commit/6c13439e4e514d08dadf5f7f4a2242556ba512e9))

## [1.9.10](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.9.9...microsoft-kiota-http-v1.9.10) (2026-03-12)


### Miscellaneous Chores

* **microsoft-kiota-http:** Synchronize microsoft-kiota versions

## [1.9.9](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.9.8...microsoft-kiota-http-v1.9.9) (2026-03-02)


### Bug Fixes

* add header removal handler ([d066e9c](https://github.com/microsoft/kiota-python/commit/d066e9c8accf75cc15866f415d6ac1891653441c))
* add header removal handler ([67bb784](https://github.com/microsoft/kiota-python/commit/67bb784b0794072b7a97d40bc1454c5a8ee3e414))
* add header removal handler ([44e8d94](https://github.com/microsoft/kiota-python/commit/44e8d940bb6d6284b2eee67a01b5bdd31f7e9e5c))
* add header removal handler ([b64ec6e](https://github.com/microsoft/kiota-python/commit/b64ec6e584baee40fa2f99a1dc4984fc9b98a56b))
* add header removal handler ([648d31b](https://github.com/microsoft/kiota-python/commit/648d31b4fb1848330da58641eb8de9c14c8f7206))
* add header removal handler ([9700ed9](https://github.com/microsoft/kiota-python/commit/9700ed9d6b8715e9a87f7842e4db84af0cf682fe))

## [1.9.8](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.9.7...microsoft-kiota-http-v1.9.8) (2025-12-29)


### Miscellaneous Chores

* **microsoft-kiota-http:** Synchronize microsoft-kiota versions

## [1.9.7](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.9.6...microsoft-kiota-http-v1.9.7) (2025-09-09)


### Miscellaneous Chores

* **microsoft-kiota-http:** Synchronize microsoft-kiota versions

## [1.9.6](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.9.5...microsoft-kiota-http-v1.9.6) (2025-08-21)


### Bug Fixes

* ensures BaseMiddleware always creates a new span instead of returning the current span ([8cf1771](https://github.com/microsoft/kiota-python/commit/8cf17717d0e5cd2172461c5c3c4f26c518abd8dc))
* ensures BaseMiddleware creates a new span instead of returning the current span ([8ad6559](https://github.com/microsoft/kiota-python/commit/8ad65594525d7eb45e5b4e48702c22aa325a53bc))

## [1.9.5](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.9.4...microsoft-kiota-http-v1.9.5) (2025-07-18)


### Bug Fixes

* use asyncio.sleep for non-blocking delay in RetryHandler ([6fa6ca5](https://github.com/microsoft/kiota-python/commit/6fa6ca57ba73988c86e7db4378a50b240e928a29))
* use asyncio.sleep for non-blocking delay in RetryHandler ([93f409d](https://github.com/microsoft/kiota-python/commit/93f409d4dae5800e4b88bb40d8a33977c3b7fe3a))

## [1.9.4](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.9.3...microsoft-kiota-http-v1.9.4) (2025-06-27)


### Bug Fixes

* grab the first value if the server response contains a comma ([#482](https://github.com/microsoft/kiota-python/issues/482)) ([dc32a10](https://github.com/microsoft/kiota-python/commit/dc32a10e03e32e8bb5b1913724ae8c50d250fac4))
* only use base_uri from http client ([b5e2fd1](https://github.com/microsoft/kiota-python/commit/b5e2fd12a148d8a29eecfaeaa58c465584e34395))
* only use base_uri from http client ([9b0ec30](https://github.com/microsoft/kiota-python/commit/9b0ec300fa765906465333211ba0bcee1af4b838))

## [1.9.3](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.9.2...microsoft-kiota-http-v1.9.3) (2025-03-24)


### Miscellaneous Chores

* **microsoft-kiota-http:** Synchronize microsoft-kiota versions

## [1.9.2](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.9.1...microsoft-kiota-http-v1.9.2) (2025-02-06)


### Bug Fixes

* return error response if CAE claims are not present in WWW-Authenticate header ([068a92f](https://github.com/microsoft/kiota-python/commit/068a92fe1bb765fce7ef9d05a9e047eb6ee613f9))
* return error response if CAE claims are not present in WWW-Authenticate header ([b86e347](https://github.com/microsoft/kiota-python/commit/b86e347609f64c2a1c69e618bd2cb81d3f91a063))

## [1.9.1](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.9.0...microsoft-kiota-http-v1.9.1) (2025-01-29)


### Bug Fixes

* removes the urllib3 extraneous dependency ([a0ad6d5](https://github.com/microsoft/kiota-python/pull/458/commits/a0ad6d5044a6bd6a184257fb99b382babcce51f0))
* ensure 304 status code does not result in an error ([1b0d8ac](https://github.com/microsoft/kiota-python/commit/1b0d8ac8257ae57d5fd21e803282e61fbf0614f5))
* use the httpx client base url when available ([e0b0421](https://github.com/microsoft/kiota-python/commit/e0b0421188d8e0e3cc05b1844288f12a3eab28c0))

## [1.9.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.8.0...microsoft-kiota-http-v1.9.0) (2025-01-20)


### Features

* adds support for python 13 ([f16ca00](https://github.com/microsoft/kiota-python/commit/f16ca0048b2408f3fe008f78afac3c67dd4a056d))
* adds support for python 13 ([0b49df0](https://github.com/microsoft/kiota-python/commit/0b49df04c0885d233044bd34affe3356af798fba))

## [1.8.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.7.1...microsoft-kiota-http-v1.8.0) (2025-01-17)


### Miscellaneous Chores

* **microsoft-kiota-http:** Synchronize microsoft-kiota versions

## [1.7.1](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.7.0...microsoft-kiota-http-v1.7.1) (2025-01-15)


### Miscellaneous Chores

* **microsoft-kiota-http:** Synchronize microsoft-kiota versions

## [1.7.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.6.8...microsoft-kiota-http-v1.7.0) (2025-01-13)


### Features

* drop support for python 3.8 ([63e157b](https://github.com/microsoft/kiota-python/commit/63e157b2f90d92e360e94670fdaf01095f81e5c8))
* drop support for python 3.8 ([59f284b](https://github.com/microsoft/kiota-python/commit/59f284bb4dff90e468a97c15f2b9bba2fde529db))

## [1.6.8](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.6.7...microsoft-kiota-http-v1.6.8) (2025-01-02)


### Bug Fixes

* opentelemetry warning ([6909e86](https://github.com/microsoft/kiota-python/commit/6909e86d9df2e496107f414ebeb7ff1dc8a8de38))
* opentelemetry warning ([e2b3ae7](https://github.com/microsoft/kiota-python/commit/e2b3ae7ff81b18fe1250a1d104ed41ca3d5cb897))

## [1.6.7](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.6.6...microsoft-kiota-http-v1.6.7) (2024-12-17)


### Miscellaneous Chores

* **microsoft-kiota-http:** Synchronize microsoft-kiota versions

## [1.6.6](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.6.5...microsoft-kiota-http-v1.6.6) (2024-12-05)


### Bug Fixes

* Regex extracting claims (addressing [#420](https://github.com/microsoft/kiota-python/issues/420)) ([b48a9fb](https://github.com/microsoft/kiota-python/commit/b48a9fbd9edbc4ccfeeba096ea2b6b0a5dfb1ce1))

## [1.6.5](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.6.4...microsoft-kiota-http-v1.6.5) (2024-12-05)


### Bug Fixes

* outdated documentation links ([f298ba2](https://github.com/microsoft/kiota-python/commit/f298ba2cf9d6fa3874bc248873f7270fb9499b7f))

## [1.6.4](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.6.3...microsoft-kiota-http-v1.6.4) (2024-12-04)


### Bug Fixes

* bumps httpx minimum version to avoid confusion with API breaking changes ([bfb5bb7](https://github.com/microsoft/kiota-python/commit/bfb5bb7852af23d84a10e2708e27e24c42f4a3e0))

## [1.6.3](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.6.2...microsoft-kiota-http-v1.6.3) (2024-12-02)


### Bug Fixes

* Ensure calculated retry delay validated against correct maximum value of 180 secs ([886f28e](https://github.com/microsoft/kiota-python/commit/886f28e47e38831c3cb55da2e790d73f81d33181))
* Ensures retry count is incremented based on value in retry-attempt header ([c655fa2](https://github.com/microsoft/kiota-python/commit/c655fa253294bf3b8f65be1b991a93ce0890a46a))
* Fixes retry handler exponential back-off to consider the delay specified in the retry handler option ([fd87c67](https://github.com/microsoft/kiota-python/commit/fd87c67d599add9e59f48db76a23dd367376b3e1))

## [1.6.2](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.6.1...microsoft-kiota-http-v1.6.2) (2024-11-11)


### Miscellaneous Chores

* **microsoft-kiota-http:** Synchronize microsoft-kiota versions

## [1.6.1](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.6.0...microsoft-kiota-http-v1.6.1) (2024-11-09)


### Bug Fixes

* fixes typing issues discovered from github api generation ([92cf4c5](https://github.com/microsoft/kiota-python/commit/92cf4c5a33e67406f8f38d255c1ed990d95a7892))
* fixes typing issues discovered from github api generation ([6e68068](https://github.com/microsoft/kiota-python/commit/6e6806880b1fa0a43d63a97b937461d688e62ea0))
* type information for collection of primitives ([b3afe83](https://github.com/microsoft/kiota-python/commit/b3afe83e8ee979a246ed15d24490f6ac8df546bb))

## [1.6.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.5.0...microsoft-kiota-http-v1.6.0) (2024-10-28)


### Miscellaneous Chores

* **microsoft-kiota-http:** Synchronize microsoft-kiota versions

## [1.5.0](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.4.6...microsoft-kiota-http-v1.5.0) (2024-10-22)


### Miscellaneous Chores

* **microsoft-kiota-http:** Synchronize microsoft-kiota versions

## [1.4.6](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.4.5...microsoft-kiota-http-v1.4.6) (2024-10-18)


### Miscellaneous Chores

* **microsoft-kiota-http:** Synchronize microsoft-kiota versions

## [1.4.5](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.4.4...microsoft-kiota-http-v1.4.5) (2024-10-16)


### Miscellaneous Chores

* **microsoft-kiota-http:** Synchronize microsoft-kiota versions

## [1.4.4](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.4.3...microsoft-kiota-http-v1.4.4) (2024-10-16)


### Miscellaneous Chores

* **microsoft-kiota-http:** Synchronize microsoft-kiota versions

## [1.4.3](https://github.com/microsoft/kiota-python/compare/microsoft-kiota-http-v1.4.1...microsoft-kiota-http-v1.4.3) (2024-10-16)


### Bug Fixes

* include licence file in distribution package. ([645af28](https://github.com/microsoft/kiota-python/commit/645af285a6f97848b190c51199fda9f541e9027a))

## [1.4.1](https://github.com/microsoft/kiota-python/compare/v1.4.0...v1.4.1) (2024-10-15)


### Bug Fixes

* include licence file in distribution package. ([645af28](https://github.com/microsoft/kiota-python/commit/645af285a6f97848b190c51199fda9f541e9027a))

## [1.4.0](https://github.com/microsoft/kiota-python/compare/v1.3.4...v1.4.0) (2024-10-14)


### Features

* setup release please. ([5411d15](https://github.com/microsoft/kiota-python/commit/5411d156ef08a623c6a463c09f1215a2b83ce3f0))
* setup release please. ([6842de0](https://github.com/microsoft/kiota-python/commit/6842de04a25552852b514c402b864c871ff2d6c6))


### Bug Fixes

* bumps required open telemetry version ([2b8cee1](https://github.com/microsoft/kiota-python/commit/2b8cee10db7ca87545d18b37d8d60af4474e0dd4))
* bumps required open telemetry version ([7f5bc94](https://github.com/microsoft/kiota-python/commit/7f5bc940ec748ca17c4118e75e81e1efff52642f))

## [1.3.4] - 2024-10-11

### Changed

- Updated HTTP span attributes to comply with updated OpenTelemetry semantic conventions. [#409](https://github.com/microsoft/kiota-http-python/issues/409)

## [1.3.3] - 2024-08-12

### Added

### Changed

- Avoid raising an exception when a relative url is used as redirect location.

## [1.3.2] - 2024-07-09

### Added

### Changed

- Do not use mutable default arguments for HttpxRequestAdapter.[#383](https://github.com/microsoft/kiota-http-python/pull/383)

## [1.3.1] - 2024-02-13

### Added

### Changed

- Bugfix issues with middleware maintaining state across requests.[#281](https://github.com/microsoft/kiota-http-python/issues/281)
- Fix issue with redirect handler not closing old responses.[#299](https://github.com/microsoft/kiota-http-python/issues/299)

## [1.3.0] - 2024-02-08

### Added

- Added support for `XXX` status code error mapping in RequestAdapter.[#280](https://github.com/microsoft/kiota-http-python/issues/280)

### Changed

## [1.2.1] - 2024-01-22

### Added

### Changed

- Fixed bug with redirect handler maintaing `max_redirect` across requests.[#246](https://github.com/microsoft/kiota-http-python/issues/246)

## [1.2.0] - 2023-11-29

### Added

- Added headers inspection handler to allow clients to inspect request and response headers.

### Changed

## [1.1.0] - 2023-11-27

### Added

- Added support for additional status codes.

### Changed

## [1.0.0] - 2023-10-31

### Added

### Changed

- GA release.

## [0.6.3] - 2023-10-19

### Added

- Decoupled uri decoding logic used for Telemetry span naming from logic used for Parameter middleware

## [0.6.2] - 2023-10-19

### Added

- Added support for providing custom client when creating with middleware.

### Changed

- Replace default transport with kiota transport when using custom client with proxy.

## [0.6.1] - 2023-10-17

### Changed

- Ensures only URL query parameter names are decoded by `ParametersNameDecodingHandler`. [#207]

## [0.6.0] - 2023-09-01

### Added

- Added support for continuous access evaluation.

### Changed

## [0.5.0] - 2023-07-27

### Added

- Added a translator method to change a `RequestInformation` object into a HTTPX client request object.
- Enabled backing store support

### Changed

## [0.4.4] - 2023-05-31

### Added

- Added a url replace handler for replacing url segments.

### Changed

## [0.4.3] - 2023-05-16

### Added

### Changed

- Fixes bug in getting content from redirected request.

## [0.4.2] - 2023-05-02

### Added

### Changed

- Includes Response headers in APIException for failed requests.

## [0.4.1] - 2023-03-29

### Added

### Changed

- Fixed bug with mapping when deserializing primitive response types.

## [0.4.0] - 2023-02-06

### Added

- Added the HTTP response status code on APIError class.

### Changed

- Fixed bug with middleware not respecting request options.

## [0.3.0] - 2023-01-20

### Changed

- Enabled configuring of middleware during client creation by passing custom options in call to create with default middleware. [#56](https://github.com/microsoft/kiota-http-python/issues/56)

## [0.2.4] - 2023-01-17

### Changed

- Changes the ResponeHandler parameter in RequestAdapter to be a RequestOption
