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


class OrdersByIds(BaseModel):
    orders_by_ids: Union[
        "OrdersByIdsOrdersByIdsOrdersByIdsCompleteFailure",
        "OrdersByIdsOrdersByIdsOrdersByIdsPartialFailure",
        "OrdersByIdsOrdersByIdsOrdersByIdsSuccess",
    ] = Field(alias="ordersByIds", discriminator="typename__")


class OrdersByIdsOrdersByIdsOrdersByIdsCompleteFailure(BaseModel):
    typename__: Literal["OrdersByIdsCompleteFailure"] = Field(alias="__typename")
    failures: list["OrdersByIdsOrdersByIdsOrdersByIdsCompleteFailureFailures"]
    error_message: str = Field(alias="errorMessage")
    error_code: str = Field(alias="errorCode")


class OrdersByIdsOrdersByIdsOrdersByIdsCompleteFailureFailures(BaseModel):
    error_code: str = Field(alias="errorCode")
    display_message: str = Field(alias="displayMessage")
    input_order_id: str = Field(alias="inputOrderId")
    retryable: bool


class OrdersByIdsOrdersByIdsOrdersByIdsPartialFailure(BaseModel):
    typename__: Literal["OrdersByIdsPartialFailure"] = Field(alias="__typename")
    orders: list["OrdersByIdsOrdersByIdsOrdersByIdsPartialFailureOrders"]
    failures: list["OrdersByIdsOrdersByIdsOrdersByIdsPartialFailureFailures"]
    error_message: str = Field(alias="errorMessage")
    error_code: str = Field(alias="errorCode")


class OrdersByIdsOrdersByIdsOrdersByIdsPartialFailureOrders(BaseModel):
    order_id: Optional[str] = Field(alias="orderId")
    placed_at: str = Field(alias="placedAt")
    updated_at: str = Field(alias="updatedAt")
    logistics: "OrdersByIdsOrdersByIdsOrdersByIdsPartialFailureOrdersLogistics"


class OrdersByIdsOrdersByIdsOrdersByIdsPartialFailureOrdersLogistics(BaseModel):
    fulfillment_plan: Optional[
        list[
            "OrdersByIdsOrdersByIdsOrdersByIdsPartialFailureOrdersLogisticsFulfillmentPlan"
        ]
    ] = Field(alias="fulfillmentPlan")


class OrdersByIdsOrdersByIdsOrdersByIdsPartialFailureOrdersLogisticsFulfillmentPlan(
    BaseModel
):
    plan_type: str = Field(alias="planType")
    logistics_plan_steps: Optional[
        list[
            "OrdersByIdsOrdersByIdsOrdersByIdsPartialFailureOrdersLogisticsFulfillmentPlanLogisticsPlanSteps"
        ]
    ] = Field(alias="logisticsPlanSteps")


class OrdersByIdsOrdersByIdsOrdersByIdsPartialFailureOrdersLogisticsFulfillmentPlanLogisticsPlanSteps(
    BaseModel
):
    typename__: Literal[
        "DigitalDeliveryStep",
        "LogisticsStep",
        "PackageDropOffStep",
        "PickupStep",
        "ServiceStep",
        "ShippingStep",
    ] = Field(alias="__typename")
    method_name: "OrdersByIdsOrdersByIdsOrdersByIdsPartialFailureOrdersLogisticsFulfillmentPlanLogisticsPlanStepsMethodName" = Field(
        alias="methodName"
    )


class OrdersByIdsOrdersByIdsOrdersByIdsPartialFailureOrdersLogisticsFulfillmentPlanLogisticsPlanStepsMethodName(
    BaseModel
):
    id: str
    display_name: str = Field(alias="displayName")


class OrdersByIdsOrdersByIdsOrdersByIdsPartialFailureFailures(BaseModel):
    error_code: str = Field(alias="errorCode")
    display_message: str = Field(alias="displayMessage")
    input_order_id: str = Field(alias="inputOrderId")
    retryable: bool


class OrdersByIdsOrdersByIdsOrdersByIdsSuccess(BaseModel):
    typename__: Literal["OrdersByIdsSuccess"] = Field(alias="__typename")
    orders: list["OrdersByIdsOrdersByIdsOrdersByIdsSuccessOrders"]


class OrdersByIdsOrdersByIdsOrdersByIdsSuccessOrders(BaseModel):
    order_id: Optional[str] = Field(alias="orderId")
    placed_at: str = Field(alias="placedAt")
    updated_at: str = Field(alias="updatedAt")
    logistics: "OrdersByIdsOrdersByIdsOrdersByIdsSuccessOrdersLogistics"


class OrdersByIdsOrdersByIdsOrdersByIdsSuccessOrdersLogistics(BaseModel):
    fulfillment_plan: Optional[
        list["OrdersByIdsOrdersByIdsOrdersByIdsSuccessOrdersLogisticsFulfillmentPlan"]
    ] = Field(alias="fulfillmentPlan")


class OrdersByIdsOrdersByIdsOrdersByIdsSuccessOrdersLogisticsFulfillmentPlan(BaseModel):
    plan_type: str = Field(alias="planType")
    logistics_plan_steps: Optional[
        list[
            "OrdersByIdsOrdersByIdsOrdersByIdsSuccessOrdersLogisticsFulfillmentPlanLogisticsPlanSteps"
        ]
    ] = Field(alias="logisticsPlanSteps")


class OrdersByIdsOrdersByIdsOrdersByIdsSuccessOrdersLogisticsFulfillmentPlanLogisticsPlanSteps(
    BaseModel
):
    typename__: Literal[
        "DigitalDeliveryStep",
        "LogisticsStep",
        "PackageDropOffStep",
        "PickupStep",
        "ServiceStep",
        "ShippingStep",
    ] = Field(alias="__typename")
    method_name: "OrdersByIdsOrdersByIdsOrdersByIdsSuccessOrdersLogisticsFulfillmentPlanLogisticsPlanStepsMethodName" = Field(
        alias="methodName"
    )


class OrdersByIdsOrdersByIdsOrdersByIdsSuccessOrdersLogisticsFulfillmentPlanLogisticsPlanStepsMethodName(
    BaseModel
):
    id: str
    display_name: str = Field(alias="displayName")


OrdersByIds.model_rebuild()
OrdersByIdsOrdersByIdsOrdersByIdsCompleteFailure.model_rebuild()
OrdersByIdsOrdersByIdsOrdersByIdsPartialFailure.model_rebuild()
OrdersByIdsOrdersByIdsOrdersByIdsPartialFailureOrders.model_rebuild()
OrdersByIdsOrdersByIdsOrdersByIdsPartialFailureOrdersLogistics.model_rebuild()
OrdersByIdsOrdersByIdsOrdersByIdsPartialFailureOrdersLogisticsFulfillmentPlan.model_rebuild()
OrdersByIdsOrdersByIdsOrdersByIdsPartialFailureOrdersLogisticsFulfillmentPlanLogisticsPlanSteps.model_rebuild()
OrdersByIdsOrdersByIdsOrdersByIdsSuccess.model_rebuild()
OrdersByIdsOrdersByIdsOrdersByIdsSuccessOrders.model_rebuild()
OrdersByIdsOrdersByIdsOrdersByIdsSuccessOrdersLogistics.model_rebuild()
OrdersByIdsOrdersByIdsOrdersByIdsSuccessOrdersLogisticsFulfillmentPlan.model_rebuild()
OrdersByIdsOrdersByIdsOrdersByIdsSuccessOrdersLogisticsFulfillmentPlanLogisticsPlanSteps.model_rebuild()
