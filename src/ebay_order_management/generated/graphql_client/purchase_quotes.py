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

from typing import Literal, Optional, Union

from pydantic import Field

from .base_model import BaseModel


class PurchaseQuotes(BaseModel):
    purchase_quotes: "PurchaseQuotesPurchaseQuotes" = Field(alias="purchaseQuotes")


class PurchaseQuotesPurchaseQuotes(BaseModel):
    seller_purchase_quotes: "PurchaseQuotesPurchaseQuotesSellerPurchaseQuotes" = Field(
        alias="sellerPurchaseQuotes"
    )


class PurchaseQuotesPurchaseQuotesSellerPurchaseQuotes(BaseModel):
    pagination: "PurchaseQuotesPurchaseQuotesSellerPurchaseQuotesPagination"
    purchase_quotes: list[
        "PurchaseQuotesPurchaseQuotesSellerPurchaseQuotesPurchaseQuotes"
    ] = Field(alias="purchaseQuotes")


class PurchaseQuotesPurchaseQuotesSellerPurchaseQuotesPagination(BaseModel):
    next_cursor: Optional[str] = Field(alias="nextCursor")
    previous_cursor: Optional[str] = Field(alias="previousCursor")


class PurchaseQuotesPurchaseQuotesSellerPurchaseQuotesPurchaseQuotes(BaseModel):
    purchase_quote_id: str = Field(alias="purchaseQuoteId")
    created_at: str = Field(alias="createdAt")
    updated_at: str = Field(alias="updatedAt")
    state: Union[
        "PurchaseQuotesPurchaseQuotesSellerPurchaseQuotesPurchaseQuotesStatePurchaseQuoteActive",
        "PurchaseQuotesPurchaseQuotesSellerPurchaseQuotesPurchaseQuotesStatePurchaseQuoteCancelled",
        "PurchaseQuotesPurchaseQuotesSellerPurchaseQuotesPurchaseQuotesStatePurchaseQuoteCompleted",
        "PurchaseQuotesPurchaseQuotesSellerPurchaseQuotesPurchaseQuotesStatePurchaseQuoteInvalid",
        "PurchaseQuotesPurchaseQuotesSellerPurchaseQuotesPurchaseQuotesStatePurchaseQuoteLocked",
        "PurchaseQuotesPurchaseQuotesSellerPurchaseQuotesPurchaseQuotesStatePurchaseQuoteRequested",
    ] = Field(discriminator="typename__")


class PurchaseQuotesPurchaseQuotesSellerPurchaseQuotesPurchaseQuotesStatePurchaseQuoteActive(
    BaseModel
):
    typename__: Literal["PurchaseQuoteActive"] = Field(alias="__typename")
    label: str


class PurchaseQuotesPurchaseQuotesSellerPurchaseQuotesPurchaseQuotesStatePurchaseQuoteCancelled(
    BaseModel
):
    typename__: Literal["PurchaseQuoteCancelled"] = Field(alias="__typename")
    label: str
    cancelled_at: str = Field(alias="cancelledAt")
    reason: Optional[
        "PurchaseQuotesPurchaseQuotesSellerPurchaseQuotesPurchaseQuotesStatePurchaseQuoteCancelledReason"
    ]


class PurchaseQuotesPurchaseQuotesSellerPurchaseQuotesPurchaseQuotesStatePurchaseQuoteCancelledReason(
    BaseModel
):
    display_name: str = Field(alias="displayName")
    id: str


class PurchaseQuotesPurchaseQuotesSellerPurchaseQuotesPurchaseQuotesStatePurchaseQuoteCompleted(
    BaseModel
):
    typename__: Literal["PurchaseQuoteCompleted"] = Field(alias="__typename")
    label: str


class PurchaseQuotesPurchaseQuotesSellerPurchaseQuotesPurchaseQuotesStatePurchaseQuoteInvalid(
    BaseModel
):
    typename__: Literal["PurchaseQuoteInvalid"] = Field(alias="__typename")
    label: str
    reason: Optional[
        "PurchaseQuotesPurchaseQuotesSellerPurchaseQuotesPurchaseQuotesStatePurchaseQuoteInvalidReason"
    ]


class PurchaseQuotesPurchaseQuotesSellerPurchaseQuotesPurchaseQuotesStatePurchaseQuoteInvalidReason(
    BaseModel
):
    display_name: str = Field(alias="displayName")
    id: str


class PurchaseQuotesPurchaseQuotesSellerPurchaseQuotesPurchaseQuotesStatePurchaseQuoteLocked(
    BaseModel
):
    typename__: Literal["PurchaseQuoteLocked"] = Field(alias="__typename")
    label: str


class PurchaseQuotesPurchaseQuotesSellerPurchaseQuotesPurchaseQuotesStatePurchaseQuoteRequested(
    BaseModel
):
    typename__: Literal["PurchaseQuoteRequested"] = Field(alias="__typename")
    label: str


PurchaseQuotes.model_rebuild()
PurchaseQuotesPurchaseQuotes.model_rebuild()
PurchaseQuotesPurchaseQuotesSellerPurchaseQuotes.model_rebuild()
PurchaseQuotesPurchaseQuotesSellerPurchaseQuotesPurchaseQuotes.model_rebuild()
PurchaseQuotesPurchaseQuotesSellerPurchaseQuotesPurchaseQuotesStatePurchaseQuoteCancelled.model_rebuild()
PurchaseQuotesPurchaseQuotesSellerPurchaseQuotesPurchaseQuotesStatePurchaseQuoteInvalid.model_rebuild()
