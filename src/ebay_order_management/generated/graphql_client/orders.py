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


class Orders(BaseModel):
    orders: "OrdersOrders"


class OrdersOrders(BaseModel):
    seller_orders: "OrdersOrdersSellerOrders" = Field(alias="sellerOrders")


class OrdersOrdersSellerOrders(BaseModel):
    orders: list["OrdersOrdersSellerOrdersOrders"]
    pagination: "OrdersOrdersSellerOrdersPagination"


class OrdersOrdersSellerOrdersOrders(BaseModel):
    order_id: Optional[str] = Field(alias="orderId")
    placed_at: str = Field(alias="placedAt")
    updated_at: str = Field(alias="updatedAt")
    logistics: "OrdersOrdersSellerOrdersOrdersLogistics"
    order_state: Union[
        "OrdersOrdersSellerOrdersOrdersOrderStateOrderAbandoned",
        "OrdersOrdersSellerOrdersOrdersOrderStateOrderCancelled",
        "OrdersOrdersSellerOrdersOrdersOrderStateOrderConfirmed",
        "OrdersOrdersSellerOrdersOrdersOrderStateOrderPlaced",
    ] = Field(alias="orderState", discriminator="typename__")


class OrdersOrdersSellerOrdersOrdersLogistics(BaseModel):
    fulfillment_plan: Optional[
        list["OrdersOrdersSellerOrdersOrdersLogisticsFulfillmentPlan"]
    ] = Field(alias="fulfillmentPlan")


class OrdersOrdersSellerOrdersOrdersLogisticsFulfillmentPlan(BaseModel):
    plan_type: str = Field(alias="planType")
    logistics_plan_steps: Optional[
        list["OrdersOrdersSellerOrdersOrdersLogisticsFulfillmentPlanLogisticsPlanSteps"]
    ] = Field(alias="logisticsPlanSteps")


class OrdersOrdersSellerOrdersOrdersLogisticsFulfillmentPlanLogisticsPlanSteps(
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
    method_name: "OrdersOrdersSellerOrdersOrdersLogisticsFulfillmentPlanLogisticsPlanStepsMethodName" = Field(
        alias="methodName"
    )


class OrdersOrdersSellerOrdersOrdersLogisticsFulfillmentPlanLogisticsPlanStepsMethodName(
    BaseModel
):
    id: str
    display_name: str = Field(alias="displayName")


class OrdersOrdersSellerOrdersOrdersOrderStateOrderAbandoned(BaseModel):
    typename__: Literal["OrderAbandoned"] = Field(alias="__typename")
    label: str
    abandoned_at: str = Field(alias="abandonedAt")
    reason: Optional[str]


class OrdersOrdersSellerOrdersOrdersOrderStateOrderCancelled(BaseModel):
    typename__: Literal["OrderCancelled"] = Field(alias="__typename")
    label: str
    cancelled_at: str = Field(alias="cancelledAt")
    reason: Optional[str]


class OrdersOrdersSellerOrdersOrdersOrderStateOrderConfirmed(BaseModel):
    typename__: Literal["OrderConfirmed"] = Field(alias="__typename")
    label: str
    funding_state: Union[
        "OrdersOrdersSellerOrdersOrdersOrderStateOrderConfirmedFundingStatePaymentsCompleted",
        "OrdersOrdersSellerOrdersOrdersOrderStateOrderConfirmedFundingStatePaymentsFailure",
        "OrdersOrdersSellerOrdersOrdersOrderStateOrderConfirmedFundingStatePaymentsInProgress",
        "OrdersOrdersSellerOrdersOrdersOrderStateOrderConfirmedFundingStatePaymentsNotStarted",
    ] = Field(alias="fundingState", discriminator="typename__")
    confirmed_at: str = Field(alias="confirmedAt")


class OrdersOrdersSellerOrdersOrdersOrderStateOrderConfirmedFundingStatePaymentsCompleted(
    BaseModel
):
    typename__: Literal["PaymentsCompleted"] = Field(alias="__typename")
    label: str


class OrdersOrdersSellerOrdersOrdersOrderStateOrderConfirmedFundingStatePaymentsFailure(
    BaseModel
):
    typename__: Literal["PaymentsFailure"] = Field(alias="__typename")
    label: str


class OrdersOrdersSellerOrdersOrdersOrderStateOrderConfirmedFundingStatePaymentsInProgress(
    BaseModel
):
    typename__: Literal["PaymentsInProgress"] = Field(alias="__typename")
    label: str


class OrdersOrdersSellerOrdersOrdersOrderStateOrderConfirmedFundingStatePaymentsNotStarted(
    BaseModel
):
    typename__: Literal["PaymentsNotStarted"] = Field(alias="__typename")
    label: str


class OrdersOrdersSellerOrdersOrdersOrderStateOrderPlaced(BaseModel):
    typename__: Literal["OrderPlaced"] = Field(alias="__typename")
    label: str


class OrdersOrdersSellerOrdersPagination(BaseModel):
    next_cursor: Optional[str] = Field(alias="nextCursor")
    previous_cursor: Optional[str] = Field(alias="previousCursor")


Orders.model_rebuild()
OrdersOrders.model_rebuild()
OrdersOrdersSellerOrders.model_rebuild()
OrdersOrdersSellerOrdersOrders.model_rebuild()
OrdersOrdersSellerOrdersOrdersLogistics.model_rebuild()
OrdersOrdersSellerOrdersOrdersLogisticsFulfillmentPlan.model_rebuild()
OrdersOrdersSellerOrdersOrdersLogisticsFulfillmentPlanLogisticsPlanSteps.model_rebuild()
OrdersOrdersSellerOrdersOrdersOrderStateOrderConfirmed.model_rebuild()
