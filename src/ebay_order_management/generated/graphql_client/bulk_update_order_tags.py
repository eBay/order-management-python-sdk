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


class BulkUpdateOrderTags(BaseModel):
    bulk_update_order_tags: Union[
        "BulkUpdateOrderTagsBulkUpdateOrderTagsBulkUpdateOrderTagsCompleteFailure",
        "BulkUpdateOrderTagsBulkUpdateOrderTagsBulkUpdateOrderTagsPartialFailure",
        "BulkUpdateOrderTagsBulkUpdateOrderTagsBulkUpdateOrderTagsSuccess",
    ] = Field(alias="bulkUpdateOrderTags", discriminator="typename__")


class BulkUpdateOrderTagsBulkUpdateOrderTagsBulkUpdateOrderTagsCompleteFailure(
    BaseModel
):
    typename__: Literal["BulkUpdateOrderTagsCompleteFailure"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    failures: list[
        "BulkUpdateOrderTagsBulkUpdateOrderTagsBulkUpdateOrderTagsCompleteFailureFailures"
    ]


class BulkUpdateOrderTagsBulkUpdateOrderTagsBulkUpdateOrderTagsCompleteFailureFailures(
    BaseModel
):
    display_message: str = Field(alias="displayMessage")
    error_code: str = Field(alias="errorCode")
    input_order_id: str = Field(alias="inputOrderId")
    retryable: bool


class BulkUpdateOrderTagsBulkUpdateOrderTagsBulkUpdateOrderTagsPartialFailure(
    BaseModel
):
    typename__: Literal["BulkUpdateOrderTagsPartialFailure"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    failures: list[
        "BulkUpdateOrderTagsBulkUpdateOrderTagsBulkUpdateOrderTagsPartialFailureFailures"
    ]
    updated_orders: list[
        "BulkUpdateOrderTagsBulkUpdateOrderTagsBulkUpdateOrderTagsPartialFailureUpdatedOrders"
    ] = Field(alias="updatedOrders")


class BulkUpdateOrderTagsBulkUpdateOrderTagsBulkUpdateOrderTagsPartialFailureFailures(
    BaseModel
):
    display_message: str = Field(alias="displayMessage")
    error_code: str = Field(alias="errorCode")
    input_order_id: str = Field(alias="inputOrderId")
    retryable: bool


class BulkUpdateOrderTagsBulkUpdateOrderTagsBulkUpdateOrderTagsPartialFailureUpdatedOrders(
    BaseModel
):
    order_id: Optional[str] = Field(alias="orderId")
    order_tags: Optional[
        "BulkUpdateOrderTagsBulkUpdateOrderTagsBulkUpdateOrderTagsPartialFailureUpdatedOrdersOrderTags"
    ] = Field(alias="orderTags")


class BulkUpdateOrderTagsBulkUpdateOrderTagsBulkUpdateOrderTagsPartialFailureUpdatedOrdersOrderTags(
    BaseModel
):
    tags: Optional[list[str]]
    seller_acknowledged: Optional[bool] = Field(alias="sellerAcknowledged")


class BulkUpdateOrderTagsBulkUpdateOrderTagsBulkUpdateOrderTagsSuccess(BaseModel):
    typename__: Literal["BulkUpdateOrderTagsSuccess"] = Field(alias="__typename")
    updated_orders: list[
        "BulkUpdateOrderTagsBulkUpdateOrderTagsBulkUpdateOrderTagsSuccessUpdatedOrders"
    ] = Field(alias="updatedOrders")


class BulkUpdateOrderTagsBulkUpdateOrderTagsBulkUpdateOrderTagsSuccessUpdatedOrders(
    BaseModel
):
    order_id: Optional[str] = Field(alias="orderId")
    order_tags: Optional[
        "BulkUpdateOrderTagsBulkUpdateOrderTagsBulkUpdateOrderTagsSuccessUpdatedOrdersOrderTags"
    ] = Field(alias="orderTags")


class BulkUpdateOrderTagsBulkUpdateOrderTagsBulkUpdateOrderTagsSuccessUpdatedOrdersOrderTags(
    BaseModel
):
    seller_acknowledged: Optional[bool] = Field(alias="sellerAcknowledged")
    tags: Optional[list[str]]


BulkUpdateOrderTags.model_rebuild()
BulkUpdateOrderTagsBulkUpdateOrderTagsBulkUpdateOrderTagsCompleteFailure.model_rebuild()
BulkUpdateOrderTagsBulkUpdateOrderTagsBulkUpdateOrderTagsPartialFailure.model_rebuild()
BulkUpdateOrderTagsBulkUpdateOrderTagsBulkUpdateOrderTagsPartialFailureUpdatedOrders.model_rebuild()
BulkUpdateOrderTagsBulkUpdateOrderTagsBulkUpdateOrderTagsSuccess.model_rebuild()
BulkUpdateOrderTagsBulkUpdateOrderTagsBulkUpdateOrderTagsSuccessUpdatedOrders.model_rebuild()
