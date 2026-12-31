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
from .enums import CurrencyAlpha3Code


class ProposeKeepItemWithPartialRefund(BaseModel):
    propose_keep_item_with_partial_refund: Union[
        "ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundMultipleRefundTermsNotAllowedError",
        "ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturn",
        "ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundInputValidationError",
        "ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundReturnActionNotPermittedError",
        "ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundReturnLineItemNotFoundError",
        "ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundReturnNotFoundError",
        "ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundReturnRefundTermsRequiredError",
    ] = Field(alias="proposeKeepItemWithPartialRefund", discriminator="typename__")


class ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundMultipleRefundTermsNotAllowedError(
    BaseModel
):
    typename__: Literal["MultipleRefundTermsNotAllowedError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    max_allowed: int = Field(alias="maxAllowed")
    provided_count: int = Field(alias="providedCount")


class ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturn(
    BaseModel
):
    typename__: Literal["OrderReturn"] = Field(alias="__typename")
    return_id: str = Field(alias="returnId")
    status: Union[
        "ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnStatusReturnStatus",
        "ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnStatusReturnCancelled",
        "ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnStatusReturnClosed",
        "ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnStatusReturnDeclined",
        "ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnStatusReturnOpen",
        "ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnStatusReturnRequested",
    ] = Field(discriminator="typename__")
    return_negotiation: Optional[
        "ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnReturnNegotiation"
    ] = Field(alias="returnNegotiation")


class ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnStatusReturnStatus(
    BaseModel
):
    typename__: Literal["ReturnStatus"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnStatusReturnCancelled(
    BaseModel
):
    typename__: Literal["ReturnCancelled"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnStatusReturnClosed(
    BaseModel
):
    typename__: Literal["ReturnClosed"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnStatusReturnDeclined(
    BaseModel
):
    typename__: Literal["ReturnDeclined"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnStatusReturnOpen(
    BaseModel
):
    typename__: Literal["ReturnOpen"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnStatusReturnRequested(
    BaseModel
):
    typename__: Literal["ReturnRequested"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnReturnNegotiation(
    BaseModel
):
    latest_return_offer: "ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnReturnNegotiationLatestReturnOffer" = Field(
        alias="latestReturnOffer"
    )


class ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnReturnNegotiationLatestReturnOffer(
    BaseModel
):
    status: Union[
        "ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnReturnNegotiationLatestReturnOfferStatusReturnOfferStatus",
        "ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnReturnNegotiationLatestReturnOfferStatusReturnOfferAccepted",
        "ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnReturnNegotiationLatestReturnOfferStatusReturnOfferDeclined",
        "ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnReturnNegotiationLatestReturnOfferStatusReturnOfferExpired",
        "ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnReturnNegotiationLatestReturnOfferStatusReturnOfferPending",
    ] = Field(discriminator="typename__")
    proposed_term: list[
        Annotated[
            Union[
                "ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTerm",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="proposedTerm")


class ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnReturnNegotiationLatestReturnOfferStatusReturnOfferStatus(
    BaseModel
):
    typename__: Literal["ReturnOfferStatus"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnReturnNegotiationLatestReturnOfferStatusReturnOfferAccepted(
    BaseModel
):
    typename__: Literal["ReturnOfferAccepted"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnReturnNegotiationLatestReturnOfferStatusReturnOfferDeclined(
    BaseModel
):
    typename__: Literal["ReturnOfferDeclined"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnReturnNegotiationLatestReturnOfferStatusReturnOfferExpired(
    BaseModel
):
    typename__: Literal["ReturnOfferExpired"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnReturnNegotiationLatestReturnOfferStatusReturnOfferPending(
    BaseModel
):
    typename__: Literal["ReturnOfferPending"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTerm(
    BaseModel
):
    typename__: Literal["KeepItemPartialRefundTerm"] = Field(alias="__typename")
    refund_amount: "ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermRefundAmount" = Field(
        alias="refundAmount"
    )
    item_price_refund_percentage: Optional[int] = Field(
        alias="itemPriceRefundPercentage"
    )
    item_shipping_price_waived: Optional[bool] = Field(alias="itemShippingPriceWaived")
    return_line_item: "ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermReturnLineItem" = Field(
        alias="returnLineItem"
    )


class ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermRefundAmount(
    BaseModel
):
    original: "ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermRefundAmountOriginal"
    exchange_scenario: Optional[
        Annotated[
            Union[
                "ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermRefundAmountExchangeScenarioExchangeAmount",
                "ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermRefundAmountExchangeScenarioInvalidExchangeScenarioInputError",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="exchangeScenario")


class ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermRefundAmountOriginal(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermRefundAmountExchangeScenarioExchangeAmount(
    BaseModel
):
    typename__: Literal["ExchangeAmount"] = Field(alias="__typename")
    amount: "ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermRefundAmountExchangeScenarioExchangeAmountAmount"
    exchange_rate: Optional[str] = Field(alias="exchangeRate")
    exchange_at: Optional[str] = Field(alias="exchangeAt")


class ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermRefundAmountExchangeScenarioExchangeAmountAmount(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermRefundAmountExchangeScenarioInvalidExchangeScenarioInputError(
    BaseModel
):
    typename__: Literal["InvalidExchangeScenarioInputError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermReturnLineItem(
    BaseModel
):
    return_line_item_id: str = Field(alias="returnLineItemId")
    requested_quantity: Optional[int] = Field(alias="requestedQuantity")
    return_reason: "ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermReturnLineItemReturnReason" = Field(
        alias="returnReason"
    )
    return_note: Optional[str] = Field(alias="returnNote")
    order_line_item: "ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermReturnLineItemOrderLineItem" = Field(
        alias="orderLineItem"
    )


class ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermReturnLineItemReturnReason(
    BaseModel
):
    typename__: Literal[
        "ArrivedLate",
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
        "PurchaseContractWithdrawal",
        "ReturnReason",
        "ReturnReasonUndisclosed",
        "WrongItemReceived",
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermReturnLineItemOrderLineItem(
    BaseModel
):
    order_line_item_id: str = Field(alias="orderLineItemId")


class ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundInputValidationError(
    BaseModel
):
    typename__: Literal["ProposeKeepItemWithPartialRefundInputValidationError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    violations: list[
        "ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundInputValidationErrorViolations"
    ]


class ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundInputValidationErrorViolations(
    BaseModel
):
    typename__: Literal[
        "PartialRefundItemPriceViolation",
        "ProposeKeepItemWithPartialRefundInputViolation",
        "ShippingPriceWaiverViolation",
    ] = Field(alias="__typename")
    code: str
    display_message: str = Field(alias="displayMessage")


class ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundReturnActionNotPermittedError(
    BaseModel
):
    typename__: Literal["ReturnActionNotPermittedError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    available_actions: Optional[
        list[
            "ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundReturnActionNotPermittedErrorAvailableActions"
        ]
    ] = Field(alias="availableActions")


class ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundReturnActionNotPermittedErrorAvailableActions(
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


class ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundReturnLineItemNotFoundError(
    BaseModel
):
    typename__: Literal["ReturnLineItemNotFoundError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    requested_line_item_ids: list[str] = Field(alias="requestedLineItemIds")


class ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundReturnNotFoundError(
    BaseModel
):
    typename__: Literal["ReturnNotFoundError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    requested_return_id: str = Field(alias="requestedReturnId")


class ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundReturnRefundTermsRequiredError(
    BaseModel
):
    typename__: Literal["ReturnRefundTermsRequiredError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


ProposeKeepItemWithPartialRefund.model_rebuild()
ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturn.model_rebuild()
ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnReturnNegotiation.model_rebuild()
ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnReturnNegotiationLatestReturnOffer.model_rebuild()
ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTerm.model_rebuild()
ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermRefundAmount.model_rebuild()
ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermRefundAmountExchangeScenarioExchangeAmount.model_rebuild()
ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermReturnLineItem.model_rebuild()
ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundInputValidationError.model_rebuild()
ProposeKeepItemWithPartialRefundProposeKeepItemWithPartialRefundReturnActionNotPermittedError.model_rebuild()
