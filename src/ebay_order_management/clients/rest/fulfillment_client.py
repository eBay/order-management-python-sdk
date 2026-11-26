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
"""Typed Fulfillment REST wrapper.

One method per operationId, delegating to the generated Kiota
`FulfillmentApiClient`.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Optional, cast

from kiota_abstractions.multipart_body import MultipartBody

from ...configuration.order_management_configuration import OrderManagementConfiguration
from ...configuration.request_options import RequestOptions
from ...generated_kiota.fulfillment.fulfillment_api_client import FulfillmentApiClient
from ...generated_kiota.fulfillment.models.upload_evidence_file_payment_dispute_response import (
    UploadEvidenceFilePaymentDisputeResponse,
)
from ...generated_kiota.fulfillment.order.get_field_groups_query_parameter_type import (
    GetFieldGroupsQueryParameterType as GetFieldGroupsQueryParameterTypeGetFieldGroupsQueryParameterType,
)
from ...generated_kiota.fulfillment.order.item.get_field_groups_query_parameter_type import (
    GetFieldGroupsQueryParameterType as GetFieldGroupsQueryParameterTypeGetFieldGroupsQueryParameterType2,
)
from ...generated_kiota.fulfillment.order.item.order_item_request_builder import (
    OrderItemRequestBuilder,
)
from ...generated_kiota.fulfillment.order.order_request_builder import (
    OrderRequestBuilder,
)
from ...generated_kiota.fulfillment.payment_dispute.item.fetch_evidence_content.fetch_evidence_content_request_builder import (
    Fetch_evidence_contentRequestBuilder,
)
from ...generated_kiota.fulfillment.payment_dispute_summary.payment_dispute_summary_request_builder import (
    Payment_dispute_summaryRequestBuilder,
)
from ._kiota_rest_support import (
    KiotaClientTransport,
    KiotaRequestInformation,
    KiotaRestClient,
)

if TYPE_CHECKING:
    from ...generated_kiota.fulfillment.models.accept_payment_dispute_request import (
        AcceptPaymentDisputeRequest,
    )
    from ...generated_kiota.fulfillment.models.add_evidence_payment_dispute_request import (
        AddEvidencePaymentDisputeRequest,
    )
    from ...generated_kiota.fulfillment.models.add_evidence_payment_dispute_response import (
        AddEvidencePaymentDisputeResponse,
    )
    from ...generated_kiota.fulfillment.models.contest_payment_dispute_request import (
        ContestPaymentDisputeRequest,
    )
    from ...generated_kiota.fulfillment.models.dispute_summary_response import (
        DisputeSummaryResponse,
    )
    from ...generated_kiota.fulfillment.models.issue_refund_request import (
        IssueRefundRequest,
    )
    from ...generated_kiota.fulfillment.models.order import Order
    from ...generated_kiota.fulfillment.models.order_search_paged_collection import (
        OrderSearchPagedCollection,
    )
    from ...generated_kiota.fulfillment.models.payment_dispute import PaymentDispute
    from ...generated_kiota.fulfillment.models.payment_dispute_activity_history import (
        PaymentDisputeActivityHistory,
    )
    from ...generated_kiota.fulfillment.models.refund import Refund
    from ...generated_kiota.fulfillment.models.shipping_fulfillment import (
        ShippingFulfillment,
    )
    from ...generated_kiota.fulfillment.models.shipping_fulfillment_details import (
        ShippingFulfillmentDetails,
    )
    from ...generated_kiota.fulfillment.models.shipping_fulfillment_paged_collection import (
        ShippingFulfillmentPagedCollection,
    )
    from ...generated_kiota.fulfillment.models.shipping_tracking_details import (
        ShippingTrackingDetails,
    )
    from ...generated_kiota.fulfillment.models.update_evidence_payment_dispute_request import (
        UpdateEvidencePaymentDisputeRequest,
    )

class FulfillmentClient(KiotaRestClient):
    def __init__(self, kiota: FulfillmentApiClient, config: OrderManagementConfiguration) -> None:
        super().__init__(config)
        self._kiota = kiota

    async def get_order(
        self,
        order_id: str,
        *,
        field_groups: Optional["GetFieldGroupsQueryParameterTypeGetFieldGroupsQueryParameterType2"] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["Order"]:
        query_parameters = OrderItemRequestBuilder.OrderItemRequestBuilderGetQueryParameters(field_groups=field_groups)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.order.by_order_id(order_id).get(request_configuration=config),
        )

    async def get_orders(
        self,
        *,
        field_groups: Optional["GetFieldGroupsQueryParameterTypeGetFieldGroupsQueryParameterType"] = None,
        filter: Optional[str] = None,
        limit: Optional[str] = None,
        offset: Optional[str] = None,
        order_ids: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["OrderSearchPagedCollection"]:
        query_parameters = OrderRequestBuilder.OrderRequestBuilderGetQueryParameters(field_groups=field_groups, filter=filter, limit=limit, offset=offset, order_ids=order_ids)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.order.get(request_configuration=config),
        )

    async def issue_refund(
        self,
        order_id: str,
        body: "IssueRefundRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["Refund"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.order.by_order_id(order_id).issue_refund.post(body, request_configuration=config),
        )

    async def get_shipping_fulfillments(
        self,
        order_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ShippingFulfillmentPagedCollection"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.order.by_order_id(order_id).shipping_fulfillment.get(request_configuration=config),
        )

    async def create_shipping_fulfillment(
        self,
        order_id: str,
        body: "ShippingFulfillmentDetails",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.order.by_order_id(order_id).shipping_fulfillment.post(body, request_configuration=config),
        )
        return None

    async def get_shipping_fulfillment(
        self,
        fulfillment_id: str,
        order_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["ShippingFulfillment"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.order.by_order_id(order_id).shipping_fulfillment.by_fulfillment_id(fulfillment_id).get(request_configuration=config),
        )

    async def get_payment_dispute(
        self,
        payment_dispute_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["PaymentDispute"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.payment_dispute.by_payment_dispute_id(payment_dispute_id).get(request_configuration=config),
        )

    async def fetch_evidence_content(
        self,
        payment_dispute_id: str,
        *,
        evidence_id: Optional[str] = None,
        file_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional[bytes]:
        query_parameters = Fetch_evidence_contentRequestBuilder.Fetch_evidence_contentRequestBuilderGetQueryParameters(evidence_id=evidence_id, file_id=file_id)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.payment_dispute.by_payment_dispute_id(payment_dispute_id).fetch_evidence_content.get(request_configuration=config),
        )

    async def get_activities(
        self,
        payment_dispute_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["PaymentDisputeActivityHistory"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.payment_dispute.by_payment_dispute_id(payment_dispute_id).activity.get(request_configuration=config),
        )

    async def get_payment_dispute_summaries(
        self,
        *,
        order_id: Optional[str] = None,
        buyer_username: Optional[str] = None,
        open_date_from: Optional[str] = None,
        open_date_to: Optional[str] = None,
        payment_dispute_status: Optional[str] = None,
        limit: Optional[str] = None,
        offset: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["DisputeSummaryResponse"]:
        query_parameters = Payment_dispute_summaryRequestBuilder.Payment_dispute_summaryRequestBuilderGetQueryParameters(order_id=order_id, buyer_username=buyer_username, open_date_from=open_date_from, open_date_to=open_date_to, payment_dispute_status=payment_dispute_status, limit=limit, offset=offset)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.payment_dispute_summary.get(request_configuration=config),
        )

    async def contest_payment_dispute(
        self,
        payment_dispute_id: str,
        body: "ContestPaymentDisputeRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.payment_dispute.by_payment_dispute_id(payment_dispute_id).contest.post(body, request_configuration=config),
        )
        return None

    async def accept_payment_dispute(
        self,
        payment_dispute_id: str,
        body: "AcceptPaymentDisputeRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.payment_dispute.by_payment_dispute_id(payment_dispute_id).accept.post(body, request_configuration=config),
        )
        return None

    async def upload_evidence_file(
        self,
        payment_dispute_id: str,
        body: bytes,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["UploadEvidenceFilePaymentDisputeResponse"]:
        config = self._request_configuration(request_options)
        transport = cast(KiotaClientTransport, self._kiota)
        request = cast(KiotaRequestInformation, self._kiota.payment_dispute.by_payment_dispute_id(payment_dispute_id).upload_evidence_file.to_post_request_information(config))
        adapter = transport.request_adapter
        multipart_body: MultipartBody[bytes] = MultipartBody()
        multipart_body.add_or_replace_part("file", "application/octet-stream", body)
        request.set_content_from_parsable(adapter, "multipart/form-data", multipart_body)
        return await self._run(
            access_token,
            lambda: adapter.send_async(request, UploadEvidenceFilePaymentDisputeResponse, None),
        )

    async def add_evidence(
        self,
        payment_dispute_id: str,
        body: "AddEvidencePaymentDisputeRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["AddEvidencePaymentDisputeResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.payment_dispute.by_payment_dispute_id(payment_dispute_id).add_evidence.post(body, request_configuration=config),
        )

    async def update_evidence(
        self,
        payment_dispute_id: str,
        body: "UpdateEvidencePaymentDisputeRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.payment_dispute.by_payment_dispute_id(payment_dispute_id).update_evidence.post(body, request_configuration=config),
        )
        return None

    async def create_additional_shipping_fulfillment(
        self,
        order_id: str,
        body: "ShippingTrackingDetails",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.order.by_order_id(order_id).shipping_fulfillment.create_additional.post(body, request_configuration=config),
        )
        return None

