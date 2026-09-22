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


class OrderLineItemsByIds(BaseModel):
    order_line_items_by_ids: Union[
        "OrderLineItemsByIdsOrderLineItemsByIdsOrderLineItemsByIdsCompleteFailure",
        "OrderLineItemsByIdsOrderLineItemsByIdsOrderLineItemsByIdsPartialFailure",
        "OrderLineItemsByIdsOrderLineItemsByIdsOrderLineItemsByIdsSuccess",
    ] = Field(alias="orderLineItemsByIds", discriminator="typename__")


class OrderLineItemsByIdsOrderLineItemsByIdsOrderLineItemsByIdsCompleteFailure(
    BaseModel
):
    typename__: Literal["OrderLineItemsByIdsCompleteFailure"] = Field(
        alias="__typename"
    )
    failures: list[
        "OrderLineItemsByIdsOrderLineItemsByIdsOrderLineItemsByIdsCompleteFailureFailures"
    ]
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class OrderLineItemsByIdsOrderLineItemsByIdsOrderLineItemsByIdsCompleteFailureFailures(
    BaseModel
):
    error_code: str = Field(alias="errorCode")
    display_message: str = Field(alias="displayMessage")
    input_line_item_id: str = Field(alias="inputLineItemId")
    retryable: bool


class OrderLineItemsByIdsOrderLineItemsByIdsOrderLineItemsByIdsPartialFailure(
    BaseModel
):
    typename__: Literal["OrderLineItemsByIdsPartialFailure"] = Field(alias="__typename")
    line_items: list[
        "OrderLineItemsByIdsOrderLineItemsByIdsOrderLineItemsByIdsPartialFailureLineItems"
    ] = Field(alias="lineItems")
    failures: list[
        "OrderLineItemsByIdsOrderLineItemsByIdsOrderLineItemsByIdsPartialFailureFailures"
    ]
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class OrderLineItemsByIdsOrderLineItemsByIdsOrderLineItemsByIdsPartialFailureLineItems(
    BaseModel
):
    order_line_item_id: str = Field(alias="orderLineItemId")
    created_at: str = Field(alias="createdAt")
    updated_at: str = Field(alias="updatedAt")


class OrderLineItemsByIdsOrderLineItemsByIdsOrderLineItemsByIdsPartialFailureFailures(
    BaseModel
):
    error_code: str = Field(alias="errorCode")
    display_message: str = Field(alias="displayMessage")
    input_line_item_id: str = Field(alias="inputLineItemId")
    retryable: bool


class OrderLineItemsByIdsOrderLineItemsByIdsOrderLineItemsByIdsSuccess(BaseModel):
    typename__: Literal["OrderLineItemsByIdsSuccess"] = Field(alias="__typename")
    line_items: list[
        "OrderLineItemsByIdsOrderLineItemsByIdsOrderLineItemsByIdsSuccessLineItems"
    ] = Field(alias="lineItems")


class OrderLineItemsByIdsOrderLineItemsByIdsOrderLineItemsByIdsSuccessLineItems(
    BaseModel
):
    order_line_item_id: str = Field(alias="orderLineItemId")
    created_at: str = Field(alias="createdAt")
    updated_at: str = Field(alias="updatedAt")


OrderLineItemsByIds.model_rebuild()
OrderLineItemsByIdsOrderLineItemsByIdsOrderLineItemsByIdsCompleteFailure.model_rebuild()
OrderLineItemsByIdsOrderLineItemsByIdsOrderLineItemsByIdsPartialFailure.model_rebuild()
OrderLineItemsByIdsOrderLineItemsByIdsOrderLineItemsByIdsSuccess.model_rebuild()
