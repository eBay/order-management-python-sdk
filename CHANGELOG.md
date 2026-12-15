# ChangeLog

## 1.0.2 (12/15/2026)

### Changed

- GraphQL client methods pass variables to the generated ariadne-codegen client by keyword, in that client's parameter order. Method signatures are unchanged.

## 1.0.1 (12/14/2026)

### Changed

- Regenerated from the latest SDK definitions. No public API changes.

## 1.0.0 (11/26/2026)

### Breaking changes

- eBay lists the Post-Order API as legacy, so it is removed. For returns, cancellations and inquiries, use the GraphQL operations.
- The return rule listing group and in-store return operations are no longer in eBay's GraphQL schema, so they are removed.

- The following clients were removed:
  - `PostOrderApiClient`
- The following operations were removed from `OrderManagementGraphQLClient`:
  - `add_listings_to_return_rule_listing_group`
  - `create_in_store_return`
  - `create_return_rule_listing_group`
  - `delete_return_rule_listing_group`
  - `return_rule_listing_group`
- The following members were removed from `OrderManagementClient`:
  - `post_order_api`
- The following operations changed signature on `FulfillmentClient`:
| Operation | Previous signature | New signature |
| --- | --- | --- |
| `get_order` | `get_order(str order_id, Optional[str] field_groups, Optional[str] access_token, Optional[RequestOptions] request_options)` | `get_order(str order_id, Optional["GetFieldGroupsQueryParameterTypeGetFieldGroupsQueryParameterType2"] field_groups, Optional[str] access_token, Optional[RequestOptions] request_options)` |
| `get_orders` | `get_orders(Optional[str] field_groups, Optional[str] filter, Optional[str] limit, Optional[str] offset, Optional[str] order_ids, Optional[str] access_token, Optional[RequestOptions] request_options)` | `get_orders(Optional["GetFieldGroupsQueryParameterTypeGetFieldGroupsQueryParameterType"] field_groups, Optional[str] filter, Optional[str] limit, Optional[str] offset, Optional[str] order_ids, Optional[str] access_token, Optional[RequestOptions] request_options)` |

- Removed the `http_allowed_hosts` argument of `OrderManagementConfiguration`. Plain `http` is now accepted only for loopback hosts (`127.0.0.1`, `::1` or `localhost`) that are in `allowed_hosts`; add the host there instead.

### Security

- The Kiota auth provider no longer returns the access token for an untrusted URL. The GraphQL clients raise `ValueError` instead of sending the token when `graphql_base_url` is not trusted, including after it was changed or a host was removed from `allowed_hosts`.

### Added

- The following operations were added to `FulfillmentClient`:
  - `create_additional_shipping_fulfillment`

- `OrderManagementConfiguration.is_trusted_url(url)` and `LOOPBACK_HOSTS` in `ebay_order_management.configuration`. A URL is trusted when its host is in `allowed_hosts` and it uses `https`, or `http` on a loopback host.

### Changed

- Updated the `fulfillment` OpenAPI document to the latest definitions.
- Updated the GraphQL schema to the latest definitions.
- `get_allowed_hosts()` returns hosts lowercased and without IPv6 brackets, so `[::1]` and `::1` match.
- A rejected base URL now says whether the scheme or the host is not trusted.
