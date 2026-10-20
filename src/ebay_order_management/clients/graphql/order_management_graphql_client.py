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
"""Typed GraphQL client wrapping ariadne-codegen output."""

from __future__ import annotations

from collections.abc import Awaitable, Callable
from typing import Optional, TypeVar

import httpx

from ...configuration.order_management_configuration import OrderManagementConfiguration
from ...configuration.request_options import RequestOptions
from ...configuration.token_context import TokenContext, resolve_access_token
from ...exceptions.graphql_exception import GraphQLException
from ...generated.graphql_client import (
    AddListingsToReturnRuleListingGroup,
    AddListingsToReturnRuleListingGroupInput,
    AppendSellerReturnResponseRule,
    AppendSellerReturnResponseRuleInput,
    AppendSellerReturnToAddressRule,
    AppendSellerReturnToAddressRuleInput,
    ApproveContractCancellation,
    ApproveContractCancellationInput,
    ApproveReturn,
    ApproveReturnInput,
    AttachReturnShipmentLabel,
    AttachReturnShipmentLabelInput,
    BulkUpdateItemCommitmentTags,
    BulkUpdateItemCommitmentTagsInput,
    BulkUpdateOrderTags,
    BulkUpdateOrderTagsInput,
    BulkUpdatePurchaseQuotes,
    BulkUpdatePurchaseQuotesInput,
    CommitToPurchase,
    CommitToPurchaseInput,
    ContractCancellation,
    ContractCancellationInput,
    CreateInStoreReturn,
    CreateInStoreReturnInput,
    CreateItemCommitmentCancellation,
    CreateItemCommitmentCancellationInput,
    CreateOrderCancellation,
    CreateOrderCancellationInput,
    CreatePurchaseQuote,
    CreatePurchaseQuoteCancellation,
    CreatePurchaseQuoteCancellationInput,
    CreatePurchaseQuoteInput,
    CreateReturnRuleListingGroup,
    CreateReturnRuleListingGroupInput,
    DeclineContractCancellation,
    DeclineContractCancellationInput,
    DeclineReturn,
    DeclineReturnInput,
    DeleteReturnRuleListingGroup,
    DeleteReturnRuleListingGroupInput,
    DeleteSellerReturnRule,
    DeleteSellerReturnRuleInput,
    ExchangeAmountScenario,
    ItemCommitments,
    ItemCommitmentsByIds,
    ItemCommitmentsByIdsInput,
    ItemCommitmentsInput,
    MarkItemCommitmentsPaid,
    MarkItemCommitmentsPaidInput,
    MarkOrdersPaid,
    MarkOrdersPaidInput,
    OrderInquiry,
    OrderInquiryInput,
    OrderLineItemsByIds,
    OrderLineItemsByIdsInput,
    OrderManagementGraphQLGeneratedClient,
    OrderReturn,
    OrderReturnInput,
    Orders,
    OrdersByIds,
    OrdersByIdsInput,
    OrdersInput,
    ProcessOrderInquiryRefund,
    ProcessOrderInquiryRefundInput,
    ProcessReturnRefund,
    ProcessReturnRefundInput,
    ProposeKeepItemWithPartialRefund,
    ProposeKeepItemWithPartialRefundInput,
    ProvideRmaNumber,
    ProvideRmaNumberInput,
    ProvideShipmentInfoForItemNotReceivedInquiry,
    ProvideShipmentInfoForItemNotReceivedInquiryInput,
    PurchaseQuoteLineItemsByIds,
    PurchaseQuoteLineItemsByIdsInput,
    PurchaseQuotes,
    PurchaseQuotesByIds,
    PurchaseQuotesByIdsInput,
    PurchaseQuotesInput,
    RecordReturnLabelSentOffline,
    RecordReturnLabelSentOfflineInput,
    RecordReturnReceived,
    RecordReturnReceivedInput,
    RequestPurchaseQuote,
    RequestPurchaseQuoteInput,
    ReturnRuleListingGroup,
    ReturnRuleListingGroupInput,
    SellerContractCancellations,
    SellerContractCancellationsInput,
    SellerOrderInquiries,
    SellerOrderInquiriesInput,
    SellerOrderReturns,
    SellerOrderReturnsInput,
    SellerReturnPreference,
    SellerReturnPreferenceInput,
    SendOrderInquiryMessage,
    SendOrderInquiryMessageInput,
    SendReturnMessage,
    SendReturnMessageInput,
    SubmitOrderInquiryReferral,
    SubmitOrderInquiryReferralInput,
    SubmitReturnReferral,
    SubmitReturnReferralInput,
    UpdateSellerReturnResponseRuleCondition,
    UpdateSellerReturnResponseRuleConditionInput,
    UpdateSellerReturnResponseRulesPriorities,
    UpdateSellerReturnResponseRulesPrioritiesInput,
    UpdateSellerReturnRuleStatus,
    UpdateSellerReturnRuleStatusInput,
    UpdateSellerReturnToAddressRuleCondition,
    UpdateSellerReturnToAddressRuleConditionInput,
    UpdateSellerReturnToAddressRulesPriorities,
    UpdateSellerReturnToAddressRulesPrioritiesInput,
    UpdateSellerRmaPreference,
    UpdateSellerRmaPreferenceInput,
)
from ...generated.graphql_client.exceptions import (
    GraphQLClientGraphQLMultiError,
    GraphQLClientHttpError,
)
from .dynamic_graphql_client import DynamicGraphQLClient
from .json_types import JSONValue

T = TypeVar("T")


class OrderManagementGraphQLClient:
    def __init__(
        self,
        dynamic: DynamicGraphQLClient,
        config: OrderManagementConfiguration,
        http_client: httpx.AsyncClient | None = None,
    ) -> None:
        self._dynamic = dynamic
        self._config = config
        self._owns_http_client = http_client is None
        self._client = OrderManagementGraphQLGeneratedClient(
            url=config.get_graphql_base_url(),
            http_client=http_client  # type: ignore[arg-type]
            or httpx.AsyncClient(
                timeout=httpx.Timeout(10.0, connect=10.0, read=30.0, write=30.0),
                verify=True,
            ),
        )

    async def _run(
        self,
        call: Callable[[dict[str, str]], Awaitable[T]],
        *,
        access_token: Optional[str],
        request_options: Optional[RequestOptions],
    ) -> T:
        token = resolve_access_token(access_token, self._config.get_access_token())
        headers = httpx.Headers(self._config.get_default_request_options().get_headers())
        if request_options is not None:
            headers.update(request_options.get_headers())
        headers["Authorization"] = f"Bearer {token}"
        try:
            if access_token is not None:
                with TokenContext.run_with(access_token):
                    return await call(dict(headers))
            return await call(dict(headers))
        except GraphQLClientGraphQLMultiError as exc:
            raise GraphQLException([str(err) for err in exc.errors]) from exc
        except GraphQLClientHttpError as exc:
            raise GraphQLException([f"GraphQL HTTP {exc.status_code}"]) from exc

    async def add_listings_to_return_rule_listing_group(
        self,
        input: AddListingsToReturnRuleListingGroupInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> AddListingsToReturnRuleListingGroup:
        return await self._run(
            lambda headers: self._client.add_listings_to_return_rule_listing_group(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def append_seller_return_response_rule(
        self,
        input: AppendSellerReturnResponseRuleInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> AppendSellerReturnResponseRule:
        return await self._run(
            lambda headers: self._client.append_seller_return_response_rule(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def append_seller_return_to_address_rule(
        self,
        input: AppendSellerReturnToAddressRuleInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> AppendSellerReturnToAddressRule:
        return await self._run(
            lambda headers: self._client.append_seller_return_to_address_rule(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def approve_contract_cancellation(
        self,
        input: ApproveContractCancellationInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> ApproveContractCancellation:
        return await self._run(
            lambda headers: self._client.approve_contract_cancellation(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def approve_return(
        self,
        input: ApproveReturnInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> ApproveReturn:
        return await self._run(
            lambda headers: self._client.approve_return(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def attach_return_shipment_label(
        self,
        input: AttachReturnShipmentLabelInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> AttachReturnShipmentLabel:
        return await self._run(
            lambda headers: self._client.attach_return_shipment_label(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def bulk_update_item_commitment_tags(
        self,
        input: BulkUpdateItemCommitmentTagsInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> BulkUpdateItemCommitmentTags:
        return await self._run(
            lambda headers: self._client.bulk_update_item_commitment_tags(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def bulk_update_order_tags(
        self,
        input: BulkUpdateOrderTagsInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> BulkUpdateOrderTags:
        return await self._run(
            lambda headers: self._client.bulk_update_order_tags(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def bulk_update_purchase_quotes(
        self,
        input: BulkUpdatePurchaseQuotesInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> BulkUpdatePurchaseQuotes:
        return await self._run(
            lambda headers: self._client.bulk_update_purchase_quotes(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def commit_to_purchase(
        self,
        input: CommitToPurchaseInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> CommitToPurchase:
        return await self._run(
            lambda headers: self._client.commit_to_purchase(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def contract_cancellation(
        self,
        input: ContractCancellationInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> ContractCancellation:
        return await self._run(
            lambda headers: self._client.contract_cancellation(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def create_in_store_return(
        self,
        input: CreateInStoreReturnInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> CreateInStoreReturn:
        return await self._run(
            lambda headers: self._client.create_in_store_return(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def create_item_commitment_cancellation(
        self,
        input: CreateItemCommitmentCancellationInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> CreateItemCommitmentCancellation:
        return await self._run(
            lambda headers: self._client.create_item_commitment_cancellation(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def create_order_cancellation(
        self,
        input: CreateOrderCancellationInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> CreateOrderCancellation:
        return await self._run(
            lambda headers: self._client.create_order_cancellation(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def create_purchase_quote(
        self,
        input: CreatePurchaseQuoteInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> CreatePurchaseQuote:
        return await self._run(
            lambda headers: self._client.create_purchase_quote(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def create_purchase_quote_cancellation(
        self,
        input: CreatePurchaseQuoteCancellationInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> CreatePurchaseQuoteCancellation:
        return await self._run(
            lambda headers: self._client.create_purchase_quote_cancellation(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def create_return_rule_listing_group(
        self,
        input: CreateReturnRuleListingGroupInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> CreateReturnRuleListingGroup:
        return await self._run(
            lambda headers: self._client.create_return_rule_listing_group(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def decline_contract_cancellation(
        self,
        input: DeclineContractCancellationInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> DeclineContractCancellation:
        return await self._run(
            lambda headers: self._client.decline_contract_cancellation(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def decline_return(
        self,
        input: DeclineReturnInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> DeclineReturn:
        return await self._run(
            lambda headers: self._client.decline_return(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def delete_return_rule_listing_group(
        self,
        input: DeleteReturnRuleListingGroupInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> DeleteReturnRuleListingGroup:
        return await self._run(
            lambda headers: self._client.delete_return_rule_listing_group(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def delete_seller_return_rule(
        self,
        input: DeleteSellerReturnRuleInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> DeleteSellerReturnRule:
        return await self._run(
            lambda headers: self._client.delete_seller_return_rule(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def item_commitments(
        self,
        input: ItemCommitmentsInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> ItemCommitments:
        return await self._run(
            lambda headers: self._client.item_commitments(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def item_commitments_by_ids(
        self,
        input: ItemCommitmentsByIdsInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> ItemCommitmentsByIds:
        return await self._run(
            lambda headers: self._client.item_commitments_by_ids(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def mark_item_commitments_paid(
        self,
        input: MarkItemCommitmentsPaidInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> MarkItemCommitmentsPaid:
        return await self._run(
            lambda headers: self._client.mark_item_commitments_paid(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def mark_orders_paid(
        self,
        input: MarkOrdersPaidInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> MarkOrdersPaid:
        return await self._run(
            lambda headers: self._client.mark_orders_paid(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def order_inquiry(
        self,
        input: OrderInquiryInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> OrderInquiry:
        return await self._run(
            lambda headers: self._client.order_inquiry(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def order_line_items_by_ids(
        self,
        input: OrderLineItemsByIdsInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> OrderLineItemsByIds:
        return await self._run(
            lambda headers: self._client.order_line_items_by_ids(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def order_return(
        self,
        input: OrderReturnInput,
        scenario: ExchangeAmountScenario,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> OrderReturn:
        return await self._run(
            lambda headers: self._client.order_return(
                input,
                scenario,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def orders(
        self,
        input: OrdersInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> Orders:
        return await self._run(
            lambda headers: self._client.orders(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def orders_by_ids(
        self,
        input: OrdersByIdsInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> OrdersByIds:
        return await self._run(
            lambda headers: self._client.orders_by_ids(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def process_order_inquiry_refund(
        self,
        input: ProcessOrderInquiryRefundInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> ProcessOrderInquiryRefund:
        return await self._run(
            lambda headers: self._client.process_order_inquiry_refund(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def process_return_refund(
        self,
        input: ProcessReturnRefundInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> ProcessReturnRefund:
        return await self._run(
            lambda headers: self._client.process_return_refund(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def propose_keep_item_with_partial_refund(
        self,
        input: ProposeKeepItemWithPartialRefundInput,
        scenario: ExchangeAmountScenario,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> ProposeKeepItemWithPartialRefund:
        return await self._run(
            lambda headers: self._client.propose_keep_item_with_partial_refund(
                input,
                scenario,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def provide_rma_number(
        self,
        input: ProvideRmaNumberInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> ProvideRmaNumber:
        return await self._run(
            lambda headers: self._client.provide_rma_number(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def provide_shipment_info_for_item_not_received_inquiry(
        self,
        input: ProvideShipmentInfoForItemNotReceivedInquiryInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> ProvideShipmentInfoForItemNotReceivedInquiry:
        return await self._run(
            lambda headers: self._client.provide_shipment_info_for_item_not_received_inquiry(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def purchase_quote_line_items_by_ids(
        self,
        input: PurchaseQuoteLineItemsByIdsInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> PurchaseQuoteLineItemsByIds:
        return await self._run(
            lambda headers: self._client.purchase_quote_line_items_by_ids(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def purchase_quotes(
        self,
        input: PurchaseQuotesInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> PurchaseQuotes:
        return await self._run(
            lambda headers: self._client.purchase_quotes(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def purchase_quotes_by_ids(
        self,
        input: PurchaseQuotesByIdsInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> PurchaseQuotesByIds:
        return await self._run(
            lambda headers: self._client.purchase_quotes_by_ids(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def record_return_label_sent_offline(
        self,
        input: RecordReturnLabelSentOfflineInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> RecordReturnLabelSentOffline:
        return await self._run(
            lambda headers: self._client.record_return_label_sent_offline(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def record_return_received(
        self,
        input: RecordReturnReceivedInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> RecordReturnReceived:
        return await self._run(
            lambda headers: self._client.record_return_received(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def request_purchase_quote(
        self,
        input: RequestPurchaseQuoteInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> RequestPurchaseQuote:
        return await self._run(
            lambda headers: self._client.request_purchase_quote(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def return_rule_listing_group(
        self,
        input: ReturnRuleListingGroupInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> ReturnRuleListingGroup:
        return await self._run(
            lambda headers: self._client.return_rule_listing_group(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def seller_contract_cancellations(
        self,
        input: SellerContractCancellationsInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> SellerContractCancellations:
        return await self._run(
            lambda headers: self._client.seller_contract_cancellations(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def seller_order_inquiries(
        self,
        input: SellerOrderInquiriesInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> SellerOrderInquiries:
        return await self._run(
            lambda headers: self._client.seller_order_inquiries(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def seller_order_returns(
        self,
        input: SellerOrderReturnsInput,
        scenario: ExchangeAmountScenario,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> SellerOrderReturns:
        return await self._run(
            lambda headers: self._client.seller_order_returns(
                input,
                scenario,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def seller_return_preference(
        self,
        input: SellerReturnPreferenceInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> SellerReturnPreference:
        return await self._run(
            lambda headers: self._client.seller_return_preference(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def send_order_inquiry_message(
        self,
        input: SendOrderInquiryMessageInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> SendOrderInquiryMessage:
        return await self._run(
            lambda headers: self._client.send_order_inquiry_message(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def send_return_message(
        self,
        input: SendReturnMessageInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> SendReturnMessage:
        return await self._run(
            lambda headers: self._client.send_return_message(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def submit_order_inquiry_referral(
        self,
        input: SubmitOrderInquiryReferralInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> SubmitOrderInquiryReferral:
        return await self._run(
            lambda headers: self._client.submit_order_inquiry_referral(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def submit_return_referral(
        self,
        input: SubmitReturnReferralInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> SubmitReturnReferral:
        return await self._run(
            lambda headers: self._client.submit_return_referral(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def update_seller_return_response_rule_condition(
        self,
        input: UpdateSellerReturnResponseRuleConditionInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> UpdateSellerReturnResponseRuleCondition:
        return await self._run(
            lambda headers: self._client.update_seller_return_response_rule_condition(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def update_seller_return_response_rules_priorities(
        self,
        input: UpdateSellerReturnResponseRulesPrioritiesInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> UpdateSellerReturnResponseRulesPriorities:
        return await self._run(
            lambda headers: self._client.update_seller_return_response_rules_priorities(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def update_seller_return_rule_status(
        self,
        input: UpdateSellerReturnRuleStatusInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> UpdateSellerReturnRuleStatus:
        return await self._run(
            lambda headers: self._client.update_seller_return_rule_status(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def update_seller_return_to_address_rule_condition(
        self,
        input: UpdateSellerReturnToAddressRuleConditionInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> UpdateSellerReturnToAddressRuleCondition:
        return await self._run(
            lambda headers: self._client.update_seller_return_to_address_rule_condition(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def update_seller_return_to_address_rules_priorities(
        self,
        input: UpdateSellerReturnToAddressRulesPrioritiesInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> UpdateSellerReturnToAddressRulesPriorities:
        return await self._run(
            lambda headers: self._client.update_seller_return_to_address_rules_priorities(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def update_seller_rma_preference(
        self,
        input: UpdateSellerRmaPreferenceInput,
        access_token: Optional[str] = None,
        request_options: Optional[RequestOptions] = None,
    ) -> UpdateSellerRmaPreference:
        return await self._run(
            lambda headers: self._client.update_seller_rma_preference(
                input,
                headers=headers,
            ),
            access_token=access_token,
            request_options=request_options,
        )

    async def execute_raw_unsafe(
        self,
        query: str,
        variables: dict[str, JSONValue] | None = None,
        access_token: str | None = None,
        request_options: RequestOptions | None = None,
    ) -> JSONValue:
        """Execute an arbitrary GraphQL query or mutation (escape hatch).

        WARNING — GraphQL injection risk. Never interpolate user-supplied input
        directly into the query string. Always pass dynamic values via
        variables so the server handles escaping. This method is
        intentionally unsafe and untyped; prefer the generated operations when
        they cover the query.
        """
        return await self._dynamic.execute(query, variables, access_token, request_options)

    async def aclose(self) -> None:
        if self._owns_http_client:
            await self._client.http_client.aclose()

