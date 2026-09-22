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
from .enums import CurrencyAlpha3Code, Marketplace


class ItemCommitments(BaseModel):
    item_commitments: "ItemCommitmentsItemCommitments" = Field(alias="itemCommitments")


class ItemCommitmentsItemCommitments(BaseModel):
    buyer_item_commitments: "ItemCommitmentsItemCommitmentsBuyerItemCommitments" = (
        Field(alias="buyerItemCommitments")
    )


class ItemCommitmentsItemCommitmentsBuyerItemCommitments(BaseModel):
    item_commitments: list[
        "ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitments"
    ] = Field(alias="itemCommitments")
    pagination: "ItemCommitmentsItemCommitmentsBuyerItemCommitmentsPagination"


class ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitments(BaseModel):
    item_commitment_id: str = Field(alias="itemCommitmentId")
    created_at: str = Field(alias="createdAt")
    updated_at: str = Field(alias="updatedAt")
    committed_marketplace: Marketplace = Field(alias="committedMarketplace")
    state: Union[
        "ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsStateItemCommitmentAbandoned",
        "ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsStateItemCommitmentActive",
        "ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsStateItemCommitmentCancelled",
        "ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsStateItemCommitmentCompleted",
        "ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsStateItemCommitmentLocked",
    ] = Field(discriminator="typename__")
    cancellation: Optional[
        "ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsCancellation"
    ]
    refunds: Optional[
        list["ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsRefunds"]
    ]
    buyer: "ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsBuyer"
    seller: "ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsSeller"
    totals: "ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsTotals"
    line_item: "ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsLineItem" = Field(
        alias="lineItem"
    )


class ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsStateItemCommitmentAbandoned(
    BaseModel
):
    typename__: Literal["ItemCommitmentAbandoned"] = Field(alias="__typename")
    label: str


class ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsStateItemCommitmentActive(
    BaseModel
):
    typename__: Literal["ItemCommitmentActive"] = Field(alias="__typename")
    label: str


class ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsStateItemCommitmentCancelled(
    BaseModel
):
    typename__: Literal["ItemCommitmentCancelled"] = Field(alias="__typename")
    label: str
    cancelled_at: str = Field(alias="cancelledAt")
    reason: Optional[str]


class ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsStateItemCommitmentCompleted(
    BaseModel
):
    typename__: Literal["ItemCommitmentCompleted"] = Field(alias="__typename")
    label: str


class ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsStateItemCommitmentLocked(
    BaseModel
):
    typename__: Literal["ItemCommitmentLocked"] = Field(alias="__typename")
    label: str


class ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsCancellation(
    BaseModel
):
    cancellation_id: str = Field(alias="cancellationId")
    line_items: list[
        "ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsCancellationLineItems"
    ] = Field(alias="lineItems")


class ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsCancellationLineItems(
    BaseModel
):
    cancellation_line_item_id: str = Field(alias="cancellationLineItemId")
    cancelled_quantity: Optional[int] = Field(alias="cancelledQuantity")
    requested_quantity: int = Field(alias="requestedQuantity")


class ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsRefunds(
    BaseModel
):
    refund_id: str = Field(alias="refundId")


class ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsBuyer(BaseModel):
    user_id: str = Field(alias="userId")


class ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsSeller(
    BaseModel
):
    user_id: str = Field(alias="userId")


class ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsTotals(
    BaseModel
):
    committed_total: "ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsTotalsCommittedTotal" = Field(
        alias="committedTotal"
    )


class ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsTotalsCommittedTotal(
    BaseModel
):
    original: "ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsTotalsCommittedTotalOriginal"


class ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsTotalsCommittedTotalOriginal(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsLineItem(
    BaseModel
):
    quantity: int
    item: (
        "ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsLineItemItem"
    )
    purchase_flow: Optional[
        Annotated[
            Union[
                "ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsLineItemPurchaseFlowPurchaseFlowAuction",
                "ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsLineItemPurchaseFlowPurchaseFlowBestOffer",
                "ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsLineItemPurchaseFlowPurchaseFlowBuyItNow",
                "ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsLineItemPurchaseFlowPurchaseFlowCommitToBuy",
                "ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsLineItemPurchaseFlowPurchaseFlowRequestTotal",
                "ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsLineItemPurchaseFlowPurchaseFlowSellerInitiatedOffer",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="purchaseFlow")


class ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsLineItemItem(
    BaseModel
):
    item_id: str = Field(alias="itemId")


class ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsLineItemPurchaseFlowPurchaseFlowAuction(
    BaseModel
):
    typename__: Literal["PurchaseFlowAuction"] = Field(alias="__typename")
    label: str


class ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsLineItemPurchaseFlowPurchaseFlowBestOffer(
    BaseModel
):
    typename__: Literal["PurchaseFlowBestOffer"] = Field(alias="__typename")
    label: str


class ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsLineItemPurchaseFlowPurchaseFlowBuyItNow(
    BaseModel
):
    typename__: Literal["PurchaseFlowBuyItNow"] = Field(alias="__typename")
    label: str


class ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsLineItemPurchaseFlowPurchaseFlowCommitToBuy(
    BaseModel
):
    typename__: Literal["PurchaseFlowCommitToBuy"] = Field(alias="__typename")
    label: str


class ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsLineItemPurchaseFlowPurchaseFlowRequestTotal(
    BaseModel
):
    typename__: Literal["PurchaseFlowRequestTotal"] = Field(alias="__typename")
    label: str


class ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsLineItemPurchaseFlowPurchaseFlowSellerInitiatedOffer(
    BaseModel
):
    typename__: Literal["PurchaseFlowSellerInitiatedOffer"] = Field(alias="__typename")
    label: str


class ItemCommitmentsItemCommitmentsBuyerItemCommitmentsPagination(BaseModel):
    next_cursor: Optional[str] = Field(alias="nextCursor")
    previous_cursor: Optional[str] = Field(alias="previousCursor")


ItemCommitments.model_rebuild()
ItemCommitmentsItemCommitments.model_rebuild()
ItemCommitmentsItemCommitmentsBuyerItemCommitments.model_rebuild()
ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitments.model_rebuild()
ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsCancellation.model_rebuild()
ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsTotals.model_rebuild()
ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsTotalsCommittedTotal.model_rebuild()
ItemCommitmentsItemCommitmentsBuyerItemCommitmentsItemCommitmentsLineItem.model_rebuild()
