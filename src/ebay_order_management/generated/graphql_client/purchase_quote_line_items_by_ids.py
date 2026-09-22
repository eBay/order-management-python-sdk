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
from .enums import CurrencyAlpha3Code


class PurchaseQuoteLineItemsByIds(BaseModel):
    purchase_quote_line_items_by_ids: Union[
        "PurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsCompleteFailure",
        "PurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsPartialFailure",
        "PurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsSuccess",
    ] = Field(alias="purchaseQuoteLineItemsByIds", discriminator="typename__")


class PurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsCompleteFailure(
    BaseModel
):
    typename__: Literal["PurchaseQuoteLineItemsByIdsCompleteFailure"] = Field(
        alias="__typename"
    )
    failures: list[
        "PurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsCompleteFailureFailures"
    ]
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class PurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsCompleteFailureFailures(
    BaseModel
):
    error_code: str = Field(alias="errorCode")
    display_message: str = Field(alias="displayMessage")
    input_purchase_quote_line_item_id: str = Field(alias="inputPurchaseQuoteLineItemId")
    retryable: bool


class PurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsPartialFailure(
    BaseModel
):
    typename__: Literal["PurchaseQuoteLineItemsByIdsPartialFailure"] = Field(
        alias="__typename"
    )
    purchase_quote_line_items: list[
        "PurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsPartialFailurePurchaseQuoteLineItems"
    ] = Field(alias="purchaseQuoteLineItems")
    failures: list[
        "PurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsPartialFailureFailures"
    ]
    error_message: str = Field(alias="errorMessage")
    error_code: str = Field(alias="errorCode")


class PurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsPartialFailurePurchaseQuoteLineItems(
    BaseModel
):
    purchase_quote_line_item_id: str = Field(alias="purchaseQuoteLineItemId")


class PurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsPartialFailureFailures(
    BaseModel
):
    error_code: str = Field(alias="errorCode")
    display_message: str = Field(alias="displayMessage")
    input_purchase_quote_line_item_id: str = Field(alias="inputPurchaseQuoteLineItemId")
    retryable: bool


class PurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsSuccess(
    BaseModel
):
    typename__: Literal["PurchaseQuoteLineItemsByIdsSuccess"] = Field(
        alias="__typename"
    )
    purchase_quote_line_items: list[
        "PurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsSuccessPurchaseQuoteLineItems"
    ] = Field(alias="purchaseQuoteLineItems")


class PurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsSuccessPurchaseQuoteLineItems(
    BaseModel
):
    purchase_quote_line_item_id: str = Field(alias="purchaseQuoteLineItemId")
    line_item_source: Union[
        "PurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsSuccessPurchaseQuoteLineItemsLineItemSourceItemCommitment",
    ] = Field(alias="lineItemSource", discriminator="typename__")
    totals: "PurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsSuccessPurchaseQuoteLineItemsTotals"


class PurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsSuccessPurchaseQuoteLineItemsLineItemSourceItemCommitment(
    BaseModel
):
    typename__: Literal["ItemCommitment"] = Field(alias="__typename")
    item_commitment_id: str = Field(alias="itemCommitmentId")


class PurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsSuccessPurchaseQuoteLineItemsTotals(
    BaseModel
):
    total: "PurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsSuccessPurchaseQuoteLineItemsTotalsTotal"


class PurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsSuccessPurchaseQuoteLineItemsTotalsTotal(
    BaseModel
):
    original: "PurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsSuccessPurchaseQuoteLineItemsTotalsTotalOriginal"


class PurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsSuccessPurchaseQuoteLineItemsTotalsTotalOriginal(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


PurchaseQuoteLineItemsByIds.model_rebuild()
PurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsCompleteFailure.model_rebuild()
PurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsPartialFailure.model_rebuild()
PurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsSuccess.model_rebuild()
PurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsSuccessPurchaseQuoteLineItems.model_rebuild()
PurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsSuccessPurchaseQuoteLineItemsTotals.model_rebuild()
PurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsPurchaseQuoteLineItemsByIdsSuccessPurchaseQuoteLineItemsTotalsTotal.model_rebuild()
