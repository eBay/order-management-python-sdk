# Order Management Python SDK

Python client for eBay fulfillment, logistics, post-order, and related GraphQL operations.

## Requirements

- Python 3.9 or later
- An eBay user access token for the APIs you call

## Installation

From a checkout of this repository:

```bash
python -m pip install .
```

## Usage

```python
from ebay_order_management import OrderManagementClient, OrderManagementConfiguration

config = OrderManagementConfiguration()
config.set_access_token("<user access token>")
client = OrderManagementClient(config)
```

The facade exposes `client.fulfillment`, `client.logistics`, `client.post_order_api`, `client.graphql`. Pass the token at runtime. Do not commit it.

## Support

Questions and defects can be reported through this repository's issue tracker.

## License

This project is licensed under the Apache License, Version 2.0. See [LICENSE](LICENSE).
