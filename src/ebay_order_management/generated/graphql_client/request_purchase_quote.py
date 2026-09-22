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


class RequestPurchaseQuote(BaseModel):
    request_purchase_quote: Union[
        "RequestPurchaseQuoteRequestPurchaseQuoteRequestPurchaseQuoteBusinessError",
        "RequestPurchaseQuoteRequestPurchaseQuoteRequestPurchaseQuoteSuccess",
    ] = Field(alias="requestPurchaseQuote", discriminator="typename__")


class RequestPurchaseQuoteRequestPurchaseQuoteRequestPurchaseQuoteBusinessError(
    BaseModel
):
    typename__: Literal["RequestPurchaseQuoteBusinessError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    retryable: bool


class RequestPurchaseQuoteRequestPurchaseQuoteRequestPurchaseQuoteSuccess(BaseModel):
    typename__: Literal["RequestPurchaseQuoteSuccess"] = Field(alias="__typename")
    purchase_quote: Optional[
        "RequestPurchaseQuoteRequestPurchaseQuoteRequestPurchaseQuoteSuccessPurchaseQuote"
    ] = Field(alias="purchaseQuote")


class RequestPurchaseQuoteRequestPurchaseQuoteRequestPurchaseQuoteSuccessPurchaseQuote(
    BaseModel
):
    purchase_quote_id: str = Field(alias="purchaseQuoteId")


RequestPurchaseQuote.model_rebuild()
RequestPurchaseQuoteRequestPurchaseQuoteRequestPurchaseQuoteSuccess.model_rebuild()
