# Microsoft Kiota Abstractions Library for Python

[![PyPI version](https://badge.fury.io/py/microsoft-kiota-abstractions.svg)](https://badge.fury.io/py/microsoft-kiota-abstractions)
[![Downloads](https://pepy.tech/badge/microsoft-kiota-abstractions)](https://pepy.tech/project/microsoft-kiota-abstractions)

The Microsoft Kiota abstractions library for Python is the python package that defines the basic constructs Kiota projects need once an SDK has been generated from an OpenAPI definition.

A [Kiota](https://github.com/microsoft/kiota) generated project will need a reference to the abstraction package to build and run.

Read more about Kiota [here](https://github.com/microsoft/kiota/blob/main/README.md).

## Using the Abstractions Library

In order to use this library, install the package by running:

```cmd
pip install microsoft-kiota-abstractions
```

### Serializing and deserializing models

The `kiota_abstractions.serialization` module has shorthand functions to serialize and deserialize models. They use the default serialization factories, which are registered when you create a generated client. Without a client, install a serialization package such as `microsoft-kiota-serialization-json` and register its factories first:

```python
from kiota_abstractions.api_client_builder import register_default_deserializer, register_default_serializer
from kiota_serialization_json.json_parse_node_factory import JsonParseNodeFactory
from kiota_serialization_json.json_serialization_writer_factory import JsonSerializationWriterFactory

register_default_serializer(JsonSerializationWriterFactory)
register_default_deserializer(JsonParseNodeFactory)
```

Then, with `User` being a generated model:

```python
from kiota_abstractions.serialization import deserialize_from_json, serialize_to_json

user = deserialize_from_json('{"displayName": "Megan"}', User)
content = serialize_to_json(user)  # bytes
```

Use `serialize_collection_to_json` and `deserialize_collection_from_json` for lists of models, and `serialize`, `serialize_collection`, `deserialize` and `deserialize_collection` for other content types. The factory registered for a content type must support the operation: the form serializer, for example, does not support collections of models. A `MultipartBody` with model parts also needs its `request_adapter` set first.

With the backing store enabled, models are written the same way as in a request: they can leave out unchanged values, and afterwards all their values are marked as unchanged.

## Contributing

This project welcomes contributions and suggestions.  Most contributions require you to agree to a
Contributor License Agreement (CLA) declaring that you have the right to, and actually do, grant us
the rights to use your contribution. For details, visit <https://cla.opensource.microsoft.com>.

When you submit a pull request, a CLA bot will automatically determine whether you need to provide
a CLA and decorate the PR appropriately (e.g., status check, comment). Simply follow the instructions
provided by the bot. You will only need to do this once across all repos using our CLA.

This project has adopted the [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/).
For more information see the [Code of Conduct FAQ](https://opensource.microsoft.com/codeofconduct/faq/) or
contact [opencode@microsoft.com](mailto:opencode@microsoft.com) with any additional questions or comments.

## Trademarks

This project may contain trademarks or logos for projects, products, or services. Authorized use of Microsoft
trademarks or logos is subject to and must follow
[Microsoft's Trademark & Brand Guidelines](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general).
Use of Microsoft trademarks or logos in modified versions of this project must not cause confusion or imply Microsoft sponsorship.
Any use of third-party trademarks or logos are subject to those third-party's policies.
