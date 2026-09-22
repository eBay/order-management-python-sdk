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


class CreatePurchaseQuote(BaseModel):
    create_purchase_quote: Union[
        "CreatePurchaseQuoteCreatePurchaseQuoteCreatePurchaseQuoteBusinessError",
        "CreatePurchaseQuoteCreatePurchaseQuoteCreatePurchaseQuoteSuccess",
    ] = Field(alias="createPurchaseQuote", discriminator="typename__")


class CreatePurchaseQuoteCreatePurchaseQuoteCreatePurchaseQuoteBusinessError(BaseModel):
    typename__: Literal["CreatePurchaseQuoteBusinessError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    retryable: bool


class CreatePurchaseQuoteCreatePurchaseQuoteCreatePurchaseQuoteSuccess(BaseModel):
    typename__: Literal["CreatePurchaseQuoteSuccess"] = Field(alias="__typename")
    purchase_quote: Optional[
        "CreatePurchaseQuoteCreatePurchaseQuoteCreatePurchaseQuoteSuccessPurchaseQuote"
    ] = Field(alias="purchaseQuote")


class CreatePurchaseQuoteCreatePurchaseQuoteCreatePurchaseQuoteSuccessPurchaseQuote(
    BaseModel
):
    purchase_quote_id: str = Field(alias="purchaseQuoteId")


CreatePurchaseQuote.model_rebuild()
CreatePurchaseQuoteCreatePurchaseQuoteCreatePurchaseQuoteSuccess.model_rebuild()
