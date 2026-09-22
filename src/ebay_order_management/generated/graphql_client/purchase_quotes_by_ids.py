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


class PurchaseQuotesByIds(BaseModel):
    purchase_quotes_by_ids: Union[
        "PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsCompleteFailure",
        "PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsPartialFailure",
        "PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsSuccess",
    ] = Field(alias="purchaseQuotesByIds", discriminator="typename__")


class PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsCompleteFailure(
    BaseModel
):
    typename__: Literal["PurchaseQuotesByIdsCompleteFailure"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    failures: list[
        "PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsCompleteFailureFailures"
    ]


class PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsCompleteFailureFailures(
    BaseModel
):
    display_message: str = Field(alias="displayMessage")
    error_code: str = Field(alias="errorCode")
    input_purchase_quote_id: str = Field(alias="inputPurchaseQuoteId")
    retryable: bool


class PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsPartialFailure(
    BaseModel
):
    typename__: Literal["PurchaseQuotesByIdsPartialFailure"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    failures: list[
        "PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsPartialFailureFailures"
    ]
    purchase_quotes: list[
        "PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsPartialFailurePurchaseQuotes"
    ] = Field(alias="purchaseQuotes")


class PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsPartialFailureFailures(
    BaseModel
):
    display_message: str = Field(alias="displayMessage")
    error_code: str = Field(alias="errorCode")
    input_purchase_quote_id: str = Field(alias="inputPurchaseQuoteId")
    retryable: bool


class PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsPartialFailurePurchaseQuotes(
    BaseModel
):
    purchase_quote_id: str = Field(alias="purchaseQuoteId")
    updated_at: str = Field(alias="updatedAt")
    created_at: str = Field(alias="createdAt")
    state: Union[
        "PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsPartialFailurePurchaseQuotesStatePurchaseQuoteActive",
        "PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsPartialFailurePurchaseQuotesStatePurchaseQuoteCancelled",
        "PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsPartialFailurePurchaseQuotesStatePurchaseQuoteCompleted",
        "PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsPartialFailurePurchaseQuotesStatePurchaseQuoteInvalid",
        "PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsPartialFailurePurchaseQuotesStatePurchaseQuoteLocked",
        "PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsPartialFailurePurchaseQuotesStatePurchaseQuoteRequested",
    ] = Field(discriminator="typename__")


class PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsPartialFailurePurchaseQuotesStatePurchaseQuoteActive(
    BaseModel
):
    typename__: Literal["PurchaseQuoteActive"] = Field(alias="__typename")
    label: str


class PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsPartialFailurePurchaseQuotesStatePurchaseQuoteCancelled(
    BaseModel
):
    typename__: Literal["PurchaseQuoteCancelled"] = Field(alias="__typename")
    cancelled_at: str = Field(alias="cancelledAt")
    label: str
    reason: Optional[
        "PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsPartialFailurePurchaseQuotesStatePurchaseQuoteCancelledReason"
    ]


class PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsPartialFailurePurchaseQuotesStatePurchaseQuoteCancelledReason(
    BaseModel
):
    display_name: str = Field(alias="displayName")
    id: str


class PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsPartialFailurePurchaseQuotesStatePurchaseQuoteCompleted(
    BaseModel
):
    typename__: Literal["PurchaseQuoteCompleted"] = Field(alias="__typename")
    label: str


class PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsPartialFailurePurchaseQuotesStatePurchaseQuoteInvalid(
    BaseModel
):
    typename__: Literal["PurchaseQuoteInvalid"] = Field(alias="__typename")
    label: str
    reason: Optional[
        "PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsPartialFailurePurchaseQuotesStatePurchaseQuoteInvalidReason"
    ]


class PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsPartialFailurePurchaseQuotesStatePurchaseQuoteInvalidReason(
    BaseModel
):
    display_name: str = Field(alias="displayName")
    id: str


class PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsPartialFailurePurchaseQuotesStatePurchaseQuoteLocked(
    BaseModel
):
    typename__: Literal["PurchaseQuoteLocked"] = Field(alias="__typename")
    label: str


class PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsPartialFailurePurchaseQuotesStatePurchaseQuoteRequested(
    BaseModel
):
    typename__: Literal["PurchaseQuoteRequested"] = Field(alias="__typename")
    label: str


class PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsSuccess(BaseModel):
    typename__: Literal["PurchaseQuotesByIdsSuccess"] = Field(alias="__typename")
    purchase_quotes: list[
        "PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsSuccessPurchaseQuotes"
    ] = Field(alias="purchaseQuotes")


class PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsSuccessPurchaseQuotes(
    BaseModel
):
    purchase_quote_id: str = Field(alias="purchaseQuoteId")
    updated_at: str = Field(alias="updatedAt")
    created_at: str = Field(alias="createdAt")
    state: Union[
        "PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsSuccessPurchaseQuotesStatePurchaseQuoteActive",
        "PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsSuccessPurchaseQuotesStatePurchaseQuoteCancelled",
        "PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsSuccessPurchaseQuotesStatePurchaseQuoteCompleted",
        "PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsSuccessPurchaseQuotesStatePurchaseQuoteInvalid",
        "PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsSuccessPurchaseQuotesStatePurchaseQuoteLocked",
        "PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsSuccessPurchaseQuotesStatePurchaseQuoteRequested",
    ] = Field(discriminator="typename__")


class PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsSuccessPurchaseQuotesStatePurchaseQuoteActive(
    BaseModel
):
    typename__: Literal["PurchaseQuoteActive"] = Field(alias="__typename")
    label: str


class PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsSuccessPurchaseQuotesStatePurchaseQuoteCancelled(
    BaseModel
):
    typename__: Literal["PurchaseQuoteCancelled"] = Field(alias="__typename")
    cancelled_at: str = Field(alias="cancelledAt")
    label: str
    reason: Optional[
        "PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsSuccessPurchaseQuotesStatePurchaseQuoteCancelledReason"
    ]


class PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsSuccessPurchaseQuotesStatePurchaseQuoteCancelledReason(
    BaseModel
):
    display_name: str = Field(alias="displayName")
    id: str


class PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsSuccessPurchaseQuotesStatePurchaseQuoteCompleted(
    BaseModel
):
    typename__: Literal["PurchaseQuoteCompleted"] = Field(alias="__typename")
    label: str


class PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsSuccessPurchaseQuotesStatePurchaseQuoteInvalid(
    BaseModel
):
    typename__: Literal["PurchaseQuoteInvalid"] = Field(alias="__typename")
    label: str
    reason: Optional[
        "PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsSuccessPurchaseQuotesStatePurchaseQuoteInvalidReason"
    ]


class PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsSuccessPurchaseQuotesStatePurchaseQuoteInvalidReason(
    BaseModel
):
    display_name: str = Field(alias="displayName")
    id: str


class PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsSuccessPurchaseQuotesStatePurchaseQuoteLocked(
    BaseModel
):
    typename__: Literal["PurchaseQuoteLocked"] = Field(alias="__typename")
    label: str


class PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsSuccessPurchaseQuotesStatePurchaseQuoteRequested(
    BaseModel
):
    typename__: Literal["PurchaseQuoteRequested"] = Field(alias="__typename")
    label: str


PurchaseQuotesByIds.model_rebuild()
PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsCompleteFailure.model_rebuild()
PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsPartialFailure.model_rebuild()
PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsPartialFailurePurchaseQuotes.model_rebuild()
PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsPartialFailurePurchaseQuotesStatePurchaseQuoteCancelled.model_rebuild()
PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsPartialFailurePurchaseQuotesStatePurchaseQuoteInvalid.model_rebuild()
PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsSuccess.model_rebuild()
PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsSuccessPurchaseQuotes.model_rebuild()
PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsSuccessPurchaseQuotesStatePurchaseQuoteCancelled.model_rebuild()
PurchaseQuotesByIdsPurchaseQuotesByIdsPurchaseQuotesByIdsSuccessPurchaseQuotesStatePurchaseQuoteInvalid.model_rebuild()
