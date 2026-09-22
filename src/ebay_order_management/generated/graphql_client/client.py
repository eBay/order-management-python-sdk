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

from typing import Any

from .add_listings_to_return_rule_listing_group import (
    AddListingsToReturnRuleListingGroup,
)
from .append_seller_return_response_rule import AppendSellerReturnResponseRule
from .append_seller_return_to_address_rule import AppendSellerReturnToAddressRule
from .approve_contract_cancellation import ApproveContractCancellation
from .approve_return import ApproveReturn
from .async_base_client import AsyncBaseClient
from .attach_return_shipment_label import AttachReturnShipmentLabel
from .bulk_update_item_commitment_tags import BulkUpdateItemCommitmentTags
from .bulk_update_order_tags import BulkUpdateOrderTags
from .bulk_update_purchase_quotes import BulkUpdatePurchaseQuotes
from .commit_to_purchase import CommitToPurchase
from .contract_cancellation import ContractCancellation
from .create_in_store_return import CreateInStoreReturn
from .create_item_commitment_cancellation import CreateItemCommitmentCancellation
from .create_order_cancellation import CreateOrderCancellation
from .create_purchase_quote import CreatePurchaseQuote
from .create_purchase_quote_cancellation import CreatePurchaseQuoteCancellation
from .create_return_rule_listing_group import CreateReturnRuleListingGroup
from .decline_contract_cancellation import DeclineContractCancellation
from .decline_return import DeclineReturn
from .delete_return_rule_listing_group import DeleteReturnRuleListingGroup
from .delete_seller_return_rule import DeleteSellerReturnRule
from .enums import ExchangeAmountScenario
from .input_types import (
    AddListingsToReturnRuleListingGroupInput,
    AppendSellerReturnResponseRuleInput,
    AppendSellerReturnToAddressRuleInput,
    ApproveContractCancellationInput,
    ApproveReturnInput,
    AttachReturnShipmentLabelInput,
    BulkUpdateItemCommitmentTagsInput,
    BulkUpdateOrderTagsInput,
    BulkUpdatePurchaseQuotesInput,
    CommitToPurchaseInput,
    ContractCancellationInput,
    CreateInStoreReturnInput,
    CreateItemCommitmentCancellationInput,
    CreateOrderCancellationInput,
    CreatePurchaseQuoteCancellationInput,
    CreatePurchaseQuoteInput,
    CreateReturnRuleListingGroupInput,
    DeclineContractCancellationInput,
    DeclineReturnInput,
    DeleteReturnRuleListingGroupInput,
    DeleteSellerReturnRuleInput,
    ItemCommitmentsByIdsInput,
    ItemCommitmentsInput,
    MarkItemCommitmentsPaidInput,
    MarkOrdersPaidInput,
    OrderInquiryInput,
    OrderLineItemsByIdsInput,
    OrderReturnInput,
    OrdersByIdsInput,
    OrdersInput,
    ProcessOrderInquiryRefundInput,
    ProcessReturnRefundInput,
    ProposeKeepItemWithPartialRefundInput,
    ProvideRmaNumberInput,
    ProvideShipmentInfoForItemNotReceivedInquiryInput,
    PurchaseQuoteLineItemsByIdsInput,
    PurchaseQuotesByIdsInput,
    PurchaseQuotesInput,
    RecordReturnLabelSentOfflineInput,
    RecordReturnReceivedInput,
    RequestPurchaseQuoteInput,
    ReturnRuleListingGroupInput,
    SellerContractCancellationsInput,
    SellerOrderInquiriesInput,
    SellerOrderReturnsInput,
    SellerReturnPreferenceInput,
    SendOrderInquiryMessageInput,
    SendReturnMessageInput,
    SubmitOrderInquiryReferralInput,
    SubmitReturnReferralInput,
    UpdateSellerReturnResponseRuleConditionInput,
    UpdateSellerReturnResponseRulesPrioritiesInput,
    UpdateSellerReturnRuleStatusInput,
    UpdateSellerReturnToAddressRuleConditionInput,
    UpdateSellerReturnToAddressRulesPrioritiesInput,
    UpdateSellerRmaPreferenceInput,
)
from .item_commitments import ItemCommitments
from .item_commitments_by_ids import ItemCommitmentsByIds
from .mark_item_commitments_paid import MarkItemCommitmentsPaid
from .mark_orders_paid import MarkOrdersPaid
from .order_inquiry import OrderInquiry
from .order_line_items_by_ids import OrderLineItemsByIds
from .order_return import OrderReturn
from .orders import Orders
from .orders_by_ids import OrdersByIds
from .process_order_inquiry_refund import ProcessOrderInquiryRefund
from .process_return_refund import ProcessReturnRefund
from .propose_keep_item_with_partial_refund import ProposeKeepItemWithPartialRefund
from .provide_rma_number import ProvideRmaNumber
from .provide_shipment_info_for_item_not_received_inquiry import (
    ProvideShipmentInfoForItemNotReceivedInquiry,
)
from .purchase_quote_line_items_by_ids import PurchaseQuoteLineItemsByIds
from .purchase_quotes import PurchaseQuotes
from .purchase_quotes_by_ids import PurchaseQuotesByIds
from .record_return_label_sent_offline import RecordReturnLabelSentOffline
from .record_return_received import RecordReturnReceived
from .request_purchase_quote import RequestPurchaseQuote
from .return_rule_listing_group import ReturnRuleListingGroup
from .seller_contract_cancellations import SellerContractCancellations
from .seller_order_inquiries import SellerOrderInquiries
from .seller_order_returns import SellerOrderReturns
from .seller_return_preference import SellerReturnPreference
from .send_order_inquiry_message import SendOrderInquiryMessage
from .send_return_message import SendReturnMessage
from .submit_order_inquiry_referral import SubmitOrderInquiryReferral
from .submit_return_referral import SubmitReturnReferral
from .update_seller_return_response_rule_condition import (
    UpdateSellerReturnResponseRuleCondition,
)
from .update_seller_return_response_rules_priorities import (
    UpdateSellerReturnResponseRulesPriorities,
)
from .update_seller_return_rule_status import UpdateSellerReturnRuleStatus
from .update_seller_return_to_address_rule_condition import (
    UpdateSellerReturnToAddressRuleCondition,
)
from .update_seller_return_to_address_rules_priorities import (
    UpdateSellerReturnToAddressRulesPriorities,
)
from .update_seller_rma_preference import UpdateSellerRmaPreference


def gql(q: str) -> str:
    return q


class OrderManagementGraphQLGeneratedClient(AsyncBaseClient):
    async def add_listings_to_return_rule_listing_group(
        self, input: AddListingsToReturnRuleListingGroupInput, **kwargs: Any
    ) -> AddListingsToReturnRuleListingGroup:
        query = gql("""
            mutation AddListingsToReturnRuleListingGroup($input: AddListingsToReturnRuleListingGroupInput!) {
              addListingsToReturnRuleListingGroup(input: $input) {
                __typename
                ... on ReturnRuleFeatureNotEnabledError {
                  errorCode
                  errorMessage
                }
                ... on ReturnRuleListingGroup {
                  listings {
                    listingId
                  }
                  groupName
                  pagination {
                    previousCursor
                    nextCursor
                  }
                  returnRuleListingGroupId
                }
                ... on ReturnRuleListingGroupDuplicateListingError {
                  duplicateListingIds
                  errorCode
                  errorMessage
                }
                ... on ReturnRuleListingGroupMaxSizeExceededError {
                  errorCode
                  errorMessage
                  groupListingLimit
                }
                ... on ReturnRuleListingGroupNotFoundError {
                  errorCode
                  errorMessage
                  returnRuleListingGroupId
                }
                ... on ReturnRuleListingIdsPerRequestLimitExceededError {
                  errorCode
                  errorMessage
                  perRequestLimit
                  requestedCount
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="AddListingsToReturnRuleListingGroup",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return AddListingsToReturnRuleListingGroup.model_validate(data)

    async def append_seller_return_response_rule(
        self, input: AppendSellerReturnResponseRuleInput, **kwargs: Any
    ) -> AppendSellerReturnResponseRule:
        query = gql("""
            mutation AppendSellerReturnResponseRule($input: AppendSellerReturnResponseRuleInput!) {
              appendSellerReturnResponseRule(input: $input) {
                __typename
                ... on ReturnResponseRule {
                  ruleId
                  name
                  priority
                  status {
                    __typename
                    code
                    displayText
                  }
                  responseStrategy {
                    __typename
                    code
                    displayText
                  }
                  conditionSet {
                    operator
                    conditions {
                      __typename
                      ... on ReturnRefundRangeCondition {
                        minRefundAmount {
                          currency
                          value
                        }
                        maxRefundAmount {
                          currency
                          value
                        }
                      }
                      ... on ReturnReasonCondition {
                        returnReasonList {
                          __typename
                          code
                          displayText
                        }
                      }
                      ... on ReturnShipmentOriginCountryCondition {
                        returnShipmentOriginCountries
                      }
                      ... on ReturnItemCategoryCondition {
                        categories {
                          categoryId
                        }
                      }
                      ... on ReturnItemLocationCountryCondition {
                        itemLocationCountries
                      }
                      ... on ReturnListingGroupCondition {
                        returnRuleListingGroupId
                      }
                    }
                  }
                }
                ... on ReturnRuleLimitExceededError {
                  errorCode
                  errorMessage
                  maxAllowed
                }
                ... on ReturnRuleInvalidConditionsError {
                  errorCode
                  errorMessage
                  ruleConditionViolation {
                    __typename
                    code
                    displayMessage
                  }
                }
                ... on ReturnRuleNameError {
                  errorCode
                  errorMessage
                  containsInvalidCharacters
                  duplicateRuleName
                  nameConstraint {
                    characterLimit {
                      minLength
                      maxLength
                    }
                    allowedPattern
                  }
                }
                ... on ReturnRuleFeatureNotEnabledError {
                  errorMessage
                  errorCode
                }
                ... on ReturnRuleMissingConditionError {
                  errorCode
                  errorMessage
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="AppendSellerReturnResponseRule",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return AppendSellerReturnResponseRule.model_validate(data)

    async def append_seller_return_to_address_rule(
        self, input: AppendSellerReturnToAddressRuleInput, **kwargs: Any
    ) -> AppendSellerReturnToAddressRule:
        query = gql("""
            mutation AppendSellerReturnToAddressRule($input: AppendSellerReturnToAddressRuleInput!) {
              appendSellerReturnToAddressRule(input: $input) {
                __typename
                ... on ReturnRuleFeatureNotEnabledError {
                  errorCode
                  errorMessage
                }
                ... on ReturnRuleInvalidConditionsError {
                  errorCode
                  errorMessage
                  ruleConditionViolation {
                    __typename
                    code
                    displayMessage
                  }
                }
                ... on ReturnRuleLimitExceededError {
                  errorCode
                  errorMessage
                  maxAllowed
                }
                ... on ReturnRuleMissingConditionError {
                  errorCode
                  errorMessage
                }
                ... on ReturnRuleNameError {
                  containsInvalidCharacters
                  duplicateRuleName
                  errorCode
                  errorMessage
                  nameConstraint {
                    allowedPattern
                    characterLimit {
                      maxLength
                      minLength
                    }
                  }
                }
                ... on ReturnToAddressRequiredError {
                  errorCode
                  addressRoutingStrategy {
                    __typename
                    displayText
                    code
                  }
                  errorMessage
                }
                ... on ReturnToAddressRule {
                  addressRoutingStrategy {
                    __typename
                    code
                    displayText
                  }
                  conditionSet {
                    conditions {
                      __typename
                      ... on ReturnItemCategoryCondition {
                        categories {
                          id
                        }
                      }
                      ... on ReturnItemLocationCountryCondition {
                        itemLocationCountries
                      }
                      ... on ReturnListingGroupCondition {
                        returnRuleListingGroupId
                      }
                      ... on ReturnReasonCondition {
                        returnReasonList {
                          __typename
                          code
                          displayText
                        }
                      }
                      ... on ReturnRefundRangeCondition {
                        maxRefundAmount {
                          currency
                          value
                        }
                        minRefundAmount {
                          currency
                          value
                        }
                      }
                      ... on ReturnShipmentOriginCountryCondition {
                        returnShipmentOriginCountries
                      }
                    }
                    operator
                  }
                  name
                  priority
                  ruleId
                  status {
                    __typename
                    code
                    displayText
                  }
                }
                ... on ReturnToAddressValidationError {
                  errorCode
                  errorMessage
                  invalidAddressId
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="AppendSellerReturnToAddressRule",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return AppendSellerReturnToAddressRule.model_validate(data)

    async def approve_contract_cancellation(
        self, input: ApproveContractCancellationInput, **kwargs: Any
    ) -> ApproveContractCancellation:
        query = gql("""
            mutation ApproveContractCancellation($input: ApproveContractCancellationInput!) {
              approveContractCancellation(input: $input) {
                __typename
                ... on ApproveContractCancellationSuccess {
                  contractCancellation {
                    __typename
                    cancellationId
                    status {
                      __typename
                      code
                      displayText
                    }
                    closedAt
                    requestedAt
                    reason {
                      __typename
                      code
                      displayText
                    }
                    refunds {
                      refundId
                    }
                    requester
                    requesterNote
                  }
                }
                ... on ContractCancellationActionNotPermittedError {
                  errorCode
                  errorMessage
                  availableActions {
                    __typename
                    code
                    displayText
                  }
                }
                ... on ContractCancellationNotFoundError {
                  errorCode
                  errorMessage
                  requestedContractCancellationId
                }
                ... on RefundAuthorizationFailedError {
                  errorCode
                  errorMessage
                }
                ... on RefundBlockedByPaymentDisputeError {
                  errorCode
                  errorMessage
                }
                ... on RefundInstrumentDeclinedError {
                  errorCode
                  errorMessage
                }
                ... on RefundInstrumentInsufficientFundsError {
                  errorCode
                  errorMessage
                }
                ... on RefundInstrumentInvalidError {
                  errorCode
                  errorMessage
                }
                ... on RefundProcessingError {
                  errorCode
                  errorMessage
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="ApproveContractCancellation",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return ApproveContractCancellation.model_validate(data)

    async def approve_return(
        self, input: ApproveReturnInput, **kwargs: Any
    ) -> ApproveReturn:
        query = gql("""
            mutation ApproveReturn($input: ApproveReturnInput!) {
              approveReturn(input: $input) {
                __typename
                ... on OrderReturn {
                  returnId
                  status {
                    __typename
                    code
                    displayText
                    ... on ReturnRequested {
                      code
                      displayText
                    }
                    ... on ReturnOpen {
                      code
                      displayText
                    }
                    ... on ReturnDeclined {
                      code
                      displayText
                    }
                    ... on ReturnCancelled {
                      code
                      displayText
                    }
                    ... on ReturnClosed {
                      code
                      displayText
                    }
                  }
                }
                ... on ReturnNotFoundError {
                  errorCode
                  errorMessage
                  requestedReturnId
                }
                ... on ReturnActionNotPermittedError {
                  errorCode
                  errorMessage
                  availableActions {
                    __typename
                    code
                    displayText
                    ... on SendMessageReturnAction {
                      code
                      displayText
                    }
                    ... on ApproveReturnAction {
                      code
                      displayText
                    }
                    ... on DeclineReturnAction {
                      code
                      displayText
                    }
                    ... on ProcessReturnRefundAction {
                      code
                      displayText
                    }
                    ... on NegotiateOnReturnAction {
                      code
                      displayText
                    }
                    ... on ProvideShipmentInfoReturnAction {
                      code
                      displayText
                    }
                    ... on ProvideRmaNumberReturnAction {
                      code
                      displayText
                    }
                    ... on RecordReturnReceivedAction {
                      code
                      displayText
                    }
                    ... on ReturnReferralAction {
                      code
                      displayText
                      referralReasons {
                        __typename
                        ... on UnresponsiveTradingPartner {
                          code
                          displayText
                        }
                        ... on UnableToReachAgreement {
                          code
                          displayText
                        }
                        ... on RefundNotReceived {
                          code
                          displayText
                        }
                        ... on NoRefundForReturnShipping {
                          code
                          displayText
                        }
                        ... on ReturnedWrongItem {
                          code
                          displayText
                        }
                        ... on ReturnNotReceived {
                          code
                          displayText
                        }
                        ... on ReceivedEmptyBox {
                          code
                          displayText
                        }
                        ... on DamagedItemReturned {
                          code
                          displayText
                        }
                        ... on OtherReferralReason {
                          code
                          displayText
                        }
                      }
                    }
                  }
                }
                ... on ApproveReturnInputValidationError {
                  errorCode
                  errorMessage
                  violations {
                    __typename
                    code
                    displayMessage
                  }
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query, operation_name="ApproveReturn", variables=variables, **kwargs
        )
        data = self.get_data(response)
        return ApproveReturn.model_validate(data)

    async def attach_return_shipment_label(
        self, input: AttachReturnShipmentLabelInput, **kwargs: Any
    ) -> AttachReturnShipmentLabel:
        query = gql("""
            mutation AttachReturnShipmentLabel($input: AttachReturnShipmentLabelInput!) {
              attachReturnShipmentLabel(input: $input) {
                __typename
                ... on OrderReturn {
                  returnId
                  status {
                    __typename
                    code
                    displayText
                    ... on ReturnRequested {
                      code
                      displayText
                    }
                    ... on ReturnOpen {
                      code
                      displayText
                    }
                    ... on ReturnDeclined {
                      code
                      displayText
                    }
                    ... on ReturnCancelled {
                      code
                      displayText
                    }
                    ... on ReturnClosed {
                      code
                      displayText
                    }
                  }
                }
                ... on ReturnNotFoundError {
                  errorCode
                  errorMessage
                  requestedReturnId
                }
                ... on ReturnActionNotPermittedError {
                  errorCode
                  errorMessage
                  availableActions {
                    __typename
                    code
                    displayText
                  }
                }
                ... on ReturnShipmentLabelNotFoundError {
                  errorCode
                  errorMessage
                  requestedDocumentId
                }
                ... on MultipleReturnLabelsNotSupportedError {
                  errorCode
                  errorMessage
                }
                ... on ReturnShippingLabelRequiredError {
                  errorCode
                  errorMessage
                }
                ... on AttachReturnShipmentLabelInputValidationError {
                  errorCode
                  errorMessage
                  violations {
                    __typename
                    code
                    displayMessage
                    ... on ReturnTrackingNumberViolation {
                      code
                      displayMessage
                      containsInvalidCharacters
                      exceededLength
                      duplicateTrackingNumber
                      constraint {
                        characterLimit {
                          minLength
                          maxLength
                        }
                      }
                    }
                    ... on ReturnShippingCarrierNameViolation {
                      code
                      displayMessage
                      containsInvalidCharacters
                      exceededLength
                      constraint {
                        characterLimit {
                          minLength
                          maxLength
                        }
                      }
                    }
                  }
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="AttachReturnShipmentLabel",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return AttachReturnShipmentLabel.model_validate(data)

    async def bulk_update_item_commitment_tags(
        self, input: BulkUpdateItemCommitmentTagsInput, **kwargs: Any
    ) -> BulkUpdateItemCommitmentTags:
        query = gql("""
            mutation BulkUpdateItemCommitmentTags($input: BulkUpdateItemCommitmentTagsInput!) {
              bulkUpdateItemCommitmentTags(input: $input) {
                __typename
                ... on BulkUpdateItemCommitmentTagsSuccess {
                  updatedItemCommitments {
                    itemCommitmentId
                  }
                }
                ... on BulkUpdateItemCommitmentTagsPartialFailure {
                  errorCode
                  errorMessage
                  updatedItemCommitments {
                    itemCommitmentId
                  }
                  failures {
                    inputItemCommitmentId
                    errorCode
                    displayMessage
                    retryable
                  }
                }
                ... on BulkUpdateItemCommitmentTagsCompleteFailure {
                  errorCode
                  errorMessage
                  failures {
                    inputItemCommitmentId
                    errorCode
                    displayMessage
                    retryable
                  }
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="BulkUpdateItemCommitmentTags",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return BulkUpdateItemCommitmentTags.model_validate(data)

    async def bulk_update_order_tags(
        self, input: BulkUpdateOrderTagsInput, **kwargs: Any
    ) -> BulkUpdateOrderTags:
        query = gql("""
            mutation BulkUpdateOrderTags($input: BulkUpdateOrderTagsInput!) {
              bulkUpdateOrderTags(input: $input) {
                __typename
                ... on BulkUpdateOrderTagsCompleteFailure {
                  errorCode
                  errorMessage
                  failures {
                    displayMessage
                    errorCode
                    inputOrderId
                    retryable
                  }
                }
                ... on BulkUpdateOrderTagsPartialFailure {
                  errorCode
                  errorMessage
                  failures {
                    displayMessage
                    errorCode
                    inputOrderId
                    retryable
                  }
                  updatedOrders {
                    orderId
                    orderTags {
                      tags
                      sellerAcknowledged
                    }
                  }
                }
                ... on BulkUpdateOrderTagsSuccess {
                  updatedOrders {
                    orderId
                    orderTags {
                      sellerAcknowledged
                      tags
                    }
                  }
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="BulkUpdateOrderTags",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return BulkUpdateOrderTags.model_validate(data)

    async def bulk_update_purchase_quotes(
        self, input: BulkUpdatePurchaseQuotesInput, **kwargs: Any
    ) -> BulkUpdatePurchaseQuotes:
        query = gql("""
            mutation BulkUpdatePurchaseQuotes($input: BulkUpdatePurchaseQuotesInput!) {
              bulkUpdatePurchaseQuotes(input: $input) {
                __typename
                ... on BulkUpdatePurchaseQuotesSuccess {
                  updatedPurchaseQuotes {
                    purchaseQuoteId
                  }
                }
                ... on BulkUpdatePurchaseQuotesPartialFailure {
                  errorCode
                  errorMessage
                  updatedPurchaseQuotes {
                    purchaseQuoteId
                  }
                  failures {
                    inputPurchaseQuoteId
                    errorCode
                    displayMessage
                    retryable
                  }
                }
                ... on BulkUpdatePurchaseQuotesCompleteFailure {
                  errorCode
                  errorMessage
                  failures {
                    inputPurchaseQuoteId
                    errorCode
                    displayMessage
                    retryable
                  }
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="BulkUpdatePurchaseQuotes",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return BulkUpdatePurchaseQuotes.model_validate(data)

    async def commit_to_purchase(
        self, input: CommitToPurchaseInput, **kwargs: Any
    ) -> CommitToPurchase:
        query = gql("""
            mutation CommitToPurchase($input: CommitToPurchaseInput!) {
              commitToPurchase(input: $input) {
                __typename
                ... on CommitToPurchaseBusinessRulesViolated {
                  errorCode
                  errorMessage
                  violations {
                    __typename
                    ruleDescription
                  }
                }
                ... on CommitToPurchaseSuccess {
                  commitment {
                    itemCommitmentId
                  }
                }
                ... on ReferenceArgumentsNotFound {
                  argumentNames
                  errorCode
                  errorMessage
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="CommitToPurchase",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return CommitToPurchase.model_validate(data)

    async def contract_cancellation(
        self, input: ContractCancellationInput, **kwargs: Any
    ) -> ContractCancellation:
        query = gql("""
            query ContractCancellation($input: ContractCancellationInput!) {
              contractCancellation(input: $input) {
                __typename
                ... on ContractCancellationNotFoundError {
                  errorCode
                  errorMessage
                  requestedContractCancellationId
                }
                ... on ContractCancellationSuccess {
                  contractCancellation {
                    __typename
                    cancellationId
                    closedAt
                    reason {
                      __typename
                      code
                      displayText
                    }
                    refunds {
                      refundId
                    }
                    requestedAt
                    requester
                    requesterNote
                    status {
                      __typename
                      code
                      displayText
                    }
                  }
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="ContractCancellation",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return ContractCancellation.model_validate(data)

    async def create_in_store_return(
        self, input: CreateInStoreReturnInput, **kwargs: Any
    ) -> CreateInStoreReturn:
        query = gql("""
            mutation CreateInStoreReturn($input: CreateInStoreReturnInput!) {
              createInStoreReturn(input: $input) {
                __typename
                ... on OrderReturn {
                  returnId
                  status {
                    __typename
                    code
                    displayText
                    ... on ReturnRequested {
                      code
                      displayText
                    }
                    ... on ReturnOpen {
                      code
                      displayText
                    }
                    ... on ReturnDeclined {
                      code
                      displayText
                    }
                    ... on ReturnCancelled {
                      code
                      displayText
                    }
                    ... on ReturnClosed {
                      code
                      displayText
                    }
                  }
                  closedAt
                  requester
                  requestedAt
                  sellerAvailableActions {
                    respondByAction {
                      respondAction {
                        __typename
                        code
                        displayText
                      }
                      responseDueAt
                    }
                    secondaryActions {
                      __typename
                      code
                      displayText
                    }
                  }
                  refunds {
                    refundId
                  }
                  cases {
                    caseId
                    status {
                      __typename
                      code
                      displayText
                    }
                    reason {
                      __typename
                      displayText
                      code
                    }
                    latestDecision {
                      decidedAt
                      decisionId
                      inFavorOf
                      note
                      outcomes {
                        __typename
                        code
                        displayText
                      }
                      reviewRequest {
                        reason {
                          __typename
                          code
                          displayText
                        }
                        requestedAt
                        requester
                        requesterNote
                      }
                    }
                    initiator
                  }
                }
                ... on ReturnCreationNotAllowedError {
                  errorCode
                  errorMessage
                  returnIneligibilityReasons {
                    __typename
                    code
                    displayMessage
                    orderLineItem {
                      orderLineItemId
                      buyerNotes
                      createdAt
                      updatedAt
                    }
                    ... on ReturnIneligibleReturnNotAccepted {
                      code
                      displayMessage
                      orderLineItem {
                        orderLineItemId
                      }
                    }
                    ... on ReturnIneligibleQuantityExceeded {
                      code
                      displayMessage
                      orderLineItem {
                        orderLineItemId
                      }
                      requestedQuantity
                      returnableQuantity
                    }
                    ... on ReturnIneligibleReasonNotAllowed {
                      code
                      displayMessage
                      orderLineItem {
                        orderLineItemId
                      }
                      allowedReasons {
                        __typename
                        code
                        displayText
                      }
                    }
                    ... on ReturnIneligibleInquiryExists {
                      code
                      displayMessage
                      orderLineItem {
                        orderLineItemId
                      }
                    }
                    ... on ReturnIneligibleReturnExists {
                      code
                      displayMessage
                      orderLineItem {
                        orderLineItemId
                      }
                    }
                    ... on ReturnIneligibleTooEarly {
                      code
                      displayMessage
                      orderLineItem {
                        orderLineItemId
                      }
                    }
                    ... on ReturnIneligibleReturnWindowElapsed {
                      code
                      displayMessage
                      orderLineItem {
                        orderLineItemId
                      }
                    }
                    ... on ReturnIneligibleRefundIssued {
                      code
                      displayMessage
                      orderLineItem {
                        orderLineItemId
                      }
                    }
                    ... on ReturnIneligiblePaymentDisputeExists {
                      code
                      displayMessage
                      orderLineItem {
                        orderLineItemId
                      }
                    }
                    ... on ReturnIneligibleInStoreReturnNotSupported {
                      code
                      displayMessage
                      orderLineItem {
                        orderLineItemId
                      }
                    }
                    ... on ReturnIneligibleCancellationExists {
                      code
                      displayMessage
                      orderLineItem {
                        orderLineItemId
                      }
                    }
                  }
                }
                ... on OrderLineItemNotFoundError {
                  errorCode
                  errorMessage
                  requestedLineItemIds
                }
                ... on CreateInStoreReturnInputValidationError {
                  errorCode
                  errorMessage
                  violations {
                    __typename
                    code
                    displayMessage
                  }
                }
                ... on MultipleLineItemReturnNotSupportedError {
                  errorCode
                  maxAllowed
                }
                ... on ReturnRequestLineItemRequiredError {
                  errorCode
                  errorMessage
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="CreateInStoreReturn",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return CreateInStoreReturn.model_validate(data)

    async def create_item_commitment_cancellation(
        self, input: CreateItemCommitmentCancellationInput, **kwargs: Any
    ) -> CreateItemCommitmentCancellation:
        query = gql("""
            mutation CreateItemCommitmentCancellation($input: CreateItemCommitmentCancellationInput!) {
              createItemCommitmentCancellation(input: $input) {
                __typename
                ... on CreateItemCommitmentCancellationSuccess {
                  itemCommitmentCancellation {
                    cancellationId
                    status {
                      __typename
                      code
                      displayText
                    }
                    closedAt
                  }
                }
                ... on ItemCommitmentCancellationEligibilityError {
                  errorCode
                  errorMessage
                  ineligibilityReasons {
                    __typename
                    code
                    displayMessage
                    itemCommitmentId
                    ... on ItemCommitmentCancellationReasonNotAllowed {
                      availableReasons {
                        __typename
                        code
                        displayText
                      }
                    }
                  }
                }
                ... on ItemCommitmentNotFoundError {
                  errorCode
                  errorMessage
                  itemCommitmentId
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="CreateItemCommitmentCancellation",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return CreateItemCommitmentCancellation.model_validate(data)

    async def create_order_cancellation(
        self, input: CreateOrderCancellationInput, **kwargs: Any
    ) -> CreateOrderCancellation:
        query = gql("""
            mutation CreateOrderCancellation($input: CreateOrderCancellationInput!) {
              createOrderCancellation(input: $input) {
                __typename
                ... on CreateOrderCancellationSuccess {
                  orderCancellation {
                    cancellationId
                    status {
                      __typename
                      code
                      displayText
                    }
                  }
                }
                ... on OrderCancellationEligibilityError {
                  errorCode
                  errorMessage
                  ineligibilityReasons {
                    __typename
                    code
                    displayMessage
                    orderId
                    ... on OrderCancellationReasonNotAllowed {
                      availableReasons {
                        __typename
                        code
                        displayText
                      }
                    }
                  }
                }
                ... on OrderLineItemCancellationEligibilityError {
                  errorCode
                  errorMessage
                  ineligibilityReasons {
                    __typename
                    code
                    displayMessage
                    orderLineItemIds
                  }
                }
                ... on OrderNotFoundError {
                  errorCode
                  errorMessage
                  orderId
                }
                ... on RefundAuthorizationFailedError {
                  errorCode
                  errorMessage
                }
                ... on RefundBlockedByPaymentDisputeError {
                  errorCode
                  errorMessage
                }
                ... on RefundInstrumentDeclinedError {
                  errorCode
                  errorMessage
                }
                ... on RefundInstrumentInsufficientFundsError {
                  errorCode
                  errorMessage
                }
                ... on RefundInstrumentInvalidError {
                  errorCode
                  errorMessage
                }
                ... on RefundProcessingError {
                  errorCode
                  errorMessage
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="CreateOrderCancellation",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return CreateOrderCancellation.model_validate(data)

    async def create_purchase_quote(
        self, input: CreatePurchaseQuoteInput, **kwargs: Any
    ) -> CreatePurchaseQuote:
        query = gql("""
            mutation CreatePurchaseQuote($input: CreatePurchaseQuoteInput!) {
              createPurchaseQuote(input: $input) {
                __typename
                ... on CreatePurchaseQuoteSuccess {
                  purchaseQuote {
                    purchaseQuoteId
                  }
                }
                ... on CreatePurchaseQuoteBusinessError {
                  errorCode
                  errorMessage
                  retryable
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="CreatePurchaseQuote",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return CreatePurchaseQuote.model_validate(data)

    async def create_purchase_quote_cancellation(
        self, input: CreatePurchaseQuoteCancellationInput, **kwargs: Any
    ) -> CreatePurchaseQuoteCancellation:
        query = gql("""
            mutation CreatePurchaseQuoteCancellation($input: CreatePurchaseQuoteCancellationInput!) {
              createPurchaseQuoteCancellation(input: $input) {
                __typename
                ... on CreatePurchaseQuoteCancellationSuccess {
                  purchaseQuoteCancellation {
                    cancellationId
                    status {
                      __typename
                      code
                      displayText
                    }
                  }
                }
                ... on PurchaseQuoteCancellationEligibilityError {
                  errorCode
                  errorMessage
                  ineligibilityReasons {
                    __typename
                    code
                    displayMessage
                    purchaseQuoteId
                    ... on PurchaseQuoteCancellationReasonNotAllowed {
                      availableReasons {
                        __typename
                        code
                        displayText
                      }
                    }
                  }
                }
                ... on PurchaseQuoteNotFoundError {
                  errorCode
                  errorMessage
                  purchaseQuoteId
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="CreatePurchaseQuoteCancellation",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return CreatePurchaseQuoteCancellation.model_validate(data)

    async def create_return_rule_listing_group(
        self, input: CreateReturnRuleListingGroupInput, **kwargs: Any
    ) -> CreateReturnRuleListingGroup:
        query = gql("""
            mutation CreateReturnRuleListingGroup($input: CreateReturnRuleListingGroupInput!) {
              createReturnRuleListingGroup(input: $input) {
                __typename
                ... on ReturnRuleListingGroup {
                  returnRuleListingGroupId
                  groupName
                  listings {
                    listingId
                  }
                  pagination {
                    nextCursor
                    previousCursor
                  }
                }
                ... on ReturnRuleListingGroupInvalidNameError {
                  errorCode
                  errorMessage
                  containsInvalidCharacters
                  duplicateGroupName
                  nameConstraint {
                    characterLimit {
                      minLength
                      maxLength
                    }
                    allowedPattern
                  }
                }
                ... on ReturnRuleListingGroupDuplicateListingError {
                  errorCode
                  errorMessage
                  duplicateListingIds
                }
                ... on ReturnRuleListingGroupQuotaExceededError {
                  errorCode
                  errorMessage
                  maxAllowedLists
                }
                ... on ReturnRuleFeatureNotEnabledError {
                  errorMessage
                  errorCode
                }
                ... on ReturnRuleListingGroupMaxSizeExceededError {
                  errorCode
                  groupListingLimit
                  errorMessage
                }
                ... on ReturnRuleListingIdsPerRequestLimitExceededError {
                  errorCode
                  errorMessage
                  perRequestLimit
                  requestedCount
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="CreateReturnRuleListingGroup",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return CreateReturnRuleListingGroup.model_validate(data)

    async def decline_contract_cancellation(
        self, input: DeclineContractCancellationInput, **kwargs: Any
    ) -> DeclineContractCancellation:
        query = gql("""
            mutation DeclineContractCancellation($input: DeclineContractCancellationInput!) {
              declineContractCancellation(input: $input) {
                __typename
                ... on DeclineContractCancellationSuccess {
                  contractCancellation {
                    __typename
                    cancellationId
                    status {
                      __typename
                      code
                      displayText
                    }
                    closedAt
                    reason {
                      __typename
                      code
                      displayText
                    }
                    refunds {
                      refundId
                    }
                    requestedAt
                    requester
                    requesterNote
                  }
                }
                ... on ContractCancellationActionNotPermittedError {
                  errorCode
                  errorMessage
                  availableActions {
                    __typename
                    code
                    displayText
                  }
                }
                ... on ContractCancellationNotFoundError {
                  errorCode
                  errorMessage
                  requestedContractCancellationId
                }
                ... on DeclineCancellationInputValidationError {
                  errorCode
                  errorMessage
                  violations {
                    __typename
                    code
                    displayMessage
                    ... on CancellationTrackingNumberViolation {
                      constraint {
                        characterLimit {
                          minLength
                          maxLength
                        }
                      }
                      exceededLength
                      containsInvalidCharacters
                    }
                    ... on CancellationShippingCarrierCodeViolation {
                      constraint {
                        characterLimit {
                          minLength
                          maxLength
                        }
                      }
                      exceededLength
                      containsInvalidCharacters
                    }
                    ... on CancellationShippedDateViolation {
                      constraint {
                        fromDate
                        toDate
                      }
                    }
                  }
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="DeclineContractCancellation",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return DeclineContractCancellation.model_validate(data)

    async def decline_return(
        self, input: DeclineReturnInput, **kwargs: Any
    ) -> DeclineReturn:
        query = gql("""
            mutation DeclineReturn($input: DeclineReturnInput!) {
              declineReturn(input: $input) {
                __typename
                ... on OrderReturn {
                  returnId
                  status {
                    __typename
                    code
                    displayText
                    ... on ReturnRequested {
                      code
                      displayText
                    }
                    ... on ReturnOpen {
                      code
                      displayText
                    }
                    ... on ReturnDeclined {
                      code
                      displayText
                    }
                    ... on ReturnCancelled {
                      code
                      displayText
                    }
                    ... on ReturnClosed {
                      code
                      displayText
                    }
                  }
                }
                ... on ReturnNotFoundError {
                  errorCode
                  errorMessage
                  requestedReturnId
                }
                ... on ReturnActionNotPermittedError {
                  errorCode
                  errorMessage
                  availableActions {
                    __typename
                    code
                    displayText
                    ... on SendMessageReturnAction {
                      code
                      displayText
                    }
                    ... on ApproveReturnAction {
                      code
                      displayText
                    }
                    ... on DeclineReturnAction {
                      code
                      displayText
                    }
                    ... on ProcessReturnRefundAction {
                      code
                      displayText
                    }
                    ... on NegotiateOnReturnAction {
                      code
                      displayText
                    }
                    ... on ProvideShipmentInfoReturnAction {
                      code
                      displayText
                    }
                    ... on ProvideRmaNumberReturnAction {
                      code
                      displayText
                    }
                    ... on RecordReturnReceivedAction {
                      code
                      displayText
                    }
                    ... on ReturnReferralAction {
                      code
                      displayText
                      referralReasons {
                        __typename
                        ... on UnresponsiveTradingPartner {
                          code
                          displayText
                        }
                        ... on UnableToReachAgreement {
                          code
                          displayText
                        }
                        ... on RefundNotReceived {
                          code
                          displayText
                        }
                        ... on NoRefundForReturnShipping {
                          code
                          displayText
                        }
                        ... on ReturnedWrongItem {
                          code
                          displayText
                        }
                        ... on ReturnNotReceived {
                          code
                          displayText
                        }
                        ... on ReceivedEmptyBox {
                          code
                          displayText
                        }
                        ... on DamagedItemReturned {
                          code
                          displayText
                        }
                        ... on OtherReferralReason {
                          code
                          displayText
                        }
                      }
                    }
                  }
                }
                ... on DeclineReturnInputValidationError {
                  errorCode
                  errorMessage
                  violations {
                    __typename
                    code
                    displayMessage
                    ... on ReturnNoteViolation {
                      code
                      displayMessage
                      exceededLength
                      constraint {
                        characterLimit {
                          minLength
                          maxLength
                        }
                      }
                    }
                  }
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query, operation_name="DeclineReturn", variables=variables, **kwargs
        )
        data = self.get_data(response)
        return DeclineReturn.model_validate(data)

    async def delete_return_rule_listing_group(
        self, input: DeleteReturnRuleListingGroupInput, **kwargs: Any
    ) -> DeleteReturnRuleListingGroup:
        query = gql("""
            mutation DeleteReturnRuleListingGroup($input: DeleteReturnRuleListingGroupInput!) {
              deleteReturnRuleListingGroup(input: $input) {
                __typename
                ... on DeleteReturnRuleListingGroupSuccess {
                  groupName
                  returnRuleListingGroupId
                }
                ... on ReturnRuleFeatureNotEnabledError {
                  errorCode
                  errorMessage
                }
                ... on ReturnRuleListingGroupNotFoundError {
                  errorCode
                  errorMessage
                  returnRuleListingGroupId
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="DeleteReturnRuleListingGroup",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return DeleteReturnRuleListingGroup.model_validate(data)

    async def delete_seller_return_rule(
        self, input: DeleteSellerReturnRuleInput, **kwargs: Any
    ) -> DeleteSellerReturnRule:
        query = gql("""
            mutation DeleteSellerReturnRule($input: DeleteSellerReturnRuleInput!) {
              deleteSellerReturnRule(input: $input) {
                __typename
                ... on DeleteSellerReturnRuleSuccess {
                  ruleId
                  name
                }
                ... on ReturnRuleNotFoundError {
                  errorCode
                  errorMessage
                  requestedRuleId
                }
                ... on ReturnRuleFeatureNotEnabledError {
                  errorCode
                  errorMessage
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="DeleteSellerReturnRule",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return DeleteSellerReturnRule.model_validate(data)

    async def item_commitments(
        self, input: ItemCommitmentsInput, **kwargs: Any
    ) -> ItemCommitments:
        query = gql("""
            query ItemCommitments($input: ItemCommitmentsInput!) {
              itemCommitments {
                buyerItemCommitments(input: $input) {
                  itemCommitments {
                    itemCommitmentId
                    createdAt
                    updatedAt
                    committedMarketplace
                    state {
                      __typename
                      ... on ItemCommitmentActive {
                        label
                      }
                      ... on ItemCommitmentCancelled {
                        label
                        cancelledAt
                        reason
                      }
                      ... on ItemCommitmentLocked {
                        label
                      }
                      ... on ItemCommitmentCompleted {
                        label
                      }
                      ... on ItemCommitmentAbandoned {
                        label
                      }
                    }
                    cancellation {
                      cancellationId
                      lineItems {
                        cancellationLineItemId
                        cancelledQuantity
                        requestedQuantity
                      }
                    }
                    refunds {
                      refundId
                    }
                    buyer {
                      userId
                    }
                    seller {
                      userId
                    }
                    totals {
                      committedTotal {
                        original {
                          value
                          currency
                        }
                      }
                    }
                    lineItem {
                      quantity
                      item {
                        itemId
                      }
                      purchaseFlow {
                        __typename
                        ... on PurchaseFlowBuyItNow {
                          label
                        }
                        ... on PurchaseFlowAuction {
                          label
                        }
                        ... on PurchaseFlowCommitToBuy {
                          label
                        }
                        ... on PurchaseFlowSellerInitiatedOffer {
                          label
                        }
                        ... on PurchaseFlowBestOffer {
                          label
                        }
                        ... on PurchaseFlowRequestTotal {
                          label
                        }
                      }
                    }
                  }
                  pagination {
                    nextCursor
                    previousCursor
                  }
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query, operation_name="ItemCommitments", variables=variables, **kwargs
        )
        data = self.get_data(response)
        return ItemCommitments.model_validate(data)

    async def item_commitments_by_ids(
        self, input: ItemCommitmentsByIdsInput, **kwargs: Any
    ) -> ItemCommitmentsByIds:
        query = gql("""
            query ItemCommitmentsByIds($input: ItemCommitmentsByIdsInput!) {
              itemCommitmentsByIds(input: $input) {
                __typename
                ... on ItemCommitmentsByIdsSuccess {
                  itemCommitments {
                    itemCommitmentId
                    createdAt
                    updatedAt
                    state {
                      __typename
                      ... on ItemCommitmentActive {
                        label
                        fundingState {
                          __typename
                          ... on PaymentsNotStarted {
                            label
                          }
                          ... on PaymentsInProgress {
                            label
                          }
                          ... on PaymentsCompleted {
                            label
                          }
                          ... on PaymentsFailure {
                            label
                          }
                        }
                        fulfillmentState {
                          __typename
                          ... on FulfillmentNotStarted {
                            label
                          }
                          ... on FulfillmentInProgress {
                            label
                            startedAt
                          }
                          ... on FulfillmentCompleted {
                            label
                            completedAt
                          }
                        }
                        cancelState {
                          __typename
                          ... on ContractCancelRequested {
                            label
                            requestedAt
                          }
                          ... on ContractCancelRejected {
                            label
                            rejectedAt
                            reason
                          }
                          ... on ContractCancelPending {
                            label
                            startedAt
                          }
                          ... on ContractCancelCompleted {
                            label
                            completedAt
                            refundOutcome
                          }
                        }
                        returnState {
                          __typename
                          ... on ItemCommitmentReturnRequested {
                            label
                          }
                          ... on ItemCommitmentReturnClosed {
                            label
                          }
                        }
                      }
                      ... on ItemCommitmentCancelled {
                        label
                        cancelledAt
                        reason
                        cancelState {
                          __typename
                          ... on ContractCancelRequested {
                            label
                            requestedAt
                          }
                          ... on ContractCancelRejected {
                            label
                            rejectedAt
                            reason
                          }
                          ... on ContractCancelPending {
                            label
                            startedAt
                          }
                          ... on ContractCancelCompleted {
                            label
                            completedAt
                            refundOutcome
                          }
                        }
                      }
                      ... on ItemCommitmentLocked {
                        label
                      }
                      ... on ItemCommitmentCompleted {
                        label
                      }
                      ... on ItemCommitmentAbandoned {
                        label
                      }
                    }
                  }
                }
                ... on ItemCommitmentsByIdsPartialFailure {
                  itemCommitments {
                    itemCommitmentId
                    createdAt
                    updatedAt
                  }
                  failures {
                    errorCode
                    displayMessage
                    inputItemCommitmentId
                    retryable
                  }
                  errorCode
                  errorMessage
                }
                ... on ItemCommitmentsByIdsCompleteFailure {
                  failures {
                    errorCode
                    displayMessage
                    inputItemCommitmentId
                    retryable
                  }
                  errorCode
                  errorMessage
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="ItemCommitmentsByIds",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return ItemCommitmentsByIds.model_validate(data)

    async def mark_item_commitments_paid(
        self, input: MarkItemCommitmentsPaidInput, **kwargs: Any
    ) -> MarkItemCommitmentsPaid:
        query = gql("""
            mutation MarkItemCommitmentsPaid($input: MarkItemCommitmentsPaidInput!) {
              markItemCommitmentsPaid(input: $input) {
                __typename
                ... on MarkItemCommitmentsPaidSuccess {
                  markPaidItemCommitments {
                    itemCommitmentId
                  }
                }
                ... on MarkItemCommitmentsPaidPartialFailure {
                  errorCode
                  errorMessage
                  markPaidItemCommitments {
                    itemCommitmentId
                  }
                  failures {
                    inputItemCommitmentId
                    errorCode
                    displayMessage
                    retryable
                  }
                }
                ... on MarkItemCommitmentsPaidCompleteFailure {
                  errorCode
                  errorMessage
                  failures {
                    inputItemCommitmentId
                    errorCode
                    displayMessage
                    retryable
                  }
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="MarkItemCommitmentsPaid",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return MarkItemCommitmentsPaid.model_validate(data)

    async def mark_orders_paid(
        self, input: MarkOrdersPaidInput, **kwargs: Any
    ) -> MarkOrdersPaid:
        query = gql("""
            mutation MarkOrdersPaid($input: MarkOrdersPaidInput!) {
              markOrdersPaid(input: $input) {
                __typename
                ... on MarkOrdersPaidSuccess {
                  markPaidOrders {
                    orderId
                    placedAt
                    updatedAt
                    logistics {
                      fulfillmentPlan {
                        planType
                        logisticsPlanSteps {
                          __typename
                          methodName {
                            id
                            displayName
                          }
                        }
                      }
                    }
                    orderState {
                      __typename
                      ... on OrderAbandoned {
                        label
                        abandonedAt
                        reason
                      }
                      ... on OrderCancelled {
                        label
                        cancelledAt
                        reason
                      }
                      ... on OrderConfirmed {
                        label
                        fundingState {
                          __typename
                          ... on PaymentsCompleted {
                            label
                          }
                          ... on PaymentsFailure {
                            label
                          }
                          ... on PaymentsInProgress {
                            label
                          }
                          ... on PaymentsNotStarted {
                            label
                          }
                        }
                        confirmedAt
                      }
                      ... on OrderPlaced {
                        label
                      }
                    }
                  }
                }
                ... on MarkOrdersPaidPartialFailure {
                  errorCode
                  errorMessage
                  markPaidOrders {
                    orderId
                    placedAt
                    updatedAt
                    logistics {
                      fulfillmentPlan {
                        planType
                        logisticsPlanSteps {
                          __typename
                          methodName {
                            id
                            displayName
                          }
                        }
                      }
                    }
                    orderState {
                      __typename
                      ... on OrderAbandoned {
                        label
                        abandonedAt
                        reason
                      }
                      ... on OrderCancelled {
                        label
                        cancelledAt
                        reason
                      }
                      ... on OrderConfirmed {
                        label
                        fundingState {
                          __typename
                          ... on PaymentsCompleted {
                            label
                          }
                          ... on PaymentsFailure {
                            label
                          }
                          ... on PaymentsInProgress {
                            label
                          }
                          ... on PaymentsNotStarted {
                            label
                          }
                        }
                        confirmedAt
                      }
                      ... on OrderPlaced {
                        label
                      }
                    }
                  }
                  failures {
                    errorCode
                    displayMessage
                    inputOrderId
                    retryable
                  }
                }
                ... on MarkOrdersPaidCompleteFailure {
                  failures {
                    errorCode
                    displayMessage
                    inputOrderId
                    retryable
                  }
                  errorCode
                  errorMessage
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query, operation_name="MarkOrdersPaid", variables=variables, **kwargs
        )
        data = self.get_data(response)
        return MarkOrdersPaid.model_validate(data)

    async def order_inquiry(
        self, input: OrderInquiryInput, **kwargs: Any
    ) -> OrderInquiry:
        query = gql("""
            query OrderInquiry($input: OrderInquiryInput!) {
              orderInquiry(input: $input) {
                __typename
                ... on OrderInquirySuccess {
                  orderInquiry {
                    __typename
                    closedAt
                    createdAt
                    initiator
                    inquiryId
                    responder
                    status {
                      __typename
                      code
                      displayText
                    }
                    providedInformation {
                      submittedAt
                      submittedInformation {
                        __typename
                        ... on OrderInquiryShipmentTracking {
                          shippingCarrier {
                            carrierCode
                            unsupportedCarrierName
                          }
                          trackingNumber
                        }
                        ... on OrderInquirySignatureConfirmation {
                          signatureConfirmationProof {
                            documentId
                            documentName
                            filenameExtension
                            uploadedAt
                          }
                          trackingNumber
                        }
                      }
                      submitter
                    }
                    requestedInformation {
                      __typename
                      requestedAt
                      requester
                    }
                    ... on ItemNotReceivedInquiry {
                      inquiryId
                      status {
                        __typename
                        ... on OrderInquiryOpen {
                          code
                          displayText
                        }
                        ... on OrderInquiryClosed {
                          code
                          displayText
                        }
                      }
                      createdAt
                      closedAt
                      initiator
                      responder
                      inquirers
                      lineItems {
                        inquiryLineItemId
                        quantity
                        orderLineItem {
                          orderLineItemId
                        }
                      }
                      sellerAvailableActions {
                        respondByAction {
                          respondAction {
                            __typename
                            code
                            displayText
                          }
                          responseDueAt
                        }
                        secondaryActions {
                          __typename
                          code
                          displayText
                          ... on OrderInquiryRefundAction {
                            code
                            displayText
                          }
                          ... on OrderInquiryReferralAction {
                            code
                            displayText
                            referralReasons {
                              __typename
                              ... on ConfirmedDelivery {
                                code
                                displayText
                              }
                              ... on BuyerConfirmedDelivery {
                                code
                                displayText
                              }
                              ... on RefundedBuyer {
                                code
                                displayText
                              }
                            }
                          }
                        }
                      }
                      requestedInformation {
                        __typename
                        ... on ShipmentTrackingInformationRequested {
                          requester
                          requestedAt
                        }
                        ... on SignatureConfirmationRequested {
                          requester
                          requestedAt
                        }
                      }
                      providedInformation {
                        submitter
                        submittedAt
                        submittedInformation {
                          __typename
                          ... on OrderInquiryShipmentTracking {
                            trackingNumber
                            shippingCarrier {
                              carrierCode
                              unsupportedCarrierName
                            }
                          }
                          ... on OrderInquirySignatureConfirmation {
                            trackingNumber
                            signatureConfirmationProof {
                              documentId
                              filenameExtension
                              documentName
                              uploadedAt
                            }
                          }
                        }
                      }
                      cases {
                        caseId
                        status {
                          __typename
                          ... on PostPurchaseCaseOpen {
                            code
                            displayText
                          }
                          ... on PostPurchaseCaseClosed {
                            code
                            displayText
                          }
                        }
                        initiator
                        reason {
                          __typename
                          code
                          displayText
                        }
                      }
                    }
                  }
                }
                ... on OrderInquiryNotFoundError {
                  errorCode
                  errorMessage
                  inquiryId
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query, operation_name="OrderInquiry", variables=variables, **kwargs
        )
        data = self.get_data(response)
        return OrderInquiry.model_validate(data)

    async def order_line_items_by_ids(
        self, input: OrderLineItemsByIdsInput, **kwargs: Any
    ) -> OrderLineItemsByIds:
        query = gql("""
            query OrderLineItemsByIds($input: OrderLineItemsByIdsInput!) {
              orderLineItemsByIds(input: $input) {
                __typename
                ... on OrderLineItemsByIdsSuccess {
                  lineItems {
                    orderLineItemId
                    createdAt
                    updatedAt
                  }
                }
                ... on OrderLineItemsByIdsPartialFailure {
                  lineItems {
                    orderLineItemId
                    createdAt
                    updatedAt
                  }
                  failures {
                    errorCode
                    displayMessage
                    inputLineItemId
                    retryable
                  }
                  errorCode
                  errorMessage
                }
                ... on OrderLineItemsByIdsCompleteFailure {
                  failures {
                    errorCode
                    displayMessage
                    inputLineItemId
                    retryable
                  }
                  errorCode
                  errorMessage
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="OrderLineItemsByIds",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return OrderLineItemsByIds.model_validate(data)

    async def order_return(
        self, input: OrderReturnInput, scenario: ExchangeAmountScenario, **kwargs: Any
    ) -> OrderReturn:
        query = gql("""
            query OrderReturn($input: OrderReturnInput!, $scenario: ExchangeAmountScenario!) {
              orderReturn(input: $input) {
                __typename
                ... on OrderReturn {
                  returnId
                  requester
                  requestedAt
                  closedAt
                  status {
                    __typename
                    code
                    displayText
                    ... on ReturnRequested {
                      code
                      displayText
                    }
                    ... on ReturnOpen {
                      code
                      displayText
                    }
                    ... on ReturnDeclined {
                      code
                      displayText
                    }
                    ... on ReturnCancelled {
                      code
                      displayText
                    }
                    ... on ReturnClosed {
                      code
                      displayText
                    }
                  }
                  returnLineItems {
                    returnLineItemId
                    requestedQuantity
                    returnReason {
                      __typename
                      code
                      displayText
                    }
                    returnNote
                    orderLineItem {
                      orderLineItemId
                    }
                    listingRestockTasks {
                      __typename
                      ... on PostPurchaseListingRelistTask {
                        relistStatus {
                          __typename
                          code
                          displayText
                        }
                        relistedListing {
                          __typename
                          listingId
                          ... on ListingReference {
                            listingId
                          }
                        }
                      }
                    }
                  }
                  returnNegotiation {
                    latestReturnOffer {
                      status {
                        __typename
                        code
                        displayText
                        ... on ReturnOfferPending {
                          code
                          displayText
                        }
                        ... on ReturnOfferAccepted {
                          code
                          displayText
                        }
                        ... on ReturnOfferDeclined {
                          code
                          displayText
                        }
                        ... on ReturnOfferExpired {
                          code
                          displayText
                        }
                      }
                      proposedTerm {
                        __typename
                        ... on KeepItemPartialRefundTerm {
                          refundAmount {
                            original {
                              value
                              currency
                            }
                            exchangeScenario(scenario: $scenario) {
                              __typename
                              ... on ExchangeAmount {
                                amount {
                                  value
                                  currency
                                }
                                exchangeRate
                                exchangeAt
                              }
                              ... on InvalidExchangeScenarioInputError {
                                errorCode
                                errorMessage
                              }
                            }
                          }
                          itemPriceRefundPercentage
                          itemShippingPriceWaived
                          returnLineItem {
                            returnLineItemId
                            requestedQuantity
                            returnReason {
                              __typename
                              code
                              displayText
                            }
                            returnNote
                            orderLineItem {
                              orderLineItemId
                            }
                          }
                        }
                      }
                    }
                  }
                }
                ... on ReturnNotFoundError {
                  errorCode
                  errorMessage
                  requestedReturnId
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input, "scenario": scenario}
        response = await self.execute(
            query=query, operation_name="OrderReturn", variables=variables, **kwargs
        )
        data = self.get_data(response)
        return OrderReturn.model_validate(data)

    async def orders(self, input: OrdersInput, **kwargs: Any) -> Orders:
        query = gql("""
            query Orders($input: OrdersInput!) {
              orders {
                sellerOrders(input: $input) {
                  orders {
                    orderId
                    placedAt
                    updatedAt
                    logistics {
                      fulfillmentPlan {
                        planType
                        logisticsPlanSteps {
                          __typename
                          methodName {
                            id
                            displayName
                          }
                        }
                      }
                    }
                    orderState {
                      __typename
                      ... on OrderAbandoned {
                        label
                        abandonedAt
                        reason
                      }
                      ... on OrderCancelled {
                        label
                        cancelledAt
                        reason
                      }
                      ... on OrderConfirmed {
                        label
                        fundingState {
                          __typename
                          ... on PaymentsCompleted {
                            label
                          }
                          ... on PaymentsFailure {
                            label
                          }
                          ... on PaymentsInProgress {
                            label
                          }
                          ... on PaymentsNotStarted {
                            label
                          }
                        }
                        confirmedAt
                      }
                      ... on OrderPlaced {
                        label
                      }
                    }
                  }
                  pagination {
                    nextCursor
                    previousCursor
                  }
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query, operation_name="Orders", variables=variables, **kwargs
        )
        data = self.get_data(response)
        return Orders.model_validate(data)

    async def orders_by_ids(
        self, input: OrdersByIdsInput, **kwargs: Any
    ) -> OrdersByIds:
        query = gql("""
            query OrdersByIds($input: OrdersByIdsInput!) {
              ordersByIds(input: $input) {
                __typename
                ... on OrdersByIdsSuccess {
                  orders {
                    orderId
                    placedAt
                    updatedAt
                    logistics {
                      fulfillmentPlan {
                        planType
                        logisticsPlanSteps {
                          __typename
                          methodName {
                            id
                            displayName
                          }
                        }
                      }
                    }
                  }
                }
                ... on OrdersByIdsPartialFailure {
                  orders {
                    orderId
                    placedAt
                    updatedAt
                    logistics {
                      fulfillmentPlan {
                        planType
                        logisticsPlanSteps {
                          __typename
                          methodName {
                            id
                            displayName
                          }
                        }
                      }
                    }
                  }
                  failures {
                    errorCode
                    displayMessage
                    inputOrderId
                    retryable
                  }
                  errorMessage
                  errorCode
                }
                ... on OrdersByIdsCompleteFailure {
                  failures {
                    errorCode
                    displayMessage
                    inputOrderId
                    retryable
                  }
                  errorMessage
                  errorCode
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query, operation_name="OrdersByIds", variables=variables, **kwargs
        )
        data = self.get_data(response)
        return OrdersByIds.model_validate(data)

    async def process_order_inquiry_refund(
        self, input: ProcessOrderInquiryRefundInput, **kwargs: Any
    ) -> ProcessOrderInquiryRefund:
        query = gql("""
            mutation ProcessOrderInquiryRefund($input: ProcessOrderInquiryRefundInput!) {
              processOrderInquiryRefund(input: $input) {
                __typename
                ... on ProcessOrderInquiryRefundSuccess {
                  orderInquiry {
                    __typename
                    ... on ItemNotReceivedInquiry {
                      inquiryId
                      status {
                        __typename
                        ... on OrderInquiryOpen {
                          code
                          displayText
                        }
                        ... on OrderInquiryClosed {
                          code
                          displayText
                        }
                      }
                      createdAt
                      closedAt
                      initiator
                      responder
                      inquirers
                      lineItems {
                        inquiryLineItemId
                        quantity
                        orderLineItem {
                          orderLineItemId
                        }
                      }
                      sellerAvailableActions {
                        respondByAction {
                          respondAction {
                            __typename
                            code
                            displayText
                          }
                          responseDueAt
                        }
                        secondaryActions {
                          __typename
                          code
                          displayText
                        }
                      }
                      refunds {
                        refundId
                      }
                    }
                  }
                }
                ... on OrderInquiryActionNotPermittedError {
                  errorCode
                  errorMessage
                  availableActions {
                    __typename
                    code
                    displayText
                  }
                }
                ... on OrderInquiryNotFoundError {
                  errorCode
                  errorMessage
                  inquiryId
                }
                ... on RefundAuthorizationFailedError {
                  errorCode
                  errorMessage
                }
                ... on RefundBlockedByPaymentDisputeError {
                  errorCode
                  errorMessage
                }
                ... on RefundInstrumentDeclinedError {
                  errorCode
                  errorMessage
                }
                ... on RefundInstrumentInsufficientFundsError {
                  errorCode
                  errorMessage
                }
                ... on RefundInstrumentInvalidError {
                  errorCode
                  errorMessage
                }
                ... on RefundProcessingError {
                  errorCode
                  errorMessage
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="ProcessOrderInquiryRefund",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return ProcessOrderInquiryRefund.model_validate(data)

    async def process_return_refund(
        self, input: ProcessReturnRefundInput, **kwargs: Any
    ) -> ProcessReturnRefund:
        query = gql("""
            mutation ProcessReturnRefund($input: ProcessReturnRefundInput!) {
              processReturnRefund(input: $input) {
                __typename
                ... on OrderReturn {
                  returnId
                  status {
                    __typename
                    code
                    displayText
                    ... on ReturnRequested {
                      code
                      displayText
                    }
                    ... on ReturnOpen {
                      code
                      displayText
                    }
                    ... on ReturnDeclined {
                      code
                      displayText
                    }
                    ... on ReturnCancelled {
                      code
                      displayText
                    }
                    ... on ReturnClosed {
                      code
                      displayText
                    }
                  }
                }
                ... on ReturnNotFoundError {
                  errorCode
                  errorMessage
                  requestedReturnId
                }
                ... on ReturnActionNotPermittedError {
                  errorCode
                  errorMessage
                  availableActions {
                    __typename
                    code
                    displayText
                  }
                }
                ... on ReturnLineItemNotFoundError {
                  errorCode
                  errorMessage
                  requestedLineItemIds
                }
                ... on MultipleRefundWithholdingsNotAllowedError {
                  errorCode
                  errorMessage
                  maxAllowed
                  providedCount
                }
                ... on ProcessReturnRefundInputValidationError {
                  errorCode
                  errorMessage
                  violations {
                    __typename
                    code
                    displayMessage
                    ... on ItemPriceRefundWithholdViolation {
                      code
                      displayMessage
                      constraint {
                        allowedPercentageRange {
                          minValue
                          maxValue
                        }
                      }
                    }
                    ... on ShippingPriceRefundWithholdViolation {
                      code
                      displayMessage
                    }
                  }
                }
                ... on RefundProcessingError {
                  errorCode
                  errorMessage
                }
                ... on RefundInstrumentInvalidError {
                  errorCode
                  errorMessage
                }
                ... on RefundInstrumentInsufficientFundsError {
                  errorCode
                  errorMessage
                }
                ... on RefundInstrumentDeclinedError {
                  errorCode
                  errorMessage
                }
                ... on RefundBlockedByPaymentDisputeError {
                  errorCode
                  errorMessage
                }
                ... on RefundAuthorizationFailedError {
                  errorCode
                  errorMessage
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="ProcessReturnRefund",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return ProcessReturnRefund.model_validate(data)

    async def propose_keep_item_with_partial_refund(
        self,
        input: ProposeKeepItemWithPartialRefundInput,
        scenario: ExchangeAmountScenario,
        **kwargs: Any,
    ) -> ProposeKeepItemWithPartialRefund:
        query = gql("""
            mutation ProposeKeepItemWithPartialRefund($input: ProposeKeepItemWithPartialRefundInput!, $scenario: ExchangeAmountScenario!) {
              proposeKeepItemWithPartialRefund(input: $input) {
                __typename
                ... on OrderReturn {
                  returnId
                  status {
                    __typename
                    code
                    displayText
                    ... on ReturnRequested {
                      code
                      displayText
                    }
                    ... on ReturnOpen {
                      code
                      displayText
                    }
                    ... on ReturnDeclined {
                      code
                      displayText
                    }
                    ... on ReturnCancelled {
                      code
                      displayText
                    }
                    ... on ReturnClosed {
                      code
                      displayText
                    }
                  }
                  returnNegotiation {
                    latestReturnOffer {
                      status {
                        __typename
                        code
                        displayText
                        ... on ReturnOfferPending {
                          code
                          displayText
                        }
                        ... on ReturnOfferAccepted {
                          code
                          displayText
                        }
                        ... on ReturnOfferDeclined {
                          code
                          displayText
                        }
                        ... on ReturnOfferExpired {
                          code
                          displayText
                        }
                      }
                      proposedTerm {
                        __typename
                        ... on KeepItemPartialRefundTerm {
                          refundAmount {
                            original {
                              value
                              currency
                            }
                            exchangeScenario(scenario: $scenario) {
                              __typename
                              ... on ExchangeAmount {
                                amount {
                                  value
                                  currency
                                }
                                exchangeRate
                                exchangeAt
                              }
                              ... on InvalidExchangeScenarioInputError {
                                errorCode
                                errorMessage
                              }
                            }
                          }
                          itemPriceRefundPercentage
                          itemShippingPriceWaived
                          returnLineItem {
                            returnLineItemId
                            requestedQuantity
                            returnReason {
                              __typename
                              code
                              displayText
                            }
                            returnNote
                            orderLineItem {
                              orderLineItemId
                            }
                          }
                        }
                      }
                    }
                  }
                }
                ... on ReturnNotFoundError {
                  errorCode
                  errorMessage
                  requestedReturnId
                }
                ... on ReturnActionNotPermittedError {
                  errorCode
                  errorMessage
                  availableActions {
                    __typename
                    code
                    displayText
                  }
                }
                ... on ReturnLineItemNotFoundError {
                  errorCode
                  errorMessage
                  requestedLineItemIds
                }
                ... on ReturnRefundTermsRequiredError {
                  errorCode
                  errorMessage
                }
                ... on MultipleRefundTermsNotAllowedError {
                  errorCode
                  errorMessage
                  maxAllowed
                  providedCount
                }
                ... on ProposeKeepItemWithPartialRefundInputValidationError {
                  errorCode
                  errorMessage
                  violations {
                    __typename
                    code
                    displayMessage
                  }
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input, "scenario": scenario}
        response = await self.execute(
            query=query,
            operation_name="ProposeKeepItemWithPartialRefund",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return ProposeKeepItemWithPartialRefund.model_validate(data)

    async def provide_rma_number(
        self, input: ProvideRmaNumberInput, **kwargs: Any
    ) -> ProvideRmaNumber:
        query = gql("""
            mutation ProvideRmaNumber($input: ProvideRmaNumberInput!) {
              provideRmaNumber(input: $input) {
                __typename
                ... on OrderReturn {
                  returnId
                  status {
                    __typename
                    code
                    displayText
                    ... on ReturnRequested {
                      code
                      displayText
                    }
                    ... on ReturnOpen {
                      code
                      displayText
                    }
                    ... on ReturnDeclined {
                      code
                      displayText
                    }
                    ... on ReturnCancelled {
                      code
                      displayText
                    }
                    ... on ReturnClosed {
                      code
                      displayText
                    }
                  }
                }
                ... on ReturnNotFoundError {
                  errorCode
                  errorMessage
                  requestedReturnId
                }
                ... on ReturnActionNotPermittedError {
                  errorCode
                  errorMessage
                  availableActions {
                    __typename
                    code
                    displayText
                  }
                }
                ... on ProvideRmaNumberInputValidationError {
                  errorCode
                  errorMessage
                  violations {
                    __typename
                    code
                    displayMessage
                    ... on ReturnRmaNumberViolation {
                      code
                      displayMessage
                      containsInvalidCharacters
                      exceededLength
                      constraint {
                        rmaNumberRequired
                        characterLimit {
                          minLength
                          maxLength
                        }
                      }
                    }
                  }
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="ProvideRmaNumber",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return ProvideRmaNumber.model_validate(data)

    async def provide_shipment_info_for_item_not_received_inquiry(
        self, input: ProvideShipmentInfoForItemNotReceivedInquiryInput, **kwargs: Any
    ) -> ProvideShipmentInfoForItemNotReceivedInquiry:
        query = gql("""
            mutation ProvideShipmentInfoForItemNotReceivedInquiry($input: ProvideShipmentInfoForItemNotReceivedInquiryInput!) {
              provideShipmentInfoForItemNotReceivedInquiry(input: $input) {
                __typename
                ... on ProvideShipmentInfoForItemNotReceivedInquirySuccess {
                  orderInquiry {
                    __typename
                    closedAt
                    createdAt
                    initiator
                    inquirers
                    inquiryId
                    providedInformation {
                      submittedAt
                      submittedInformation {
                        __typename
                        ... on OrderInquiryShipmentTracking {
                          shippingCarrier {
                            carrierCode
                            unsupportedCarrierName
                          }
                          trackingNumber
                        }
                        ... on OrderInquirySignatureConfirmation {
                          signatureConfirmationProof {
                            documentId
                            documentName
                            filenameExtension
                            uploadedAt
                          }
                          trackingNumber
                        }
                      }
                      submitter
                    }
                    requestedInformation {
                      __typename
                      requestedAt
                      requester
                    }
                    responder
                    status {
                      __typename
                      code
                      displayText
                    }
                    ... on ItemNotReceivedInquiry {
                      inquiryId
                      providedInformation {
                        submitter
                        submittedAt
                        submittedInformation {
                          __typename
                          ... on OrderInquiryShipmentTracking {
                            trackingNumber
                            shippingCarrier {
                              carrierCode
                              unsupportedCarrierName
                            }
                          }
                          ... on OrderInquirySignatureConfirmation {
                            trackingNumber
                            signatureConfirmationProof {
                              documentId
                              filenameExtension
                              documentName
                              uploadedAt
                            }
                          }
                        }
                      }
                    }
                  }
                }
                ... on OrderInquiryActionNotPermittedError {
                  errorCode
                  errorMessage
                  availableActions {
                    __typename
                    code
                    displayText
                  }
                }
                ... on OrderInquiryNotFoundError {
                  errorCode
                  errorMessage
                  inquiryId
                }
                ... on ProvideShipmentInfoForInquiryInputValidationError {
                  errorCode
                  errorMessage
                  violations {
                    __typename
                    code
                    displayMessage
                  }
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="ProvideShipmentInfoForItemNotReceivedInquiry",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return ProvideShipmentInfoForItemNotReceivedInquiry.model_validate(data)

    async def purchase_quote_line_items_by_ids(
        self, input: PurchaseQuoteLineItemsByIdsInput, **kwargs: Any
    ) -> PurchaseQuoteLineItemsByIds:
        query = gql("""
            query PurchaseQuoteLineItemsByIds($input: PurchaseQuoteLineItemsByIdsInput!) {
              purchaseQuoteLineItemsByIds(input: $input) {
                __typename
                ... on PurchaseQuoteLineItemsByIdsSuccess {
                  purchaseQuoteLineItems {
                    purchaseQuoteLineItemId
                    lineItemSource {
                      __typename
                      ... on ItemCommitment {
                        itemCommitmentId
                      }
                    }
                    totals {
                      total {
                        original {
                          value
                          currency
                        }
                      }
                    }
                  }
                }
                ... on PurchaseQuoteLineItemsByIdsPartialFailure {
                  purchaseQuoteLineItems {
                    purchaseQuoteLineItemId
                  }
                  failures {
                    errorCode
                    displayMessage
                    inputPurchaseQuoteLineItemId
                    retryable
                  }
                  errorMessage
                  errorCode
                }
                ... on PurchaseQuoteLineItemsByIdsCompleteFailure {
                  failures {
                    errorCode
                    displayMessage
                    inputPurchaseQuoteLineItemId
                    retryable
                  }
                  errorCode
                  errorMessage
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="PurchaseQuoteLineItemsByIds",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return PurchaseQuoteLineItemsByIds.model_validate(data)

    async def purchase_quotes(
        self, input: PurchaseQuotesInput, **kwargs: Any
    ) -> PurchaseQuotes:
        query = gql("""
            query PurchaseQuotes($input: PurchaseQuotesInput!) {
              purchaseQuotes {
                sellerPurchaseQuotes(input: $input) {
                  pagination {
                    nextCursor
                    previousCursor
                  }
                  purchaseQuotes {
                    purchaseQuoteId
                    createdAt
                    updatedAt
                    state {
                      __typename
                      ... on PurchaseQuoteRequested {
                        label
                      }
                      ... on PurchaseQuoteActive {
                        label
                      }
                      ... on PurchaseQuoteCancelled {
                        label
                        cancelledAt
                        reason {
                          displayName
                          id
                        }
                      }
                      ... on PurchaseQuoteCompleted {
                        label
                      }
                      ... on PurchaseQuoteLocked {
                        label
                      }
                      ... on PurchaseQuoteInvalid {
                        label
                        reason {
                          displayName
                          id
                        }
                      }
                    }
                  }
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query, operation_name="PurchaseQuotes", variables=variables, **kwargs
        )
        data = self.get_data(response)
        return PurchaseQuotes.model_validate(data)

    async def purchase_quotes_by_ids(
        self, input: PurchaseQuotesByIdsInput, **kwargs: Any
    ) -> PurchaseQuotesByIds:
        query = gql("""
            query PurchaseQuotesByIds($input: PurchaseQuotesByIdsInput!) {
              purchaseQuotesByIds(input: $input) {
                __typename
                ... on PurchaseQuotesByIdsCompleteFailure {
                  errorCode
                  errorMessage
                  failures {
                    displayMessage
                    errorCode
                    inputPurchaseQuoteId
                    retryable
                  }
                }
                ... on PurchaseQuotesByIdsPartialFailure {
                  errorCode
                  errorMessage
                  failures {
                    displayMessage
                    errorCode
                    inputPurchaseQuoteId
                    retryable
                  }
                  purchaseQuotes {
                    purchaseQuoteId
                    updatedAt
                    createdAt
                    state {
                      __typename
                      ... on PurchaseQuoteActive {
                        label
                      }
                      ... on PurchaseQuoteCancelled {
                        cancelledAt
                        label
                        reason {
                          displayName
                          id
                        }
                      }
                      ... on PurchaseQuoteCompleted {
                        label
                      }
                      ... on PurchaseQuoteInvalid {
                        label
                        reason {
                          displayName
                          id
                        }
                      }
                      ... on PurchaseQuoteLocked {
                        label
                      }
                      ... on PurchaseQuoteRequested {
                        label
                      }
                    }
                  }
                }
                ... on PurchaseQuotesByIdsSuccess {
                  purchaseQuotes {
                    purchaseQuoteId
                    updatedAt
                    createdAt
                    state {
                      __typename
                      ... on PurchaseQuoteActive {
                        label
                      }
                      ... on PurchaseQuoteCancelled {
                        cancelledAt
                        label
                        reason {
                          displayName
                          id
                        }
                      }
                      ... on PurchaseQuoteCompleted {
                        label
                      }
                      ... on PurchaseQuoteInvalid {
                        label
                        reason {
                          displayName
                          id
                        }
                      }
                      ... on PurchaseQuoteLocked {
                        label
                      }
                      ... on PurchaseQuoteRequested {
                        label
                      }
                    }
                  }
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="PurchaseQuotesByIds",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return PurchaseQuotesByIds.model_validate(data)

    async def record_return_label_sent_offline(
        self, input: RecordReturnLabelSentOfflineInput, **kwargs: Any
    ) -> RecordReturnLabelSentOffline:
        query = gql("""
            mutation RecordReturnLabelSentOffline($input: RecordReturnLabelSentOfflineInput!) {
              recordReturnLabelSentOffline(input: $input) {
                __typename
                ... on OrderReturn {
                  returnId
                  status {
                    __typename
                    code
                    displayText
                    ... on ReturnRequested {
                      code
                      displayText
                    }
                    ... on ReturnOpen {
                      code
                      displayText
                    }
                    ... on ReturnDeclined {
                      code
                      displayText
                    }
                    ... on ReturnCancelled {
                      code
                      displayText
                    }
                    ... on ReturnClosed {
                      code
                      displayText
                    }
                  }
                  closedAt
                  requestedAt
                  requester
                }
                ... on ReturnNotFoundError {
                  errorCode
                  errorMessage
                  requestedReturnId
                }
                ... on ReturnActionNotPermittedError {
                  errorCode
                  errorMessage
                  availableActions {
                    __typename
                    code
                    displayText
                  }
                }
                ... on RecordReturnLabelSentOfflineInputValidationError {
                  errorCode
                  errorMessage
                  violations {
                    __typename
                    code
                    displayMessage
                    ... on ReturnTrackingNumberViolation {
                      code
                      displayMessage
                      containsInvalidCharacters
                      exceededLength
                      duplicateTrackingNumber
                      constraint {
                        characterLimit {
                          minLength
                          maxLength
                        }
                      }
                    }
                    ... on ReturnShippingCarrierNameViolation {
                      code
                      displayMessage
                      containsInvalidCharacters
                      exceededLength
                      constraint {
                        characterLimit {
                          minLength
                          maxLength
                        }
                      }
                    }
                  }
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="RecordReturnLabelSentOffline",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return RecordReturnLabelSentOffline.model_validate(data)

    async def record_return_received(
        self, input: RecordReturnReceivedInput, **kwargs: Any
    ) -> RecordReturnReceived:
        query = gql("""
            mutation RecordReturnReceived($input: RecordReturnReceivedInput!) {
              recordReturnReceived(input: $input) {
                __typename
                ... on OrderReturn {
                  returnId
                  status {
                    __typename
                    code
                    displayText
                    ... on ReturnRequested {
                      code
                      displayText
                    }
                    ... on ReturnOpen {
                      code
                      displayText
                    }
                    ... on ReturnDeclined {
                      code
                      displayText
                    }
                    ... on ReturnCancelled {
                      code
                      displayText
                    }
                    ... on ReturnClosed {
                      code
                      displayText
                    }
                  }
                  closedAt
                }
                ... on ReturnNotFoundError {
                  errorCode
                  errorMessage
                  requestedReturnId
                }
                ... on ReturnActionNotPermittedError {
                  errorCode
                  errorMessage
                  availableActions {
                    __typename
                    code
                    displayText
                  }
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="RecordReturnReceived",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return RecordReturnReceived.model_validate(data)

    async def request_purchase_quote(
        self, input: RequestPurchaseQuoteInput, **kwargs: Any
    ) -> RequestPurchaseQuote:
        query = gql("""
            mutation RequestPurchaseQuote($input: RequestPurchaseQuoteInput!) {
              requestPurchaseQuote(input: $input) {
                __typename
                ... on RequestPurchaseQuoteBusinessError {
                  errorCode
                  errorMessage
                  retryable
                }
                ... on RequestPurchaseQuoteSuccess {
                  purchaseQuote {
                    purchaseQuoteId
                  }
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="RequestPurchaseQuote",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return RequestPurchaseQuote.model_validate(data)

    async def return_rule_listing_group(
        self, input: ReturnRuleListingGroupInput, **kwargs: Any
    ) -> ReturnRuleListingGroup:
        query = gql("""
            query ReturnRuleListingGroup($input: ReturnRuleListingGroupInput!) {
              returnRuleListingGroup(input: $input) {
                __typename
                ... on ReturnRuleListingGroup {
                  returnRuleListingGroupId
                  groupName
                  listings {
                    listingId
                  }
                  pagination {
                    nextCursor
                    previousCursor
                  }
                }
                ... on ReturnRuleListingGroupNotFoundError {
                  errorCode
                  errorMessage
                  returnRuleListingGroupId
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="ReturnRuleListingGroup",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return ReturnRuleListingGroup.model_validate(data)

    async def seller_contract_cancellations(
        self, input: SellerContractCancellationsInput, **kwargs: Any
    ) -> SellerContractCancellations:
        query = gql("""
            query SellerContractCancellations($input: SellerContractCancellationsInput!) {
              sellerContractCancellations(input: $input) {
                __typename
                ... on ContractCancellationInvalidDateRangeError {
                  errorCode
                  errorMessage
                }
                ... on ContractCancellationInvalidPageSizeError {
                  errorCode
                  errorMessage
                  maxAllowedPageSize
                }
                ... on ContractCancellationInvalidSearchInputError {
                  errorCode
                  errorMessage
                }
                ... on SellerContractCancellationsSuccess {
                  contractCancellations {
                    __typename
                    cancellationId
                    closedAt
                    reason {
                      __typename
                      code
                      displayText
                    }
                    refunds {
                      refundId
                    }
                    requestedAt
                    requester
                    requesterNote
                    status {
                      __typename
                      code
                      displayText
                    }
                  }
                  pagination {
                    nextCursor
                    previousCursor
                  }
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="SellerContractCancellations",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return SellerContractCancellations.model_validate(data)

    async def seller_order_inquiries(
        self, input: SellerOrderInquiriesInput, **kwargs: Any
    ) -> SellerOrderInquiries:
        query = gql("""
            query SellerOrderInquiries($input: SellerOrderInquiriesInput!) {
              sellerOrderInquiries(input: $input) {
                __typename
                ... on SellerOrderInquiries {
                  orderInquiries {
                    __typename
                    closedAt
                    createdAt
                    initiator
                    inquirers
                    inquiryId
                    providedInformation {
                      submittedAt
                      submittedInformation {
                        __typename
                        ... on OrderInquiryShipmentTracking {
                          trackingNumber
                          shippingCarrier {
                            carrierCode
                            unsupportedCarrierName
                          }
                        }
                        ... on OrderInquirySignatureConfirmation {
                          signatureConfirmationProof {
                            documentId
                            documentName
                            filenameExtension
                            uploadedAt
                          }
                          trackingNumber
                        }
                      }
                      submitter
                    }
                    requestedInformation {
                      __typename
                      requestedAt
                      requester
                    }
                    responder
                    status {
                      __typename
                      code
                      displayText
                    }
                    ... on ItemNotReceivedInquiry {
                      inquiryId
                      status {
                        __typename
                        ... on OrderInquiryOpen {
                          code
                          displayText
                        }
                        ... on OrderInquiryClosed {
                          code
                          displayText
                        }
                      }
                      createdAt
                      closedAt
                      initiator
                      responder
                      inquirers
                      lineItems {
                        inquiryLineItemId
                        quantity
                        orderLineItem {
                          orderLineItemId
                        }
                      }
                      sellerAvailableActions {
                        respondByAction {
                          respondAction {
                            __typename
                            code
                            displayText
                          }
                          responseDueAt
                        }
                        secondaryActions {
                          __typename
                          code
                          displayText
                        }
                      }
                    }
                  }
                  pagination {
                    nextCursor
                    previousCursor
                  }
                }
                ... on OrderInquiryInvalidDateRangeError {
                  errorCode
                  errorMessage
                }
                ... on OrderInquiryInvalidPageSizeError {
                  errorCode
                  errorMessage
                  maxAllowedPageSize
                  minAllowedPageSize
                  requestedPageSize
                }
                ... on OrderInquiryInvalidSearchInputError {
                  errorCode
                  errorMessage
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="SellerOrderInquiries",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return SellerOrderInquiries.model_validate(data)

    async def seller_order_returns(
        self,
        input: SellerOrderReturnsInput,
        scenario: ExchangeAmountScenario,
        **kwargs: Any,
    ) -> SellerOrderReturns:
        query = gql("""
            query SellerOrderReturns($input: SellerOrderReturnsInput!, $scenario: ExchangeAmountScenario!) {
              sellerOrderReturns(input: $input) {
                __typename
                ... on SellerOrderReturns {
                  orderReturns {
                    returnId
                    requester
                    requestedAt
                    closedAt
                    status {
                      __typename
                      code
                      displayText
                      ... on ReturnRequested {
                        code
                        displayText
                      }
                      ... on ReturnOpen {
                        code
                        displayText
                      }
                      ... on ReturnDeclined {
                        code
                        displayText
                      }
                      ... on ReturnCancelled {
                        code
                        displayText
                      }
                      ... on ReturnClosed {
                        code
                        displayText
                      }
                    }
                    returnLineItems {
                      returnLineItemId
                      requestedQuantity
                      returnReason {
                        __typename
                        code
                        displayText
                      }
                      returnNote
                      orderLineItem {
                        orderLineItemId
                      }
                      listingRestockTasks {
                        __typename
                        ... on PostPurchaseListingRelistTask {
                          relistStatus {
                            __typename
                            code
                            displayText
                          }
                          relistedListing {
                            __typename
                            ... on ListingReference {
                              listingId
                            }
                          }
                        }
                      }
                    }
                    returnNegotiation {
                      latestReturnOffer {
                        status {
                          __typename
                          code
                          displayText
                          ... on ReturnOfferPending {
                            code
                            displayText
                          }
                          ... on ReturnOfferAccepted {
                            code
                            displayText
                          }
                          ... on ReturnOfferDeclined {
                            code
                            displayText
                          }
                          ... on ReturnOfferExpired {
                            code
                            displayText
                          }
                        }
                        proposedTerm {
                          __typename
                          ... on KeepItemPartialRefundTerm {
                            refundAmount {
                              original {
                                value
                                currency
                              }
                              exchangeScenario(scenario: $scenario) {
                                __typename
                                ... on ExchangeAmount {
                                  amount {
                                    value
                                    currency
                                  }
                                  exchangeRate
                                  exchangeAt
                                }
                                ... on InvalidExchangeScenarioInputError {
                                  errorCode
                                  errorMessage
                                }
                              }
                            }
                            itemPriceRefundPercentage
                            itemShippingPriceWaived
                          }
                        }
                      }
                    }
                  }
                  pagination {
                    nextCursor
                    previousCursor
                  }
                }
                ... on ReturnActionNotPermittedError {
                  errorCode
                  errorMessage
                }
                ... on ReturnInvalidDateRangeError {
                  errorCode
                  errorMessage
                }
                ... on ReturnInvalidPageSizeError {
                  errorCode
                  errorMessage
                  maxAllowedPageSize
                  minAllowedPageSize
                  requestedPageSize
                }
                ... on ReturnInvalidSearchInputError {
                  errorCode
                  errorMessage
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input, "scenario": scenario}
        response = await self.execute(
            query=query,
            operation_name="SellerOrderReturns",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return SellerOrderReturns.model_validate(data)

    async def seller_return_preference(
        self, input: SellerReturnPreferenceInput, **kwargs: Any
    ) -> SellerReturnPreference:
        query = gql("""
            query SellerReturnPreference($input: SellerReturnPreferenceInput!) {
              sellerReturnPreference(input: $input) {
                __typename
                ... on SellerReturnPreferences {
                  listingMarketplace
                  rmaPreference {
                    preferenceStatus
                  }
                }
                ... on ReturnPreferenceNotFoundError {
                  errorCode
                  errorMessage
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="SellerReturnPreference",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return SellerReturnPreference.model_validate(data)

    async def send_order_inquiry_message(
        self, input: SendOrderInquiryMessageInput, **kwargs: Any
    ) -> SendOrderInquiryMessage:
        query = gql("""
            mutation SendOrderInquiryMessage($input: SendOrderInquiryMessageInput!) {
              sendOrderInquiryMessage(input: $input) {
                __typename
                ... on SendOrderInquiryMessageSuccess {
                  orderInquiry {
                    __typename
                    closedAt
                    createdAt
                    initiator
                    inquirers
                    inquiryId
                    providedInformation {
                      submittedAt
                      submittedInformation {
                        __typename
                        ... on OrderInquiryShipmentTracking {
                          shippingCarrier {
                            carrierCode
                            unsupportedCarrierName
                          }
                          trackingNumber
                        }
                        ... on OrderInquirySignatureConfirmation {
                          signatureConfirmationProof {
                            documentId
                            documentName
                            filenameExtension
                            uploadedAt
                          }
                          trackingNumber
                        }
                      }
                      submitter
                    }
                    requestedInformation {
                      __typename
                      requestedAt
                      requester
                    }
                    responder
                    status {
                      __typename
                      code
                      displayText
                    }
                    ... on ItemNotReceivedInquiry {
                      inquiryId
                      status {
                        __typename
                        ... on OrderInquiryOpen {
                          code
                          displayText
                        }
                        ... on OrderInquiryClosed {
                          code
                          displayText
                        }
                      }
                      createdAt
                      closedAt
                      initiator
                      responder
                      inquirers
                      lineItems {
                        inquiryLineItemId
                        quantity
                        orderLineItem {
                          orderLineItemId
                        }
                      }
                      sellerAvailableActions {
                        respondByAction {
                          respondAction {
                            __typename
                            code
                            displayText
                          }
                          responseDueAt
                        }
                        secondaryActions {
                          __typename
                          code
                          displayText
                        }
                      }
                      requestedInformation {
                        __typename
                        ... on ShipmentTrackingInformationRequested {
                          requester
                          requestedAt
                        }
                        ... on SignatureConfirmationRequested {
                          requester
                          requestedAt
                        }
                      }
                      providedInformation {
                        submitter
                        submittedAt
                        submittedInformation {
                          __typename
                          ... on OrderInquiryShipmentTracking {
                            trackingNumber
                            shippingCarrier {
                              carrierCode
                              unsupportedCarrierName
                            }
                          }
                          ... on OrderInquirySignatureConfirmation {
                            trackingNumber
                            signatureConfirmationProof {
                              documentId
                              filenameExtension
                              documentName
                              uploadedAt
                            }
                          }
                        }
                      }
                      cases {
                        caseId
                        status {
                          __typename
                          ... on PostPurchaseCaseOpen {
                            code
                            displayText
                          }
                          ... on PostPurchaseCaseClosed {
                            code
                            displayText
                          }
                        }
                        reason {
                          __typename
                          code
                          displayText
                        }
                      }
                      refunds {
                        refundId
                      }
                    }
                  }
                }
                ... on OrderInquiryNotFoundError {
                  errorCode
                  errorMessage
                  inquiryId
                }
                ... on OrderInquiryActionNotPermittedError {
                  errorCode
                  errorMessage
                  availableActions {
                    __typename
                    code
                    displayText
                  }
                }
                ... on SendOrderInquiryMessageInputValidationError {
                  errorCode
                  errorMessage
                  violations {
                    __typename
                    code
                    displayMessage
                  }
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="SendOrderInquiryMessage",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return SendOrderInquiryMessage.model_validate(data)

    async def send_return_message(
        self, input: SendReturnMessageInput, **kwargs: Any
    ) -> SendReturnMessage:
        query = gql("""
            mutation SendReturnMessage($input: SendReturnMessageInput!) {
              sendReturnMessage(input: $input) {
                __typename
                ... on OrderReturn {
                  returnId
                  status {
                    __typename
                    code
                    displayText
                    ... on ReturnRequested {
                      code
                      displayText
                    }
                    ... on ReturnOpen {
                      code
                      displayText
                    }
                    ... on ReturnDeclined {
                      code
                      displayText
                    }
                    ... on ReturnCancelled {
                      code
                      displayText
                    }
                    ... on ReturnClosed {
                      code
                      displayText
                    }
                  }
                  closedAt
                  requester
                  requestedAt
                }
                ... on ReturnNotFoundError {
                  errorCode
                  errorMessage
                  requestedReturnId
                }
                ... on ReturnActionNotPermittedError {
                  errorCode
                  errorMessage
                  availableActions {
                    __typename
                    code
                    displayText
                  }
                }
                ... on SendReturnMessageInputValidationError {
                  errorCode
                  errorMessage
                  violations {
                    __typename
                    code
                    displayMessage
                    ... on ReturnNoteViolation {
                      code
                      displayMessage
                      exceededLength
                      constraint {
                        characterLimit {
                          minLength
                          maxLength
                        }
                      }
                    }
                  }
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="SendReturnMessage",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return SendReturnMessage.model_validate(data)

    async def submit_order_inquiry_referral(
        self, input: SubmitOrderInquiryReferralInput, **kwargs: Any
    ) -> SubmitOrderInquiryReferral:
        query = gql("""
            mutation SubmitOrderInquiryReferral($input: SubmitOrderInquiryReferralInput!) {
              submitOrderInquiryReferral(input: $input) {
                __typename
                ... on SubmitOrderInquiryReferralSuccess {
                  orderInquiry {
                    __typename
                    closedAt
                    createdAt
                    initiator
                    inquirers
                    inquiryId
                    providedInformation {
                      submittedInformation {
                        __typename
                        ... on OrderInquiryShipmentTracking {
                          shippingCarrier {
                            carrierCode
                            unsupportedCarrierName
                          }
                          trackingNumber
                        }
                        ... on OrderInquirySignatureConfirmation {
                          signatureConfirmationProof {
                            documentId
                            documentName
                            filenameExtension
                            uploadedAt
                          }
                          trackingNumber
                        }
                      }
                      submittedAt
                      submitter
                    }
                    requestedInformation {
                      __typename
                      requestedAt
                      requester
                    }
                    responder
                    status {
                      __typename
                      code
                      displayText
                    }
                    ... on ItemNotReceivedInquiry {
                      inquiryId
                      status {
                        __typename
                        ... on OrderInquiryOpen {
                          code
                          displayText
                        }
                        ... on OrderInquiryClosed {
                          code
                          displayText
                        }
                      }
                      createdAt
                      closedAt
                      initiator
                      responder
                      inquirers
                      lineItems {
                        inquiryLineItemId
                        quantity
                        orderLineItem {
                          orderLineItemId
                        }
                      }
                      sellerAvailableActions {
                        respondByAction {
                          respondAction {
                            __typename
                            code
                            displayText
                          }
                          responseDueAt
                        }
                        secondaryActions {
                          __typename
                          code
                          displayText
                        }
                      }
                      cases {
                        caseId
                        status {
                          __typename
                          ... on PostPurchaseCaseOpen {
                            code
                            displayText
                          }
                          ... on PostPurchaseCaseClosed {
                            code
                            displayText
                          }
                        }
                        initiator
                        reason {
                          __typename
                          code
                          displayText
                        }
                      }
                      refunds {
                        refundId
                      }
                    }
                  }
                }
                ... on OrderInquiryActionNotPermittedError {
                  errorCode
                  errorMessage
                  availableActions {
                    __typename
                    code
                    displayText
                  }
                }
                ... on OrderInquiryNotFoundError {
                  inquiryId
                  errorCode
                  errorMessage
                }
                ... on SubmitOrderInquiryReferralInputValidationError {
                  errorCode
                  errorMessage
                  violations {
                    __typename
                    code
                    displayMessage
                  }
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="SubmitOrderInquiryReferral",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return SubmitOrderInquiryReferral.model_validate(data)

    async def submit_return_referral(
        self, input: SubmitReturnReferralInput, **kwargs: Any
    ) -> SubmitReturnReferral:
        query = gql("""
            mutation SubmitReturnReferral($input: SubmitReturnReferralInput!) {
              submitReturnReferral(input: $input) {
                __typename
                ... on OrderReturn {
                  returnId
                  status {
                    __typename
                    code
                    displayText
                    ... on ReturnRequested {
                      code
                      displayText
                    }
                    ... on ReturnOpen {
                      code
                      displayText
                    }
                    ... on ReturnDeclined {
                      code
                      displayText
                    }
                    ... on ReturnCancelled {
                      code
                      displayText
                    }
                    ... on ReturnClosed {
                      code
                      displayText
                    }
                  }
                  closedAt
                }
                ... on ReturnNotFoundError {
                  errorCode
                  errorMessage
                  requestedReturnId
                }
                ... on ReturnActionNotPermittedError {
                  errorCode
                  errorMessage
                  availableActions {
                    __typename
                    code
                    displayText
                  }
                }
                ... on SubmitReturnReferralInputValidationError {
                  errorCode
                  errorMessage
                  violations {
                    __typename
                    code
                    displayMessage
                    ... on ReturnReferralReasonViolation {
                      code
                      displayMessage
                      invalidReferralReason
                      constraint {
                        validReferralReasons {
                          __typename
                          ... on UnresponsiveTradingPartner {
                            code
                            displayText
                          }
                          ... on UnableToReachAgreement {
                            code
                            displayText
                          }
                          ... on RefundNotReceived {
                            code
                            displayText
                          }
                          ... on NoRefundForReturnShipping {
                            code
                            displayText
                          }
                          ... on ReturnedWrongItem {
                            code
                            displayText
                          }
                          ... on ReturnNotReceived {
                            code
                            displayText
                          }
                          ... on ReceivedEmptyBox {
                            code
                            displayText
                          }
                          ... on DamagedItemReturned {
                            code
                            displayText
                          }
                          ... on OtherReferralReason {
                            code
                            displayText
                          }
                        }
                      }
                    }
                  }
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="SubmitReturnReferral",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return SubmitReturnReferral.model_validate(data)

    async def update_seller_return_response_rule_condition(
        self, input: UpdateSellerReturnResponseRuleConditionInput, **kwargs: Any
    ) -> UpdateSellerReturnResponseRuleCondition:
        query = gql("""
            mutation UpdateSellerReturnResponseRuleCondition($input: UpdateSellerReturnResponseRuleConditionInput!) {
              updateSellerReturnResponseRuleCondition(input: $input) {
                __typename
                ... on ReturnResponseRule {
                  ruleId
                  name
                  priority
                  responseStrategy {
                    __typename
                    code
                    displayText
                  }
                  status {
                    __typename
                    code
                    displayText
                  }
                  conditionSet {
                    operator
                    conditions {
                      __typename
                      ... on ReturnRefundRangeCondition {
                        minRefundAmount {
                          value
                          currency
                        }
                        maxRefundAmount {
                          value
                          currency
                        }
                      }
                      ... on ReturnReasonCondition {
                        returnReasonList {
                          __typename
                          code
                          displayText
                        }
                      }
                      ... on ReturnItemCategoryCondition {
                        categories {
                          categoryId
                        }
                      }
                      ... on ReturnShipmentOriginCountryCondition {
                        returnShipmentOriginCountries
                      }
                      ... on ReturnItemLocationCountryCondition {
                        itemLocationCountries
                      }
                      ... on ReturnListingGroupCondition {
                        returnRuleListingGroupId
                      }
                    }
                  }
                }
                ... on ReturnRuleNameError {
                  errorCode
                  errorMessage
                  containsInvalidCharacters
                  duplicateRuleName
                  nameConstraint {
                    characterLimit {
                      minLength
                      maxLength
                    }
                    allowedPattern
                  }
                }
                ... on ReturnRuleInvalidConditionsError {
                  errorCode
                  errorMessage
                  ruleConditionViolation {
                    __typename
                    code
                    displayMessage
                  }
                }
                ... on ReturnRuleNotFoundError {
                  errorCode
                  errorMessage
                  requestedRuleId
                }
                ... on ReturnRuleFeatureNotEnabledError {
                  errorCode
                  errorMessage
                }
                ... on ReturnRuleMissingConditionError {
                  errorCode
                  errorMessage
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="UpdateSellerReturnResponseRuleCondition",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return UpdateSellerReturnResponseRuleCondition.model_validate(data)

    async def update_seller_return_response_rules_priorities(
        self, input: UpdateSellerReturnResponseRulesPrioritiesInput, **kwargs: Any
    ) -> UpdateSellerReturnResponseRulesPriorities:
        query = gql("""
            mutation UpdateSellerReturnResponseRulesPriorities($input: UpdateSellerReturnResponseRulesPrioritiesInput!) {
              updateSellerReturnResponseRulesPriorities(input: $input) {
                __typename
                ... on UpdateSellerReturnResponseRulesPrioritiesSuccess {
                  returnResponseRules {
                    ruleId
                    name
                    priority
                    status {
                      __typename
                      code
                      displayText
                    }
                    responseStrategy {
                      __typename
                      code
                      displayText
                    }
                    conditionSet {
                      operator
                      conditions {
                        __typename
                        ... on ReturnItemCategoryCondition {
                          categories {
                            categoryId
                          }
                        }
                        ... on ReturnItemLocationCountryCondition {
                          itemLocationCountries
                        }
                        ... on ReturnListingGroupCondition {
                          returnRuleListingGroupId
                        }
                        ... on ReturnReasonCondition {
                          returnReasonList {
                            __typename
                            code
                            displayText
                          }
                        }
                        ... on ReturnRefundRangeCondition {
                          maxRefundAmount {
                            currency
                            value
                          }
                          minRefundAmount {
                            currency
                            value
                          }
                        }
                        ... on ReturnShipmentOriginCountryCondition {
                          returnShipmentOriginCountries
                        }
                      }
                    }
                  }
                }
                ... on ReturnRuleMissingRuleIdsError {
                  errorCode
                  errorMessage
                  missingRuleIds
                }
                ... on ReturnRuleDuplicateRuleIdsError {
                  errorCode
                  errorMessage
                  duplicateRuleIds
                }
                ... on ReturnRuleInvalidRuleIdsError {
                  errorCode
                  errorMessage
                  invalidRuleIds
                }
                ... on ReturnRuleFeatureNotEnabledError {
                  errorCode
                  errorMessage
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="UpdateSellerReturnResponseRulesPriorities",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return UpdateSellerReturnResponseRulesPriorities.model_validate(data)

    async def update_seller_return_rule_status(
        self, input: UpdateSellerReturnRuleStatusInput, **kwargs: Any
    ) -> UpdateSellerReturnRuleStatus:
        query = gql("""
            mutation UpdateSellerReturnRuleStatus($input: UpdateSellerReturnRuleStatusInput!) {
              updateSellerReturnRuleStatus(input: $input) {
                __typename
                ... on ReturnToAddressRule {
                  ruleId
                  name
                  priority
                  status {
                    __typename
                    code
                    displayText
                  }
                  addressRoutingStrategy {
                    __typename
                    code
                    displayText
                    ... on ReturnToSpecificAddressStrategy {
                      code
                      displayText
                      returnAddress {
                        addressId
                        addressLine1
                        addressLine2
                        city
                        stateOrProvince
                        postalCode
                        countryCode
                      }
                    }
                    ... on ReturnToNearestSellerAddressStrategy {
                      code
                      displayText
                    }
                    ... on ReturnToOriginalShipFromAddressStrategy {
                      code
                      displayText
                    }
                  }
                  conditionSet {
                    conditions {
                      __typename
                      ... on ReturnItemCategoryCondition {
                        categories {
                          categoryId
                        }
                      }
                      ... on ReturnItemLocationCountryCondition {
                        itemLocationCountries
                      }
                      ... on ReturnListingGroupCondition {
                        returnRuleListingGroupId
                      }
                      ... on ReturnReasonCondition {
                        returnReasonList {
                          __typename
                          code
                          displayText
                        }
                      }
                      ... on ReturnRefundRangeCondition {
                        maxRefundAmount {
                          currency
                          value
                        }
                        minRefundAmount {
                          currency
                          value
                        }
                      }
                      ... on ReturnShipmentOriginCountryCondition {
                        returnShipmentOriginCountries
                      }
                    }
                    operator
                  }
                }
                ... on ReturnResponseRule {
                  ruleId
                  name
                  priority
                  status {
                    __typename
                    code
                    displayText
                  }
                  responseStrategy {
                    __typename
                    code
                    displayText
                  }
                  conditionSet {
                    conditions {
                      __typename
                      ... on ReturnItemCategoryCondition {
                        categories {
                          id
                        }
                      }
                      ... on ReturnItemLocationCountryCondition {
                        itemLocationCountries
                      }
                      ... on ReturnListingGroupCondition {
                        returnRuleListingGroupId
                      }
                      ... on ReturnReasonCondition {
                        returnReasonList {
                          __typename
                          code
                          displayText
                        }
                      }
                      ... on ReturnRefundRangeCondition {
                        maxRefundAmount {
                          currency
                          value
                        }
                        minRefundAmount {
                          currency
                          value
                        }
                      }
                      ... on ReturnShipmentOriginCountryCondition {
                        returnShipmentOriginCountries
                      }
                    }
                    operator
                  }
                }
                ... on ReturnRuleNotFoundError {
                  errorCode
                  errorMessage
                  requestedRuleId
                }
                ... on ReturnRuleStatusUpdateBlockedError {
                  errorCode
                  errorMessage
                  requestedRuleId
                }
                ... on ReturnRuleFeatureNotEnabledError {
                  errorCode
                  errorMessage
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="UpdateSellerReturnRuleStatus",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return UpdateSellerReturnRuleStatus.model_validate(data)

    async def update_seller_return_to_address_rule_condition(
        self, input: UpdateSellerReturnToAddressRuleConditionInput, **kwargs: Any
    ) -> UpdateSellerReturnToAddressRuleCondition:
        query = gql("""
            mutation UpdateSellerReturnToAddressRuleCondition($input: UpdateSellerReturnToAddressRuleConditionInput!) {
              updateSellerReturnToAddressRuleCondition(input: $input) {
                __typename
                ... on ReturnToAddressRule {
                  ruleId
                  name
                  priority
                  status {
                    __typename
                    code
                    displayText
                  }
                  addressRoutingStrategy {
                    __typename
                    code
                    displayText
                    ... on ReturnToSpecificAddressStrategy {
                      returnAddress {
                        addressLine1
                        city
                        stateOrProvince
                        postalCode
                        countryCode
                      }
                    }
                  }
                  conditionSet {
                    operator
                    conditions {
                      __typename
                      ... on ReturnShipmentOriginCountryCondition {
                        returnShipmentOriginCountries
                      }
                      ... on ReturnRefundRangeCondition {
                        minRefundAmount {
                          value
                          currency
                        }
                        maxRefundAmount {
                          value
                          currency
                        }
                      }
                      ... on ReturnReasonCondition {
                        returnReasonList {
                          __typename
                          code
                          displayText
                        }
                      }
                      ... on ReturnItemCategoryCondition {
                        categories {
                          categoryId
                        }
                      }
                      ... on ReturnListingGroupCondition {
                        returnRuleListingGroupId
                      }
                      ... on ReturnItemLocationCountryCondition {
                        itemLocationCountries
                      }
                    }
                  }
                }
                ... on ReturnRuleNotFoundError {
                  errorCode
                  errorMessage
                  requestedRuleId
                }
                ... on ReturnRuleInvalidConditionsError {
                  errorCode
                  errorMessage
                  ruleConditionViolation {
                    __typename
                    code
                    displayMessage
                  }
                }
                ... on ReturnRuleNameError {
                  errorCode
                  errorMessage
                  containsInvalidCharacters
                  duplicateRuleName
                  nameConstraint {
                    allowedPattern
                    characterLimit {
                      maxLength
                      minLength
                    }
                  }
                }
                ... on ReturnToAddressRequiredError {
                  errorCode
                  errorMessage
                  addressRoutingStrategy {
                    __typename
                    code
                    displayText
                  }
                }
                ... on ReturnRuleMissingConditionError {
                  errorCode
                  errorMessage
                }
                ... on ReturnRuleFeatureNotEnabledError {
                  errorCode
                  errorMessage
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="UpdateSellerReturnToAddressRuleCondition",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return UpdateSellerReturnToAddressRuleCondition.model_validate(data)

    async def update_seller_return_to_address_rules_priorities(
        self, input: UpdateSellerReturnToAddressRulesPrioritiesInput, **kwargs: Any
    ) -> UpdateSellerReturnToAddressRulesPriorities:
        query = gql("""
            mutation UpdateSellerReturnToAddressRulesPriorities($input: UpdateSellerReturnToAddressRulesPrioritiesInput!) {
              updateSellerReturnToAddressRulesPriorities(input: $input) {
                __typename
                ... on UpdateSellerReturnToAddressRulesPrioritiesSuccess {
                  returnToAddressRules {
                    ruleId
                    name
                    priority
                    status {
                      __typename
                      code
                      displayText
                    }
                    addressRoutingStrategy {
                      __typename
                      code
                      displayText
                      ... on ReturnToSpecificAddressStrategy {
                        code
                        displayText
                        returnAddress {
                          addressId
                          addressLine1
                          addressLine2
                          city
                          stateOrProvince
                          postalCode
                          countryCode
                        }
                      }
                      ... on ReturnToNearestSellerAddressStrategy {
                        code
                        displayText
                      }
                      ... on ReturnToOriginalShipFromAddressStrategy {
                        code
                        displayText
                      }
                    }
                    conditionSet {
                      operator
                      conditions {
                        __typename
                        ... on ReturnItemCategoryCondition {
                          categories {
                            categoryId
                          }
                        }
                        ... on ReturnItemLocationCountryCondition {
                          itemLocationCountries
                        }
                        ... on ReturnListingGroupCondition {
                          returnRuleListingGroupId
                        }
                        ... on ReturnReasonCondition {
                          returnReasonList {
                            __typename
                            displayText
                            code
                          }
                        }
                        ... on ReturnRefundRangeCondition {
                          maxRefundAmount {
                            currency
                            value
                          }
                          minRefundAmount {
                            currency
                            value
                          }
                        }
                        ... on ReturnShipmentOriginCountryCondition {
                          returnShipmentOriginCountries
                        }
                      }
                    }
                  }
                }
                ... on ReturnRuleMissingRuleIdsError {
                  errorCode
                  errorMessage
                  missingRuleIds
                }
                ... on ReturnRuleDuplicateRuleIdsError {
                  errorCode
                  errorMessage
                  duplicateRuleIds
                }
                ... on ReturnRuleInvalidRuleIdsError {
                  errorCode
                  errorMessage
                  invalidRuleIds
                }
                ... on ReturnRuleFeatureNotEnabledError {
                  errorCode
                  errorMessage
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="UpdateSellerReturnToAddressRulesPriorities",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return UpdateSellerReturnToAddressRulesPriorities.model_validate(data)

    async def update_seller_rma_preference(
        self, input: UpdateSellerRmaPreferenceInput, **kwargs: Any
    ) -> UpdateSellerRmaPreference:
        query = gql("""
            mutation UpdateSellerRmaPreference($input: UpdateSellerRmaPreferenceInput!) {
              updateSellerRmaPreference(input: $input) {
                __typename
                ... on SellerReturnPreferences {
                  listingMarketplace
                  rmaPreference {
                    preferenceStatus
                  }
                }
                ... on ReturnPreferenceNotFoundError {
                  errorCode
                  errorMessage
                }
              }
            }
            """)
        variables: dict[str, object] = {"input": input}
        response = await self.execute(
            query=query,
            operation_name="UpdateSellerRmaPreference",
            variables=variables,
            **kwargs,
        )
        data = self.get_data(response)
        return UpdateSellerRmaPreference.model_validate(data)
