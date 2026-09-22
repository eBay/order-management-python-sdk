# Copyright 2026 eBay Inc.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
"""Typed Logistics REST wrapper.

One method per operationId, delegating to the generated Kiota
`LogisticsApiClient`.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Optional

from ...configuration.order_management_configuration import OrderManagementConfiguration
from ...configuration.request_options import RequestOptions
from ...generated_kiota.logistics.logistics_api_client import LogisticsApiClient
from ._kiota_rest_support import KiotaRestClient

if TYPE_CHECKING:
    from ...generated_kiota.logistics.models.create_shipment_from_quote_request import (
        CreateShipmentFromQuoteRequest,
    )
    from ...generated_kiota.logistics.models.shipment import Shipment
    from ...generated_kiota.logistics.models.shipping_quote import ShippingQuote
    from ...generated_kiota.logistics.models.shipping_quote_request import (
        ShippingQuoteRequest,
    )

class LogisticsClient(KiotaRestClient):
    def __init__(self, kiota: LogisticsApiClient, config: OrderManagementConfiguration) -> None:
        super().__init__(config)
        self._kiota = kiota

    async def cancel_shipment(
        self,
        shipment_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["Shipment"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.shipment.by_shipment_id(shipment_id).cancel.post(request_configuration=config),
        )

    async def create_from_shipping_quote(
        self,
        body: "CreateShipmentFromQuoteRequest",
        *,
        x_ebay_c_marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["Shipment"]:
        extra_headers: dict[str, str] = {}
        if x_ebay_c_marketplace_id is not None:
            extra_headers["X-EBAY-C-MARKETPLACE-ID"] = x_ebay_c_marketplace_id
        config = self._request_configuration(request_options, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.shipment.create_from_shipping_quote.post(body, request_configuration=config),
        )

    async def download_label_file(
        self,
        shipment_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional[bytes]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.shipment.by_shipment_id(shipment_id).download_label_file.get(request_configuration=config),
        )

    async def get_shipment(
        self,
        shipment_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["Shipment"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.shipment.by_shipment_id(shipment_id).get(request_configuration=config),
        )

    async def create_shipping_quote(
        self,
        body: "ShippingQuoteRequest",
        *,
        x_ebay_c_marketplace_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ShippingQuote"]:
        extra_headers: dict[str, str] = {}
        if x_ebay_c_marketplace_id is not None:
            extra_headers["X-EBAY-C-MARKETPLACE-ID"] = x_ebay_c_marketplace_id
        config = self._request_configuration(request_options, extra_headers=extra_headers)
        return await self._run(
            access_token,
            lambda: self._kiota.shipping_quote.post(body, request_configuration=config),
        )

    async def get_shipping_quote(
        self,
        shipping_quote_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ShippingQuote"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.shipping_quote.by_shipping_quote_id(shipping_quote_id).get(request_configuration=config),
        )

