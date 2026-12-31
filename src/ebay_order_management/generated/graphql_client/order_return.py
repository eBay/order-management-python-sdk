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
from .enums import CurrencyAlpha3Code, PostPurchaseActorRole


class OrderReturn(BaseModel):
    order_return: Union[
        "OrderReturnOrderReturnOrderReturn", "OrderReturnOrderReturnReturnNotFoundError"
    ] = Field(alias="orderReturn", discriminator="typename__")


class OrderReturnOrderReturnOrderReturn(BaseModel):
    typename__: Literal["OrderReturn"] = Field(alias="__typename")
    return_id: str = Field(alias="returnId")
    requester: PostPurchaseActorRole
    requested_at: str = Field(alias="requestedAt")
    closed_at: Optional[str] = Field(alias="closedAt")
    status: Union[
        "OrderReturnOrderReturnOrderReturnStatusReturnStatus",
        "OrderReturnOrderReturnOrderReturnStatusReturnCancelled",
        "OrderReturnOrderReturnOrderReturnStatusReturnClosed",
        "OrderReturnOrderReturnOrderReturnStatusReturnDeclined",
        "OrderReturnOrderReturnOrderReturnStatusReturnOpen",
        "OrderReturnOrderReturnOrderReturnStatusReturnRequested",
    ] = Field(discriminator="typename__")
    return_line_items: list["OrderReturnOrderReturnOrderReturnReturnLineItems"] = Field(
        alias="returnLineItems"
    )
    return_negotiation: Optional[
        "OrderReturnOrderReturnOrderReturnReturnNegotiation"
    ] = Field(alias="returnNegotiation")


class OrderReturnOrderReturnOrderReturnStatusReturnStatus(BaseModel):
    typename__: Literal["ReturnStatus"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class OrderReturnOrderReturnOrderReturnStatusReturnCancelled(BaseModel):
    typename__: Literal["ReturnCancelled"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class OrderReturnOrderReturnOrderReturnStatusReturnClosed(BaseModel):
    typename__: Literal["ReturnClosed"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class OrderReturnOrderReturnOrderReturnStatusReturnDeclined(BaseModel):
    typename__: Literal["ReturnDeclined"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class OrderReturnOrderReturnOrderReturnStatusReturnOpen(BaseModel):
    typename__: Literal["ReturnOpen"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class OrderReturnOrderReturnOrderReturnStatusReturnRequested(BaseModel):
    typename__: Literal["ReturnRequested"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class OrderReturnOrderReturnOrderReturnReturnLineItems(BaseModel):
    return_line_item_id: str = Field(alias="returnLineItemId")
    requested_quantity: Optional[int] = Field(alias="requestedQuantity")
    return_reason: "OrderReturnOrderReturnOrderReturnReturnLineItemsReturnReason" = (
        Field(alias="returnReason")
    )
    return_note: Optional[str] = Field(alias="returnNote")
    order_line_item: "OrderReturnOrderReturnOrderReturnReturnLineItemsOrderLineItem" = (
        Field(alias="orderLineItem")
    )
    listing_restock_tasks: Optional[
        list[
            Annotated[
                Union[
                    "OrderReturnOrderReturnOrderReturnReturnLineItemsListingRestockTasksPostPurchaseListingRelistTask",
                ],
                Field(discriminator="typename__"),
            ]
        ]
    ] = Field(alias="listingRestockTasks")


class OrderReturnOrderReturnOrderReturnReturnLineItemsReturnReason(BaseModel):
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


class OrderReturnOrderReturnOrderReturnReturnLineItemsOrderLineItem(BaseModel):
    order_line_item_id: str = Field(alias="orderLineItemId")


class OrderReturnOrderReturnOrderReturnReturnLineItemsListingRestockTasksPostPurchaseListingRelistTask(
    BaseModel
):
    typename__: Literal["PostPurchaseListingRelistTask"] = Field(alias="__typename")
    relist_status: Optional[
        "OrderReturnOrderReturnOrderReturnReturnLineItemsListingRestockTasksPostPurchaseListingRelistTaskRelistStatus"
    ] = Field(alias="relistStatus")
    relisted_listing: Optional[
        "OrderReturnOrderReturnOrderReturnReturnLineItemsListingRestockTasksPostPurchaseListingRelistTaskRelistedListing"
    ] = Field(alias="relistedListing")


class OrderReturnOrderReturnOrderReturnReturnLineItemsListingRestockTasksPostPurchaseListingRelistTaskRelistStatus(
    BaseModel
):
    typename__: Literal[
        "PostPurchaseRelistTaskCompleted",
        "PostPurchaseRelistTaskFailed",
        "PostPurchaseRelistTaskInitiated",
        "PostPurchaseRelistTaskStatus",
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class OrderReturnOrderReturnOrderReturnReturnLineItemsListingRestockTasksPostPurchaseListingRelistTaskRelistedListing(
    BaseModel
):
    typename__: Literal["ListingReference"] = Field(alias="__typename")
    listing_id: str = Field(alias="listingId")
    listing_id: str = Field(alias="listingId")


class OrderReturnOrderReturnOrderReturnReturnNegotiation(BaseModel):
    latest_return_offer: "OrderReturnOrderReturnOrderReturnReturnNegotiationLatestReturnOffer" = Field(
        alias="latestReturnOffer"
    )


class OrderReturnOrderReturnOrderReturnReturnNegotiationLatestReturnOffer(BaseModel):
    status: Union[
        "OrderReturnOrderReturnOrderReturnReturnNegotiationLatestReturnOfferStatusReturnOfferStatus",
        "OrderReturnOrderReturnOrderReturnReturnNegotiationLatestReturnOfferStatusReturnOfferAccepted",
        "OrderReturnOrderReturnOrderReturnReturnNegotiationLatestReturnOfferStatusReturnOfferDeclined",
        "OrderReturnOrderReturnOrderReturnReturnNegotiationLatestReturnOfferStatusReturnOfferExpired",
        "OrderReturnOrderReturnOrderReturnReturnNegotiationLatestReturnOfferStatusReturnOfferPending",
    ] = Field(discriminator="typename__")
    proposed_term: list[
        Annotated[
            Union[
                "OrderReturnOrderReturnOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTerm",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="proposedTerm")


class OrderReturnOrderReturnOrderReturnReturnNegotiationLatestReturnOfferStatusReturnOfferStatus(
    BaseModel
):
    typename__: Literal["ReturnOfferStatus"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class OrderReturnOrderReturnOrderReturnReturnNegotiationLatestReturnOfferStatusReturnOfferAccepted(
    BaseModel
):
    typename__: Literal["ReturnOfferAccepted"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class OrderReturnOrderReturnOrderReturnReturnNegotiationLatestReturnOfferStatusReturnOfferDeclined(
    BaseModel
):
    typename__: Literal["ReturnOfferDeclined"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class OrderReturnOrderReturnOrderReturnReturnNegotiationLatestReturnOfferStatusReturnOfferExpired(
    BaseModel
):
    typename__: Literal["ReturnOfferExpired"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class OrderReturnOrderReturnOrderReturnReturnNegotiationLatestReturnOfferStatusReturnOfferPending(
    BaseModel
):
    typename__: Literal["ReturnOfferPending"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class OrderReturnOrderReturnOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTerm(
    BaseModel
):
    typename__: Literal["KeepItemPartialRefundTerm"] = Field(alias="__typename")
    refund_amount: "OrderReturnOrderReturnOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermRefundAmount" = Field(
        alias="refundAmount"
    )
    item_price_refund_percentage: Optional[int] = Field(
        alias="itemPriceRefundPercentage"
    )
    item_shipping_price_waived: Optional[bool] = Field(alias="itemShippingPriceWaived")
    return_line_item: "OrderReturnOrderReturnOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermReturnLineItem" = Field(
        alias="returnLineItem"
    )


class OrderReturnOrderReturnOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermRefundAmount(
    BaseModel
):
    original: "OrderReturnOrderReturnOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermRefundAmountOriginal"
    exchange_scenario: Optional[
        Annotated[
            Union[
                "OrderReturnOrderReturnOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermRefundAmountExchangeScenarioExchangeAmount",
                "OrderReturnOrderReturnOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermRefundAmountExchangeScenarioInvalidExchangeScenarioInputError",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="exchangeScenario")


class OrderReturnOrderReturnOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermRefundAmountOriginal(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class OrderReturnOrderReturnOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermRefundAmountExchangeScenarioExchangeAmount(
    BaseModel
):
    typename__: Literal["ExchangeAmount"] = Field(alias="__typename")
    amount: "OrderReturnOrderReturnOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermRefundAmountExchangeScenarioExchangeAmountAmount"
    exchange_rate: Optional[str] = Field(alias="exchangeRate")
    exchange_at: Optional[str] = Field(alias="exchangeAt")


class OrderReturnOrderReturnOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermRefundAmountExchangeScenarioExchangeAmountAmount(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class OrderReturnOrderReturnOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermRefundAmountExchangeScenarioInvalidExchangeScenarioInputError(
    BaseModel
):
    typename__: Literal["InvalidExchangeScenarioInputError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class OrderReturnOrderReturnOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermReturnLineItem(
    BaseModel
):
    return_line_item_id: str = Field(alias="returnLineItemId")
    requested_quantity: Optional[int] = Field(alias="requestedQuantity")
    return_reason: "OrderReturnOrderReturnOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermReturnLineItemReturnReason" = Field(
        alias="returnReason"
    )
    return_note: Optional[str] = Field(alias="returnNote")
    order_line_item: "OrderReturnOrderReturnOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermReturnLineItemOrderLineItem" = Field(
        alias="orderLineItem"
    )


class OrderReturnOrderReturnOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermReturnLineItemReturnReason(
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


class OrderReturnOrderReturnOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermReturnLineItemOrderLineItem(
    BaseModel
):
    order_line_item_id: str = Field(alias="orderLineItemId")


class OrderReturnOrderReturnReturnNotFoundError(BaseModel):
    typename__: Literal["ReturnNotFoundError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    requested_return_id: str = Field(alias="requestedReturnId")


OrderReturn.model_rebuild()
OrderReturnOrderReturnOrderReturn.model_rebuild()
OrderReturnOrderReturnOrderReturnReturnLineItems.model_rebuild()
OrderReturnOrderReturnOrderReturnReturnLineItemsListingRestockTasksPostPurchaseListingRelistTask.model_rebuild()
OrderReturnOrderReturnOrderReturnReturnNegotiation.model_rebuild()
OrderReturnOrderReturnOrderReturnReturnNegotiationLatestReturnOffer.model_rebuild()
OrderReturnOrderReturnOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTerm.model_rebuild()
OrderReturnOrderReturnOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermRefundAmount.model_rebuild()
OrderReturnOrderReturnOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermRefundAmountExchangeScenarioExchangeAmount.model_rebuild()
OrderReturnOrderReturnOrderReturnReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermReturnLineItem.model_rebuild()
