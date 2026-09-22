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
"""Typed Post Order Api REST wrapper.

One method per operationId, delegating to the generated Kiota
`PostOrderApiApiClient`.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Optional, cast

from ...configuration.order_management_configuration import OrderManagementConfiguration
from ...configuration.request_options import RequestOptions
from ...generated_kiota.post_order_api.post_order.v2.cancellation.item.with_cancel_item_request_builder import (
    WithCancelItemRequestBuilder,
)
from ...generated_kiota.post_order_api.post_order.v2.cancellation.search.search_request_builder import (
    SearchRequestBuilder as SearchRequestBuilderSearchRequestBuilder,
)
from ...generated_kiota.post_order_api.post_order.v2.casemanagement.search.search_request_builder import (
    SearchRequestBuilder as SearchRequestBuilderSearchRequestBuilder2,
)
from ...generated_kiota.post_order_api.post_order.v2.inquiry.search.search_request_builder import (
    SearchRequestBuilder as SearchRequestBuilderSearchRequestBuilder3,
)
from ...generated_kiota.post_order_api.post_order.v2.return_.item.tracking.tracking_request_builder import (
    TrackingRequestBuilder,
)
from ...generated_kiota.post_order_api.post_order.v2.return_.item.with_return_item_request_builder import (
    WithReturnItemRequestBuilder,
)
from ...generated_kiota.post_order_api.post_order.v2.return_.return_request_builder import (
    ReturnRequestBuilder,
)
from ...generated_kiota.post_order_api.post_order.v2.return_.search.search_request_builder import (
    SearchRequestBuilder as SearchRequestBuilderSearchRequestBuilder4,
)
from ...generated_kiota.post_order_api.post_order_api_api_client import (
    PostOrderApiApiClient,
)
from ._kiota_rest_support import (
    KiotaClientTransport,
    KiotaRequestInformation,
    KiotaRestClient,
)

if TYPE_CHECKING:
    from ...generated_kiota.post_order_api.models.appeal_request import AppealRequest
    from ...generated_kiota.post_order_api.models.buyer_close_case_request import (
        BuyerCloseCaseRequest,
    )
    from ...generated_kiota.post_order_api.models.buyer_close_inquiry_request import (
        BuyerCloseInquiryRequest,
    )
    from ...generated_kiota.post_order_api.models.case_details_response import (
        CaseDetailsResponse,
    )
    from ...generated_kiota.post_order_api.models.case_search_response import (
        CaseSearchResponse,
    )
    from ...generated_kiota.post_order_api.models.case_voluntary_refund_request import (
        CaseVoluntaryRefundRequest,
    )
    from ...generated_kiota.post_order_api.models.create_inquiry_request import (
        CreateInquiryRequest,
    )
    from ...generated_kiota.post_order_api.models.create_return_request import (
        CreateReturnRequest,
    )
    from ...generated_kiota.post_order_api.models.decide_return_request import (
        DecideReturnRequest,
    )
    from ...generated_kiota.post_order_api.models.escalate_inquiry_request import (
        EscalateInquiryRequest,
    )
    from ...generated_kiota.post_order_api.models.escalate_request import (
        EscalateRequest,
    )
    from ...generated_kiota.post_order_api.models.inquiry_details_response import (
        InquiryDetailsResponse,
    )
    from ...generated_kiota.post_order_api.models.inquiry_search_response import (
        InquirySearchResponse,
    )
    from ...generated_kiota.post_order_api.models.inquiry_voluntary_refund_request import (
        InquiryVoluntaryRefundRequest,
    )
    from ...generated_kiota.post_order_api.models.issue_refund_request import (
        IssueRefundRequest,
    )
    from ...generated_kiota.post_order_api.models.mark_as_received_request import (
        MarkAsReceivedRequest,
    )
    from ...generated_kiota.post_order_api.models.provide_label_request import (
        ProvideLabelRequest,
    )
    from ...generated_kiota.post_order_api.models.provide_shipment_info_request import (
        ProvideShipmentInfoRequest,
    )
    from ...generated_kiota.post_order_api.models.return_address_request import (
        ReturnAddressRequest,
    )
    from ...generated_kiota.post_order_api.models.seller_provide_refund_info_request import (
        SellerProvideRefundInfoRequest,
    )
    from ...generated_kiota.post_order_api.models.send_message_request import (
        SendMessageRequest,
    )
    from ...generated_kiota.post_order_api.models.shipment_info_request import (
        ShipmentInfoRequest,
    )
    from ...generated_kiota.post_order_api.models.upload_file_request import (
        UploadFileRequest,
    )
    from ...generated_kiota.post_order_api.models.voluntary_refund_response import (
        VoluntaryRefundResponse,
    )

class PostOrderApiClient(KiotaRestClient):
    def __init__(self, kiota: PostOrderApiApiClient, config: OrderManagementConfiguration) -> None:
        super().__init__(config)
        self._kiota = kiota

    async def check_cancellation_eligibility(
        self,
        body: bytes,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        transport = cast(KiotaClientTransport, self._kiota)
        request = cast(KiotaRequestInformation, self._kiota.post_order.v2.cancellation.check_eligibility.to_post_request_information(body, request_configuration=config))
        adapter = transport.request_adapter
        await self._run(
            access_token,
            lambda: adapter.send_no_content_async(request, None),
        )
        return None

    async def get_cancellation(
        self,
        cancel_id: str,
        *,
        fieldgroups: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        query_parameters = WithCancelItemRequestBuilder.WithCancelItemRequestBuilderGetQueryParameters(fieldgroups=fieldgroups)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        await self._run(
            access_token,
            lambda: self._kiota.post_order.v2.cancellation.by_cancel_id(cancel_id).get(request_configuration=config),
        )
        return None

    async def create_cancellation_request(
        self,
        body: bytes,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        transport = cast(KiotaClientTransport, self._kiota)
        request = cast(KiotaRequestInformation, self._kiota.post_order.v2.cancellation.to_post_request_information(body, request_configuration=config))
        adapter = transport.request_adapter
        await self._run(
            access_token,
            lambda: adapter.send_no_content_async(request, None),
        )
        return None

    async def confirm(
        self,
        cancel_id: str,
        body: bytes,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        transport = cast(KiotaClientTransport, self._kiota)
        request = cast(KiotaRequestInformation, self._kiota.post_order.v2.cancellation.by_cancel_id(cancel_id).confirm.to_post_request_information(body, request_configuration=config))
        adapter = transport.request_adapter
        await self._run(
            access_token,
            lambda: adapter.send_no_content_async(request, None),
        )
        return None

    async def search_cancellations(
        self,
        *,
        cancel_id: Optional[str] = None,
        creation_date_range_from: Optional[str] = None,
        creation_date_range_to: Optional[str] = None,
        item_id: Optional[str] = None,
        legacy_order_id: Optional[str] = None,
        limit: Optional[str] = None,
        offset: Optional[str] = None,
        role: Optional[str] = None,
        sort: Optional[str] = None,
        transaction_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        query_parameters = SearchRequestBuilderSearchRequestBuilder.SearchRequestBuilderGetQueryParameters(cancel_id=cancel_id, creation_date_range_from=creation_date_range_from, creation_date_range_to=creation_date_range_to, item_id=item_id, legacy_order_id=legacy_order_id, limit=limit, offset=offset, role=role, sort=sort, transaction_id=transaction_id)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        await self._run(
            access_token,
            lambda: self._kiota.post_order.v2.cancellation.search.get(request_configuration=config),
        )
        return None

    async def approve_cancellation(
        self,
        cancel_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.post_order.v2.cancellation.by_cancel_id(cancel_id).approve.post(request_configuration=config),
        )
        return None

    async def reject_cancellation(
        self,
        cancel_id: str,
        body: bytes,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        transport = cast(KiotaClientTransport, self._kiota)
        request = cast(KiotaRequestInformation, self._kiota.post_order.v2.cancellation.by_cancel_id(cancel_id).reject.to_post_request_information(body, request_configuration=config))
        adapter = transport.request_adapter
        await self._run(
            access_token,
            lambda: adapter.send_no_content_async(request, None),
        )
        return None

    async def appeal_case_decision(
        self,
        case_id: str,
        body: "AppealRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.post_order.v2.casemanagement.by_case_id(case_id).appeal.post(body, request_configuration=config),
        )
        return None

    async def get_case(
        self,
        case_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["CaseDetailsResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.post_order.v2.casemanagement.by_case_id(case_id).get(request_configuration=config),
        )

    async def issue_case_refund(
        self,
        case_id: str,
        body: "CaseVoluntaryRefundRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["VoluntaryRefundResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.post_order.v2.casemanagement.by_case_id(case_id).issue_refund.post(body, request_configuration=config),
        )

    async def provide_case_return_address(
        self,
        case_id: str,
        body: "ReturnAddressRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.post_order.v2.casemanagement.by_case_id(case_id).provide_return_address.post(body, request_configuration=config),
        )
        return None

    async def close_case(
        self,
        case_id: str,
        body: "BuyerCloseCaseRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.post_order.v2.casemanagement.by_case_id(case_id).close.post(body, request_configuration=config),
        )
        return None

    async def provide_case_shipment_info(
        self,
        case_id: str,
        body: "ProvideShipmentInfoRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.post_order.v2.casemanagement.by_case_id(case_id).provide_shipment_info.post(body, request_configuration=config),
        )
        return None

    async def search_cases(
        self,
        *,
        case_creation_date_range_from: Optional[str] = None,
        case_creation_date_range_to: Optional[str] = None,
        case_status_filter: Optional[str] = None,
        fieldgroups: Optional[str] = None,
        item_id: Optional[str] = None,
        limit: Optional[str] = None,
        offset: Optional[str] = None,
        order_id: Optional[str] = None,
        return_id: Optional[str] = None,
        sort: Optional[str] = None,
        transaction_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["CaseSearchResponse"]:
        query_parameters = SearchRequestBuilderSearchRequestBuilder2.SearchRequestBuilderGetQueryParameters(case_creation_date_range_from=case_creation_date_range_from, case_creation_date_range_to=case_creation_date_range_to, case_status_filter=case_status_filter, fieldgroups=fieldgroups, item_id=item_id, limit=limit, offset=offset, order_id=order_id, return_id=return_id, sort=sort, transaction_id=transaction_id)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.post_order.v2.casemanagement.search.get(request_configuration=config),
        )

    async def create_inquiry(
        self,
        body: "CreateInquiryRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.post_order.v2.inquiry.empty_path_segment.post(body, request_configuration=config),
        )
        return None

    async def send_inquiry_message(
        self,
        inquiry_id: str,
        body: "SendMessageRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.post_order.v2.inquiry.by_inquiry_id(inquiry_id).send_message.post(body, request_configuration=config),
        )
        return None

    async def escalate_inquiry(
        self,
        inquiry_id: str,
        body: "EscalateInquiryRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.post_order.v2.inquiry.by_inquiry_id(inquiry_id).escalate.post(body, request_configuration=config),
        )
        return None

    async def close_inquiry(
        self,
        inquiry_id: str,
        body: "BuyerCloseInquiryRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.post_order.v2.inquiry.by_inquiry_id(inquiry_id).close.post(body, request_configuration=config),
        )
        return None

    async def confirm_inquiry_refund(
        self,
        inquiry_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.post_order.v2.inquiry.by_inquiry_id(inquiry_id).confirm_refund.post(request_configuration=config),
        )
        return None

    async def get_inquiry(
        self,
        inquiry_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["InquiryDetailsResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.post_order.v2.inquiry.by_inquiry_id(inquiry_id).get(request_configuration=config),
        )

    async def issue_inquiry_refund(
        self,
        inquiry_id: str,
        body: "InquiryVoluntaryRefundRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["VoluntaryRefundResponse"]:
        config = self._request_configuration(request_options)
        return await self._run(
            access_token,
            lambda: self._kiota.post_order.v2.inquiry.by_inquiry_id(inquiry_id).issue_refund.post(body, request_configuration=config),
        )

    async def provide_inquiry_shipment_info(
        self,
        inquiry_id: str,
        body: "ShipmentInfoRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.post_order.v2.inquiry.by_inquiry_id(inquiry_id).provide_shipment_info.post(body, request_configuration=config),
        )
        return None

    async def search_inquiries(
        self,
        *,
        fieldgroups: Optional[str] = None,
        inquiry_creation_date_range_from: Optional[str] = None,
        inquiry_creation_date_range_to: Optional[str] = None,
        inquiry_status: Optional[str] = None,
        item_id: Optional[str] = None,
        limit: Optional[str] = None,
        offset: Optional[str] = None,
        order_id: Optional[str] = None,
        sort: Optional[str] = None,
        transaction_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Optional["InquirySearchResponse"]:
        query_parameters = SearchRequestBuilderSearchRequestBuilder3.SearchRequestBuilderGetQueryParameters(fieldgroups=fieldgroups, inquiry_creation_date_range_from=inquiry_creation_date_range_from, inquiry_creation_date_range_to=inquiry_creation_date_range_to, inquiry_status=inquiry_status, item_id=item_id, limit=limit, offset=offset, order_id=order_id, sort=sort, transaction_id=transaction_id)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        return await self._run(
            access_token,
            lambda: self._kiota.post_order.v2.inquiry.search.get(request_configuration=config),
        )

    async def provide_inquiry_refund_info(
        self,
        inquiry_id: str,
        body: "SellerProvideRefundInfoRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.post_order.v2.inquiry.by_inquiry_id(inquiry_id).provide_refund_info.post(body, request_configuration=config),
        )
        return None

    async def create_return_request(
        self,
        body: "CreateReturnRequest",
        *,
        fieldgroups: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        query_parameters = ReturnRequestBuilder.ReturnRequestBuilderPostQueryParameters(fieldgroups=fieldgroups)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        await self._run(
            access_token,
            lambda: self._kiota.post_order.v2.return_.post(body, request_configuration=config),
        )
        return None

    async def get_return(
        self,
        return_id: str,
        *,
        fieldgroups: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        query_parameters = WithReturnItemRequestBuilder.WithReturnItemRequestBuilderGetQueryParameters(fieldgroups=fieldgroups)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        await self._run(
            access_token,
            lambda: self._kiota.post_order.v2.return_.by_return_id(return_id).get(request_configuration=config),
        )
        return None

    async def search_returns(
        self,
        *,
        creation_date_range_from: Optional[str] = None,
        creation_date_range_to: Optional[str] = None,
        item_id: Optional[str] = None,
        limit: Optional[str] = None,
        offset: Optional[str] = None,
        order_id: Optional[str] = None,
        return_id: Optional[str] = None,
        return_state: Optional[str] = None,
        role: Optional[str] = None,
        sort: Optional[str] = None,
        states: Optional[str] = None,
        transaction_id: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        query_parameters = SearchRequestBuilderSearchRequestBuilder4.SearchRequestBuilderGetQueryParameters(creation_date_range_from=creation_date_range_from, creation_date_range_to=creation_date_range_to, item_id=item_id, limit=limit, offset=offset, order_id=order_id, return_id=return_id, return_state=return_state, role=role, sort=sort, states=states, transaction_id=transaction_id)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        await self._run(
            access_token,
            lambda: self._kiota.post_order.v2.return_.search.get(request_configuration=config),
        )
        return None

    async def escalate_return(
        self,
        return_id: str,
        body: "EscalateRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.post_order.v2.return_.by_return_id(return_id).escalate.post(body, request_configuration=config),
        )
        return None

    async def process_return_request(
        self,
        return_id: str,
        body: "DecideReturnRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.post_order.v2.return_.by_return_id(return_id).decide.post(body, request_configuration=config),
        )
        return None

    async def mark_item_received(
        self,
        return_id: str,
        body: "MarkAsReceivedRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.post_order.v2.return_.by_return_id(return_id).mark_as_received.post(body, request_configuration=config),
        )
        return None

    async def issue_return_refund(
        self,
        return_id: str,
        body: "IssueRefundRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.post_order.v2.return_.by_return_id(return_id).issue_refund.post(body, request_configuration=config),
        )
        return None

    async def get_shipment_tracking_info(
        self,
        return_id: str,
        *,
        carrier_used: Optional[str] = None,
        tracking_number: Optional[str] = None,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        query_parameters = TrackingRequestBuilder.TrackingRequestBuilderGetQueryParameters(carrier_used=carrier_used, tracking_number=tracking_number)
        config = self._request_configuration(request_options, query_parameters=query_parameters)
        await self._run(
            access_token,
            lambda: self._kiota.post_order.v2.return_.by_return_id(return_id).tracking.get(request_configuration=config),
        )
        return None

    async def send_return_message(
        self,
        return_id: str,
        body: "SendMessageRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.post_order.v2.return_.by_return_id(return_id).send_message.post(body, request_configuration=config),
        )
        return None

    async def add_shipping_label_info(
        self,
        return_id: str,
        body: "ProvideLabelRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.post_order.v2.return_.by_return_id(return_id).add_shipping_label.post(body, request_configuration=config),
        )
        return None

    async def upload_return_file(
        self,
        return_id: str,
        body: "UploadFileRequest",
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.post_order.v2.return_.by_return_id(return_id).file.upload.post(body, request_configuration=config),
        )
        return None

    async def get_return_files(
        self,
        return_id: str,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.post_order.v2.return_.by_return_id(return_id).files.get(request_configuration=config),
        )
        return None

    async def get_return_preferences(
        self,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        await self._run(
            access_token,
            lambda: self._kiota.post_order.v2.return_.preference.get(request_configuration=config),
        )
        return None

    async def set_return_preferences(
        self,
        body: bytes,
        *,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> None:
        config = self._request_configuration(request_options)
        transport = cast(KiotaClientTransport, self._kiota)
        request = cast(KiotaRequestInformation, self._kiota.post_order.v2.return_.preference.to_post_request_information(body, request_configuration=config))
        adapter = transport.request_adapter
        await self._run(
            access_token,
            lambda: adapter.send_no_content_async(request, None),
        )
        return None

