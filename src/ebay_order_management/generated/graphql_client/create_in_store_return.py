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

from typing import Annotated, Literal, Optional, Union

from pydantic import Field

from .base_model import BaseModel
from .enums import PostPurchaseActorRole, PostPurchaseCaseDecisionFavor


class CreateInStoreReturn(BaseModel):
    create_in_store_return: Union[
        "CreateInStoreReturnCreateInStoreReturnCreateInStoreReturnInputValidationError",
        "CreateInStoreReturnCreateInStoreReturnMultipleLineItemReturnNotSupportedError",
        "CreateInStoreReturnCreateInStoreReturnOrderLineItemNotFoundError",
        "CreateInStoreReturnCreateInStoreReturnOrderReturn",
        "CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedError",
        "CreateInStoreReturnCreateInStoreReturnReturnRequestLineItemRequiredError",
    ] = Field(alias="createInStoreReturn", discriminator="typename__")


class CreateInStoreReturnCreateInStoreReturnCreateInStoreReturnInputValidationError(
    BaseModel
):
    typename__: Literal["CreateInStoreReturnInputValidationError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    violations: list[
        "CreateInStoreReturnCreateInStoreReturnCreateInStoreReturnInputValidationErrorViolations"
    ]


class CreateInStoreReturnCreateInStoreReturnCreateInStoreReturnInputValidationErrorViolations(
    BaseModel
):
    typename__: Literal["CreateInStoreReturnInputViolation", "ReturnNoteViolation"] = (
        Field(alias="__typename")
    )
    code: str
    display_message: str = Field(alias="displayMessage")


class CreateInStoreReturnCreateInStoreReturnMultipleLineItemReturnNotSupportedError(
    BaseModel
):
    typename__: Literal["MultipleLineItemReturnNotSupportedError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    max_allowed: int = Field(alias="maxAllowed")


class CreateInStoreReturnCreateInStoreReturnOrderLineItemNotFoundError(BaseModel):
    typename__: Literal["OrderLineItemNotFoundError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    requested_line_item_ids: list[str] = Field(alias="requestedLineItemIds")


class CreateInStoreReturnCreateInStoreReturnOrderReturn(BaseModel):
    typename__: Literal["OrderReturn"] = Field(alias="__typename")
    return_id: str = Field(alias="returnId")
    status: Union[
        "CreateInStoreReturnCreateInStoreReturnOrderReturnStatusReturnStatus",
        "CreateInStoreReturnCreateInStoreReturnOrderReturnStatusReturnCancelled",
        "CreateInStoreReturnCreateInStoreReturnOrderReturnStatusReturnClosed",
        "CreateInStoreReturnCreateInStoreReturnOrderReturnStatusReturnDeclined",
        "CreateInStoreReturnCreateInStoreReturnOrderReturnStatusReturnOpen",
        "CreateInStoreReturnCreateInStoreReturnOrderReturnStatusReturnRequested",
    ] = Field(discriminator="typename__")
    closed_at: Optional[str] = Field(alias="closedAt")
    requester: PostPurchaseActorRole
    requested_at: str = Field(alias="requestedAt")
    seller_available_actions: Optional[
        "CreateInStoreReturnCreateInStoreReturnOrderReturnSellerAvailableActions"
    ] = Field(alias="sellerAvailableActions")
    refunds: Optional[list["CreateInStoreReturnCreateInStoreReturnOrderReturnRefunds"]]
    cases: Optional[list["CreateInStoreReturnCreateInStoreReturnOrderReturnCases"]]


class CreateInStoreReturnCreateInStoreReturnOrderReturnStatusReturnStatus(BaseModel):
    typename__: Literal["ReturnStatus"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class CreateInStoreReturnCreateInStoreReturnOrderReturnStatusReturnCancelled(BaseModel):
    typename__: Literal["ReturnCancelled"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class CreateInStoreReturnCreateInStoreReturnOrderReturnStatusReturnClosed(BaseModel):
    typename__: Literal["ReturnClosed"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class CreateInStoreReturnCreateInStoreReturnOrderReturnStatusReturnDeclined(BaseModel):
    typename__: Literal["ReturnDeclined"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class CreateInStoreReturnCreateInStoreReturnOrderReturnStatusReturnOpen(BaseModel):
    typename__: Literal["ReturnOpen"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class CreateInStoreReturnCreateInStoreReturnOrderReturnStatusReturnRequested(BaseModel):
    typename__: Literal["ReturnRequested"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class CreateInStoreReturnCreateInStoreReturnOrderReturnSellerAvailableActions(
    BaseModel
):
    respond_by_action: Optional[
        "CreateInStoreReturnCreateInStoreReturnOrderReturnSellerAvailableActionsRespondByAction"
    ] = Field(alias="respondByAction")
    secondary_actions: Optional[
        list[
            "CreateInStoreReturnCreateInStoreReturnOrderReturnSellerAvailableActionsSecondaryActions"
        ]
    ] = Field(alias="secondaryActions")


class CreateInStoreReturnCreateInStoreReturnOrderReturnSellerAvailableActionsRespondByAction(
    BaseModel
):
    respond_action: "CreateInStoreReturnCreateInStoreReturnOrderReturnSellerAvailableActionsRespondByActionRespondAction" = Field(
        alias="respondAction"
    )
    response_due_at: str = Field(alias="responseDueAt")


class CreateInStoreReturnCreateInStoreReturnOrderReturnSellerAvailableActionsRespondByActionRespondAction(
    BaseModel
):
    typename__: Literal[
        "ApproveReturnAction",
        "DeclineReturnAction",
        "NegotiateOnReturnAction",
        "ProcessReturnRefundAction",
        "ProvideRmaNumberReturnAction",
        "ProvideShipmentInfoReturnAction",
        "RecordReturnReceivedAction",
        "ReturnAction",
        "ReturnReferralAction",
        "SendMessageReturnAction",
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class CreateInStoreReturnCreateInStoreReturnOrderReturnSellerAvailableActionsSecondaryActions(
    BaseModel
):
    typename__: Literal[
        "ApproveReturnAction",
        "DeclineReturnAction",
        "NegotiateOnReturnAction",
        "ProcessReturnRefundAction",
        "ProvideRmaNumberReturnAction",
        "ProvideShipmentInfoReturnAction",
        "RecordReturnReceivedAction",
        "ReturnAction",
        "ReturnReferralAction",
        "SendMessageReturnAction",
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class CreateInStoreReturnCreateInStoreReturnOrderReturnRefunds(BaseModel):
    refund_id: str = Field(alias="refundId")


class CreateInStoreReturnCreateInStoreReturnOrderReturnCases(BaseModel):
    case_id: str = Field(alias="caseId")
    status: "CreateInStoreReturnCreateInStoreReturnOrderReturnCasesStatus"
    reason: "CreateInStoreReturnCreateInStoreReturnOrderReturnCasesReason"
    latest_decision: Optional[
        "CreateInStoreReturnCreateInStoreReturnOrderReturnCasesLatestDecision"
    ] = Field(alias="latestDecision")
    initiator: PostPurchaseActorRole


class CreateInStoreReturnCreateInStoreReturnOrderReturnCasesStatus(BaseModel):
    typename__: Literal[
        "PostPurchaseCaseClosed",
        "PostPurchaseCaseOnHold",
        "PostPurchaseCaseOpen",
        "PostPurchaseCaseStatus",
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class CreateInStoreReturnCreateInStoreReturnOrderReturnCasesReason(BaseModel):
    typename__: Literal[
        "BuyerConfirmedDelivery",
        "ConfirmedDelivery",
        "DamagedItemReturned",
        "HeldAtCustoms",
        "NoRefundForReturnShipping",
        "OtherReferral",
        "OtherReferralReason",
        "PostPurchaseCaseReferralReason",
        "ReceivedEmptyBox",
        "RefundNotReceived",
        "RefundedBuyer",
        "ReplacementSent",
        "ReturnNotReceived",
        "ReturnedWrongItem",
        "SellerConfirmedShipment",
        "UnableToReachAgreement",
        "UnresponsiveTradingPartner",
    ] = Field(alias="__typename")
    display_text: str = Field(alias="displayText")
    code: str


class CreateInStoreReturnCreateInStoreReturnOrderReturnCasesLatestDecision(BaseModel):
    decided_at: str = Field(alias="decidedAt")
    decision_id: str = Field(alias="decisionId")
    in_favor_of: PostPurchaseCaseDecisionFavor = Field(alias="inFavorOf")
    note: Optional[str]
    outcomes: list[
        "CreateInStoreReturnCreateInStoreReturnOrderReturnCasesLatestDecisionOutcomes"
    ]
    review_request: Optional[
        "CreateInStoreReturnCreateInStoreReturnOrderReturnCasesLatestDecisionReviewRequest"
    ] = Field(alias="reviewRequest")


class CreateInStoreReturnCreateInStoreReturnOrderReturnCasesLatestDecisionOutcomes(
    BaseModel
):
    typename__: Literal[
        "CreditSellerForRefundChargeDecisionOutcome",
        "PostPurchaseCaseDecisionOutcome",
        "RefundDecisionOutcome",
        "UpholdPreviousDecisionOutcome",
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class CreateInStoreReturnCreateInStoreReturnOrderReturnCasesLatestDecisionReviewRequest(
    BaseModel
):
    reason: "CreateInStoreReturnCreateInStoreReturnOrderReturnCasesLatestDecisionReviewRequestReason"
    requested_at: str = Field(alias="requestedAt")
    requester: PostPurchaseActorRole
    requester_note: Optional[str] = Field(alias="requesterNote")


class CreateInStoreReturnCreateInStoreReturnOrderReturnCasesLatestDecisionReviewRequestReason(
    BaseModel
):
    typename__: Literal[
        "BuyerConfirmedDelivery",
        "ConfirmedDelivery",
        "DamagedItemReturned",
        "HeldAtCustoms",
        "NoRefundForReturnShipping",
        "OtherReferral",
        "OtherReferralReason",
        "PostPurchaseCaseReferralReason",
        "ReceivedEmptyBox",
        "RefundNotReceived",
        "RefundedBuyer",
        "ReplacementSent",
        "ReturnNotReceived",
        "ReturnedWrongItem",
        "SellerConfirmedShipment",
        "UnableToReachAgreement",
        "UnresponsiveTradingPartner",
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedError(BaseModel):
    typename__: Literal["ReturnCreationNotAllowedError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    return_ineligibility_reasons: list[
        Annotated[
            Union[
                "CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnCreationIneligibilityReason",
                "CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleCancellationExists",
                "CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleInStoreReturnNotSupported",
                "CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleInquiryExists",
                "CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligiblePaymentDisputeExists",
                "CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleQuantityExceeded",
                "CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleReasonNotAllowed",
                "CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleRefundIssued",
                "CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleReturnExists",
                "CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleReturnNotAccepted",
                "CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleReturnWindowElapsed",
                "CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleTooEarly",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="returnIneligibilityReasons")


class CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnCreationIneligibilityReason(
    BaseModel
):
    typename__: Literal["ReturnCreationIneligibilityReason"] = Field(alias="__typename")
    code: str
    display_message: str = Field(alias="displayMessage")
    order_line_item: "CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnCreationIneligibilityReasonOrderLineItem" = Field(
        alias="orderLineItem"
    )


class CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnCreationIneligibilityReasonOrderLineItem(
    BaseModel
):
    order_line_item_id: str = Field(alias="orderLineItemId")
    buyer_notes: Optional[str] = Field(alias="buyerNotes")
    created_at: str = Field(alias="createdAt")
    updated_at: str = Field(alias="updatedAt")


class CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleCancellationExists(
    BaseModel
):
    typename__: Literal["ReturnIneligibleCancellationExists"] = Field(
        alias="__typename"
    )
    code: str
    display_message: str = Field(alias="displayMessage")
    order_line_item: "CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleCancellationExistsOrderLineItem" = Field(
        alias="orderLineItem"
    )
    code: str
    display_message: str = Field(alias="displayMessage")
    order_line_item: "CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleCancellationExistsOrderLineItem" = Field(
        alias="orderLineItem"
    )


class CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleCancellationExistsOrderLineItem(
    BaseModel
):
    order_line_item_id: str = Field(alias="orderLineItemId")
    buyer_notes: Optional[str] = Field(alias="buyerNotes")
    created_at: str = Field(alias="createdAt")
    updated_at: str = Field(alias="updatedAt")


class CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleInStoreReturnNotSupported(
    BaseModel
):
    typename__: Literal["ReturnIneligibleInStoreReturnNotSupported"] = Field(
        alias="__typename"
    )
    code: str
    display_message: str = Field(alias="displayMessage")
    order_line_item: "CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleInStoreReturnNotSupportedOrderLineItem" = Field(
        alias="orderLineItem"
    )
    code: str
    display_message: str = Field(alias="displayMessage")
    order_line_item: "CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleInStoreReturnNotSupportedOrderLineItem" = Field(
        alias="orderLineItem"
    )


class CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleInStoreReturnNotSupportedOrderLineItem(
    BaseModel
):
    order_line_item_id: str = Field(alias="orderLineItemId")
    buyer_notes: Optional[str] = Field(alias="buyerNotes")
    created_at: str = Field(alias="createdAt")
    updated_at: str = Field(alias="updatedAt")


class CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleInquiryExists(
    BaseModel
):
    typename__: Literal["ReturnIneligibleInquiryExists"] = Field(alias="__typename")
    code: str
    display_message: str = Field(alias="displayMessage")
    order_line_item: "CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleInquiryExistsOrderLineItem" = Field(
        alias="orderLineItem"
    )
    code: str
    display_message: str = Field(alias="displayMessage")
    order_line_item: "CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleInquiryExistsOrderLineItem" = Field(
        alias="orderLineItem"
    )


class CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleInquiryExistsOrderLineItem(
    BaseModel
):
    order_line_item_id: str = Field(alias="orderLineItemId")
    buyer_notes: Optional[str] = Field(alias="buyerNotes")
    created_at: str = Field(alias="createdAt")
    updated_at: str = Field(alias="updatedAt")


class CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligiblePaymentDisputeExists(
    BaseModel
):
    typename__: Literal["ReturnIneligiblePaymentDisputeExists"] = Field(
        alias="__typename"
    )
    code: str
    display_message: str = Field(alias="displayMessage")
    order_line_item: "CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligiblePaymentDisputeExistsOrderLineItem" = Field(
        alias="orderLineItem"
    )
    code: str
    display_message: str = Field(alias="displayMessage")
    order_line_item: "CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligiblePaymentDisputeExistsOrderLineItem" = Field(
        alias="orderLineItem"
    )


class CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligiblePaymentDisputeExistsOrderLineItem(
    BaseModel
):
    order_line_item_id: str = Field(alias="orderLineItemId")
    buyer_notes: Optional[str] = Field(alias="buyerNotes")
    created_at: str = Field(alias="createdAt")
    updated_at: str = Field(alias="updatedAt")


class CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleQuantityExceeded(
    BaseModel
):
    typename__: Literal["ReturnIneligibleQuantityExceeded"] = Field(alias="__typename")
    code: str
    display_message: str = Field(alias="displayMessage")
    order_line_item: "CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleQuantityExceededOrderLineItem" = Field(
        alias="orderLineItem"
    )
    code: str
    display_message: str = Field(alias="displayMessage")
    order_line_item: "CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleQuantityExceededOrderLineItem" = Field(
        alias="orderLineItem"
    )
    requested_quantity: int = Field(alias="requestedQuantity")
    returnable_quantity: int = Field(alias="returnableQuantity")


class CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleQuantityExceededOrderLineItem(
    BaseModel
):
    order_line_item_id: str = Field(alias="orderLineItemId")
    buyer_notes: Optional[str] = Field(alias="buyerNotes")
    created_at: str = Field(alias="createdAt")
    updated_at: str = Field(alias="updatedAt")


class CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleReasonNotAllowed(
    BaseModel
):
    typename__: Literal["ReturnIneligibleReasonNotAllowed"] = Field(alias="__typename")
    code: str
    display_message: str = Field(alias="displayMessage")
    order_line_item: "CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleReasonNotAllowedOrderLineItem" = Field(
        alias="orderLineItem"
    )
    code: str
    display_message: str = Field(alias="displayMessage")
    order_line_item: "CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleReasonNotAllowedOrderLineItem" = Field(
        alias="orderLineItem"
    )
    allowed_reasons: list[
        "CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleReasonNotAllowedAllowedReasons"
    ] = Field(alias="allowedReasons")


class CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleReasonNotAllowedOrderLineItem(
    BaseModel
):
    order_line_item_id: str = Field(alias="orderLineItemId")
    buyer_notes: Optional[str] = Field(alias="buyerNotes")
    created_at: str = Field(alias="createdAt")
    updated_at: str = Field(alias="updatedAt")


class CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleReasonNotAllowedAllowedReasons(
    BaseModel
):
    typename__: Literal[
        "Counterfeit",
        "DamagedItemReceived",
        "Defective",
        "DidNotLikeItem",
        "FitCompatibilityIssue",
        "FoundBetterPrice",
        "ItemMiscategorized",
        "ItemNotPickedUp",
        "MissingParts",
        "NoLongerNeedItem",
        "NotAsDescribed",
        "OrderedAccidentally",
        "OrderedWrongSize",
        "OtherReturnReason",
        "ReturnReason",
        "ReturnReasonUndisclosed",
        "WrongItemReceived",
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleRefundIssued(
    BaseModel
):
    typename__: Literal["ReturnIneligibleRefundIssued"] = Field(alias="__typename")
    code: str
    display_message: str = Field(alias="displayMessage")
    order_line_item: "CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleRefundIssuedOrderLineItem" = Field(
        alias="orderLineItem"
    )
    code: str
    display_message: str = Field(alias="displayMessage")
    order_line_item: "CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleRefundIssuedOrderLineItem" = Field(
        alias="orderLineItem"
    )


class CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleRefundIssuedOrderLineItem(
    BaseModel
):
    order_line_item_id: str = Field(alias="orderLineItemId")
    buyer_notes: Optional[str] = Field(alias="buyerNotes")
    created_at: str = Field(alias="createdAt")
    updated_at: str = Field(alias="updatedAt")


class CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleReturnExists(
    BaseModel
):
    typename__: Literal["ReturnIneligibleReturnExists"] = Field(alias="__typename")
    code: str
    display_message: str = Field(alias="displayMessage")
    order_line_item: "CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleReturnExistsOrderLineItem" = Field(
        alias="orderLineItem"
    )
    code: str
    display_message: str = Field(alias="displayMessage")
    order_line_item: "CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleReturnExistsOrderLineItem" = Field(
        alias="orderLineItem"
    )


class CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleReturnExistsOrderLineItem(
    BaseModel
):
    order_line_item_id: str = Field(alias="orderLineItemId")
    buyer_notes: Optional[str] = Field(alias="buyerNotes")
    created_at: str = Field(alias="createdAt")
    updated_at: str = Field(alias="updatedAt")


class CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleReturnNotAccepted(
    BaseModel
):
    typename__: Literal["ReturnIneligibleReturnNotAccepted"] = Field(alias="__typename")
    code: str
    display_message: str = Field(alias="displayMessage")
    order_line_item: "CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleReturnNotAcceptedOrderLineItem" = Field(
        alias="orderLineItem"
    )
    code: str
    display_message: str = Field(alias="displayMessage")
    order_line_item: "CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleReturnNotAcceptedOrderLineItem" = Field(
        alias="orderLineItem"
    )


class CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleReturnNotAcceptedOrderLineItem(
    BaseModel
):
    order_line_item_id: str = Field(alias="orderLineItemId")
    buyer_notes: Optional[str] = Field(alias="buyerNotes")
    created_at: str = Field(alias="createdAt")
    updated_at: str = Field(alias="updatedAt")


class CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleReturnWindowElapsed(
    BaseModel
):
    typename__: Literal["ReturnIneligibleReturnWindowElapsed"] = Field(
        alias="__typename"
    )
    code: str
    display_message: str = Field(alias="displayMessage")
    order_line_item: "CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleReturnWindowElapsedOrderLineItem" = Field(
        alias="orderLineItem"
    )
    code: str
    display_message: str = Field(alias="displayMessage")
    order_line_item: "CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleReturnWindowElapsedOrderLineItem" = Field(
        alias="orderLineItem"
    )


class CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleReturnWindowElapsedOrderLineItem(
    BaseModel
):
    order_line_item_id: str = Field(alias="orderLineItemId")
    buyer_notes: Optional[str] = Field(alias="buyerNotes")
    created_at: str = Field(alias="createdAt")
    updated_at: str = Field(alias="updatedAt")


class CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleTooEarly(
    BaseModel
):
    typename__: Literal["ReturnIneligibleTooEarly"] = Field(alias="__typename")
    code: str
    display_message: str = Field(alias="displayMessage")
    order_line_item: "CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleTooEarlyOrderLineItem" = Field(
        alias="orderLineItem"
    )
    code: str
    display_message: str = Field(alias="displayMessage")
    order_line_item: "CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleTooEarlyOrderLineItem" = Field(
        alias="orderLineItem"
    )


class CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleTooEarlyOrderLineItem(
    BaseModel
):
    order_line_item_id: str = Field(alias="orderLineItemId")
    buyer_notes: Optional[str] = Field(alias="buyerNotes")
    created_at: str = Field(alias="createdAt")
    updated_at: str = Field(alias="updatedAt")


class CreateInStoreReturnCreateInStoreReturnReturnRequestLineItemRequiredError(
    BaseModel
):
    typename__: Literal["ReturnRequestLineItemRequiredError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


CreateInStoreReturn.model_rebuild()
CreateInStoreReturnCreateInStoreReturnCreateInStoreReturnInputValidationError.model_rebuild()
CreateInStoreReturnCreateInStoreReturnOrderReturn.model_rebuild()
CreateInStoreReturnCreateInStoreReturnOrderReturnSellerAvailableActions.model_rebuild()
CreateInStoreReturnCreateInStoreReturnOrderReturnSellerAvailableActionsRespondByAction.model_rebuild()
CreateInStoreReturnCreateInStoreReturnOrderReturnCases.model_rebuild()
CreateInStoreReturnCreateInStoreReturnOrderReturnCasesLatestDecision.model_rebuild()
CreateInStoreReturnCreateInStoreReturnOrderReturnCasesLatestDecisionReviewRequest.model_rebuild()
CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedError.model_rebuild()
CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnCreationIneligibilityReason.model_rebuild()
CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleCancellationExists.model_rebuild()
CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleInStoreReturnNotSupported.model_rebuild()
CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleInquiryExists.model_rebuild()
CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligiblePaymentDisputeExists.model_rebuild()
CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleQuantityExceeded.model_rebuild()
CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleReasonNotAllowed.model_rebuild()
CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleRefundIssued.model_rebuild()
CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleReturnExists.model_rebuild()
CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleReturnNotAccepted.model_rebuild()
CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleReturnWindowElapsed.model_rebuild()
CreateInStoreReturnCreateInStoreReturnReturnCreationNotAllowedErrorReturnIneligibilityReasonsReturnIneligibleTooEarly.model_rebuild()
