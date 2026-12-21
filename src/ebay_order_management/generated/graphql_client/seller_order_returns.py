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


class SellerOrderReturns(BaseModel):
    seller_order_returns: Union[
        "SellerOrderReturnsSellerOrderReturnsReturnActionNotPermittedError",
        "SellerOrderReturnsSellerOrderReturnsReturnInvalidDateRangeError",
        "SellerOrderReturnsSellerOrderReturnsReturnInvalidPageSizeError",
        "SellerOrderReturnsSellerOrderReturnsReturnInvalidSearchInputError",
        "SellerOrderReturnsSellerOrderReturnsSellerOrderReturns",
    ] = Field(alias="sellerOrderReturns", discriminator="typename__")


class SellerOrderReturnsSellerOrderReturnsReturnActionNotPermittedError(BaseModel):
    typename__: Literal["ReturnActionNotPermittedError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class SellerOrderReturnsSellerOrderReturnsReturnInvalidDateRangeError(BaseModel):
    typename__: Literal["ReturnInvalidDateRangeError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class SellerOrderReturnsSellerOrderReturnsReturnInvalidPageSizeError(BaseModel):
    typename__: Literal["ReturnInvalidPageSizeError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    max_allowed_page_size: int = Field(alias="maxAllowedPageSize")
    min_allowed_page_size: int = Field(alias="minAllowedPageSize")
    requested_page_size: int = Field(alias="requestedPageSize")


class SellerOrderReturnsSellerOrderReturnsReturnInvalidSearchInputError(BaseModel):
    typename__: Literal["ReturnInvalidSearchInputError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class SellerOrderReturnsSellerOrderReturnsSellerOrderReturns(BaseModel):
    typename__: Literal["SellerOrderReturns"] = Field(alias="__typename")
    order_returns: list[
        "SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturns"
    ] = Field(alias="orderReturns")
    pagination: "SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsPagination"


class SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturns(BaseModel):
    return_id: str = Field(alias="returnId")
    requester: PostPurchaseActorRole
    requested_at: str = Field(alias="requestedAt")
    closed_at: Optional[str] = Field(alias="closedAt")
    status: Union[
        "SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsStatusReturnStatus",
        "SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsStatusReturnCancelled",
        "SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsStatusReturnClosed",
        "SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsStatusReturnDeclined",
        "SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsStatusReturnOpen",
        "SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsStatusReturnRequested",
    ] = Field(discriminator="typename__")
    return_line_items: list[
        "SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnLineItems"
    ] = Field(alias="returnLineItems")
    return_negotiation: Optional[
        "SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnNegotiation"
    ] = Field(alias="returnNegotiation")


class SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsStatusReturnStatus(
    BaseModel
):
    typename__: Literal["ReturnStatus"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsStatusReturnCancelled(
    BaseModel
):
    typename__: Literal["ReturnCancelled"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsStatusReturnClosed(
    BaseModel
):
    typename__: Literal["ReturnClosed"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsStatusReturnDeclined(
    BaseModel
):
    typename__: Literal["ReturnDeclined"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsStatusReturnOpen(
    BaseModel
):
    typename__: Literal["ReturnOpen"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsStatusReturnRequested(
    BaseModel
):
    typename__: Literal["ReturnRequested"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnLineItems(
    BaseModel
):
    return_line_item_id: str = Field(alias="returnLineItemId")
    requested_quantity: Optional[int] = Field(alias="requestedQuantity")
    return_reason: "SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnLineItemsReturnReason" = Field(
        alias="returnReason"
    )
    return_note: Optional[str] = Field(alias="returnNote")
    order_line_item: "SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnLineItemsOrderLineItem" = Field(
        alias="orderLineItem"
    )
    listing_restock_tasks: Optional[
        list[
            Annotated[
                Union[
                    "SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnLineItemsListingRestockTasksPostPurchaseListingRelistTask",
                ],
                Field(discriminator="typename__"),
            ]
        ]
    ] = Field(alias="listingRestockTasks")


class SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnLineItemsReturnReason(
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


class SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnLineItemsOrderLineItem(
    BaseModel
):
    order_line_item_id: str = Field(alias="orderLineItemId")


class SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnLineItemsListingRestockTasksPostPurchaseListingRelistTask(
    BaseModel
):
    typename__: Literal["PostPurchaseListingRelistTask"] = Field(alias="__typename")
    relist_status: Optional[
        "SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnLineItemsListingRestockTasksPostPurchaseListingRelistTaskRelistStatus"
    ] = Field(alias="relistStatus")
    relisted_listing: Optional[
        "SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnLineItemsListingRestockTasksPostPurchaseListingRelistTaskRelistedListing"
    ] = Field(alias="relistedListing")


class SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnLineItemsListingRestockTasksPostPurchaseListingRelistTaskRelistStatus(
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


class SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnLineItemsListingRestockTasksPostPurchaseListingRelistTaskRelistedListing(
    BaseModel
):
    typename__: Literal["ListingReference"] = Field(alias="__typename")
    listing_id: str = Field(alias="listingId")


class SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnNegotiation(
    BaseModel
):
    latest_return_offer: "SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnNegotiationLatestReturnOffer" = Field(
        alias="latestReturnOffer"
    )


class SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnNegotiationLatestReturnOffer(
    BaseModel
):
    status: Union[
        "SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnNegotiationLatestReturnOfferStatusReturnOfferStatus",
        "SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnNegotiationLatestReturnOfferStatusReturnOfferAccepted",
        "SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnNegotiationLatestReturnOfferStatusReturnOfferDeclined",
        "SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnNegotiationLatestReturnOfferStatusReturnOfferExpired",
        "SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnNegotiationLatestReturnOfferStatusReturnOfferPending",
    ] = Field(discriminator="typename__")
    proposed_term: list[
        Annotated[
            Union[
                "SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTerm",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="proposedTerm")


class SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnNegotiationLatestReturnOfferStatusReturnOfferStatus(
    BaseModel
):
    typename__: Literal["ReturnOfferStatus"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnNegotiationLatestReturnOfferStatusReturnOfferAccepted(
    BaseModel
):
    typename__: Literal["ReturnOfferAccepted"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnNegotiationLatestReturnOfferStatusReturnOfferDeclined(
    BaseModel
):
    typename__: Literal["ReturnOfferDeclined"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnNegotiationLatestReturnOfferStatusReturnOfferExpired(
    BaseModel
):
    typename__: Literal["ReturnOfferExpired"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnNegotiationLatestReturnOfferStatusReturnOfferPending(
    BaseModel
):
    typename__: Literal["ReturnOfferPending"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTerm(
    BaseModel
):
    typename__: Literal["KeepItemPartialRefundTerm"] = Field(alias="__typename")
    refund_amount: "SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermRefundAmount" = Field(
        alias="refundAmount"
    )
    item_price_refund_percentage: Optional[int] = Field(
        alias="itemPriceRefundPercentage"
    )
    item_shipping_price_waived: Optional[bool] = Field(alias="itemShippingPriceWaived")


class SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermRefundAmount(
    BaseModel
):
    original: "SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermRefundAmountOriginal"
    exchange_scenario: Optional[
        Annotated[
            Union[
                "SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermRefundAmountExchangeScenarioExchangeAmount",
                "SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermRefundAmountExchangeScenarioInvalidExchangeScenarioInputError",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="exchangeScenario")


class SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermRefundAmountOriginal(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermRefundAmountExchangeScenarioExchangeAmount(
    BaseModel
):
    typename__: Literal["ExchangeAmount"] = Field(alias="__typename")
    amount: "SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermRefundAmountExchangeScenarioExchangeAmountAmount"
    exchange_rate: Optional[str] = Field(alias="exchangeRate")
    exchange_at: Optional[str] = Field(alias="exchangeAt")


class SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermRefundAmountExchangeScenarioExchangeAmountAmount(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermRefundAmountExchangeScenarioInvalidExchangeScenarioInputError(
    BaseModel
):
    typename__: Literal["InvalidExchangeScenarioInputError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsPagination(BaseModel):
    next_cursor: Optional[str] = Field(alias="nextCursor")
    previous_cursor: Optional[str] = Field(alias="previousCursor")


SellerOrderReturns.model_rebuild()
SellerOrderReturnsSellerOrderReturnsSellerOrderReturns.model_rebuild()
SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturns.model_rebuild()
SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnLineItems.model_rebuild()
SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnLineItemsListingRestockTasksPostPurchaseListingRelistTask.model_rebuild()
SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnNegotiation.model_rebuild()
SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnNegotiationLatestReturnOffer.model_rebuild()
SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTerm.model_rebuild()
SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermRefundAmount.model_rebuild()
SellerOrderReturnsSellerOrderReturnsSellerOrderReturnsOrderReturnsReturnNegotiationLatestReturnOfferProposedTermKeepItemPartialRefundTermRefundAmountExchangeScenarioExchangeAmount.model_rebuild()
