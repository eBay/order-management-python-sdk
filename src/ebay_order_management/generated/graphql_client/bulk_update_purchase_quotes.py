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

from typing import Literal, Union

from pydantic import Field

from .base_model import BaseModel


class BulkUpdatePurchaseQuotes(BaseModel):
    bulk_update_purchase_quotes: Union[
        "BulkUpdatePurchaseQuotesBulkUpdatePurchaseQuotesBulkUpdatePurchaseQuotesCompleteFailure",
        "BulkUpdatePurchaseQuotesBulkUpdatePurchaseQuotesBulkUpdatePurchaseQuotesPartialFailure",
        "BulkUpdatePurchaseQuotesBulkUpdatePurchaseQuotesBulkUpdatePurchaseQuotesSuccess",
    ] = Field(alias="bulkUpdatePurchaseQuotes", discriminator="typename__")


class BulkUpdatePurchaseQuotesBulkUpdatePurchaseQuotesBulkUpdatePurchaseQuotesCompleteFailure(
    BaseModel
):
    typename__: Literal["BulkUpdatePurchaseQuotesCompleteFailure"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    failures: list[
        "BulkUpdatePurchaseQuotesBulkUpdatePurchaseQuotesBulkUpdatePurchaseQuotesCompleteFailureFailures"
    ]


class BulkUpdatePurchaseQuotesBulkUpdatePurchaseQuotesBulkUpdatePurchaseQuotesCompleteFailureFailures(
    BaseModel
):
    input_purchase_quote_id: str = Field(alias="inputPurchaseQuoteId")
    error_code: str = Field(alias="errorCode")
    display_message: str = Field(alias="displayMessage")
    retryable: bool


class BulkUpdatePurchaseQuotesBulkUpdatePurchaseQuotesBulkUpdatePurchaseQuotesPartialFailure(
    BaseModel
):
    typename__: Literal["BulkUpdatePurchaseQuotesPartialFailure"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    updated_purchase_quotes: list[
        "BulkUpdatePurchaseQuotesBulkUpdatePurchaseQuotesBulkUpdatePurchaseQuotesPartialFailureUpdatedPurchaseQuotes"
    ] = Field(alias="updatedPurchaseQuotes")
    failures: list[
        "BulkUpdatePurchaseQuotesBulkUpdatePurchaseQuotesBulkUpdatePurchaseQuotesPartialFailureFailures"
    ]


class BulkUpdatePurchaseQuotesBulkUpdatePurchaseQuotesBulkUpdatePurchaseQuotesPartialFailureUpdatedPurchaseQuotes(
    BaseModel
):
    purchase_quote_id: str = Field(alias="purchaseQuoteId")


class BulkUpdatePurchaseQuotesBulkUpdatePurchaseQuotesBulkUpdatePurchaseQuotesPartialFailureFailures(
    BaseModel
):
    input_purchase_quote_id: str = Field(alias="inputPurchaseQuoteId")
    error_code: str = Field(alias="errorCode")
    display_message: str = Field(alias="displayMessage")
    retryable: bool


class BulkUpdatePurchaseQuotesBulkUpdatePurchaseQuotesBulkUpdatePurchaseQuotesSuccess(
    BaseModel
):
    typename__: Literal["BulkUpdatePurchaseQuotesSuccess"] = Field(alias="__typename")
    updated_purchase_quotes: list[
        "BulkUpdatePurchaseQuotesBulkUpdatePurchaseQuotesBulkUpdatePurchaseQuotesSuccessUpdatedPurchaseQuotes"
    ] = Field(alias="updatedPurchaseQuotes")


class BulkUpdatePurchaseQuotesBulkUpdatePurchaseQuotesBulkUpdatePurchaseQuotesSuccessUpdatedPurchaseQuotes(
    BaseModel
):
    purchase_quote_id: str = Field(alias="purchaseQuoteId")


BulkUpdatePurchaseQuotes.model_rebuild()
BulkUpdatePurchaseQuotesBulkUpdatePurchaseQuotesBulkUpdatePurchaseQuotesCompleteFailure.model_rebuild()
BulkUpdatePurchaseQuotesBulkUpdatePurchaseQuotesBulkUpdatePurchaseQuotesPartialFailure.model_rebuild()
BulkUpdatePurchaseQuotesBulkUpdatePurchaseQuotesBulkUpdatePurchaseQuotesSuccess.model_rebuild()
