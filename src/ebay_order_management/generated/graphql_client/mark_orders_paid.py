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


class MarkOrdersPaid(BaseModel):
    mark_orders_paid: Union[
        "MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidCompleteFailure",
        "MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidPartialFailure",
        "MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidSuccess",
    ] = Field(alias="markOrdersPaid", discriminator="typename__")


class MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidCompleteFailure(BaseModel):
    typename__: Literal["MarkOrdersPaidCompleteFailure"] = Field(alias="__typename")
    failures: list["MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidCompleteFailureFailures"]
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidCompleteFailureFailures(BaseModel):
    error_code: str = Field(alias="errorCode")
    display_message: str = Field(alias="displayMessage")
    input_order_id: str = Field(alias="inputOrderId")
    retryable: bool


class MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidPartialFailure(BaseModel):
    typename__: Literal["MarkOrdersPaidPartialFailure"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    mark_paid_orders: list[
        "MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidPartialFailureMarkPaidOrders"
    ] = Field(alias="markPaidOrders")
    failures: list["MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidPartialFailureFailures"]


class MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidPartialFailureMarkPaidOrders(BaseModel):
    order_id: Optional[str] = Field(alias="orderId")
    placed_at: str = Field(alias="placedAt")
    updated_at: str = Field(alias="updatedAt")
    logistics: "MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidPartialFailureMarkPaidOrdersLogistics"
    order_state: Union[
        "MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidPartialFailureMarkPaidOrdersOrderStateOrderAbandoned",
        "MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidPartialFailureMarkPaidOrdersOrderStateOrderCancelled",
        "MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidPartialFailureMarkPaidOrdersOrderStateOrderConfirmed",
        "MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidPartialFailureMarkPaidOrdersOrderStateOrderPlaced",
    ] = Field(alias="orderState", discriminator="typename__")


class MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidPartialFailureMarkPaidOrdersLogistics(
    BaseModel
):
    fulfillment_plan: Optional[
        list[
            "MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidPartialFailureMarkPaidOrdersLogisticsFulfillmentPlan"
        ]
    ] = Field(alias="fulfillmentPlan")


class MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidPartialFailureMarkPaidOrdersLogisticsFulfillmentPlan(
    BaseModel
):
    plan_type: str = Field(alias="planType")
    logistics_plan_steps: Optional[
        list[
            "MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidPartialFailureMarkPaidOrdersLogisticsFulfillmentPlanLogisticsPlanSteps"
        ]
    ] = Field(alias="logisticsPlanSteps")


class MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidPartialFailureMarkPaidOrdersLogisticsFulfillmentPlanLogisticsPlanSteps(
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
    method_name: "MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidPartialFailureMarkPaidOrdersLogisticsFulfillmentPlanLogisticsPlanStepsMethodName" = Field(
        alias="methodName"
    )


class MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidPartialFailureMarkPaidOrdersLogisticsFulfillmentPlanLogisticsPlanStepsMethodName(
    BaseModel
):
    id: str
    display_name: str = Field(alias="displayName")


class MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidPartialFailureMarkPaidOrdersOrderStateOrderAbandoned(
    BaseModel
):
    typename__: Literal["OrderAbandoned"] = Field(alias="__typename")
    label: str
    abandoned_at: str = Field(alias="abandonedAt")
    reason: Optional[str]


class MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidPartialFailureMarkPaidOrdersOrderStateOrderCancelled(
    BaseModel
):
    typename__: Literal["OrderCancelled"] = Field(alias="__typename")
    label: str
    cancelled_at: str = Field(alias="cancelledAt")
    reason: Optional[str]


class MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidPartialFailureMarkPaidOrdersOrderStateOrderConfirmed(
    BaseModel
):
    typename__: Literal["OrderConfirmed"] = Field(alias="__typename")
    label: str
    funding_state: Union[
        "MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidPartialFailureMarkPaidOrdersOrderStateOrderConfirmedFundingStatePaymentsCompleted",
        "MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidPartialFailureMarkPaidOrdersOrderStateOrderConfirmedFundingStatePaymentsFailure",
        "MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidPartialFailureMarkPaidOrdersOrderStateOrderConfirmedFundingStatePaymentsInProgress",
        "MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidPartialFailureMarkPaidOrdersOrderStateOrderConfirmedFundingStatePaymentsNotStarted",
    ] = Field(alias="fundingState", discriminator="typename__")
    confirmed_at: str = Field(alias="confirmedAt")


class MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidPartialFailureMarkPaidOrdersOrderStateOrderConfirmedFundingStatePaymentsCompleted(
    BaseModel
):
    typename__: Literal["PaymentsCompleted"] = Field(alias="__typename")
    label: str


class MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidPartialFailureMarkPaidOrdersOrderStateOrderConfirmedFundingStatePaymentsFailure(
    BaseModel
):
    typename__: Literal["PaymentsFailure"] = Field(alias="__typename")
    label: str


class MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidPartialFailureMarkPaidOrdersOrderStateOrderConfirmedFundingStatePaymentsInProgress(
    BaseModel
):
    typename__: Literal["PaymentsInProgress"] = Field(alias="__typename")
    label: str


class MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidPartialFailureMarkPaidOrdersOrderStateOrderConfirmedFundingStatePaymentsNotStarted(
    BaseModel
):
    typename__: Literal["PaymentsNotStarted"] = Field(alias="__typename")
    label: str


class MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidPartialFailureMarkPaidOrdersOrderStateOrderPlaced(
    BaseModel
):
    typename__: Literal["OrderPlaced"] = Field(alias="__typename")
    label: str


class MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidPartialFailureFailures(BaseModel):
    error_code: str = Field(alias="errorCode")
    display_message: str = Field(alias="displayMessage")
    input_order_id: str = Field(alias="inputOrderId")
    retryable: bool


class MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidSuccess(BaseModel):
    typename__: Literal["MarkOrdersPaidSuccess"] = Field(alias="__typename")
    mark_paid_orders: list[
        "MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidSuccessMarkPaidOrders"
    ] = Field(alias="markPaidOrders")


class MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidSuccessMarkPaidOrders(BaseModel):
    order_id: Optional[str] = Field(alias="orderId")
    placed_at: str = Field(alias="placedAt")
    updated_at: str = Field(alias="updatedAt")
    logistics: (
        "MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidSuccessMarkPaidOrdersLogistics"
    )
    order_state: Union[
        "MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidSuccessMarkPaidOrdersOrderStateOrderAbandoned",
        "MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidSuccessMarkPaidOrdersOrderStateOrderCancelled",
        "MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidSuccessMarkPaidOrdersOrderStateOrderConfirmed",
        "MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidSuccessMarkPaidOrdersOrderStateOrderPlaced",
    ] = Field(alias="orderState", discriminator="typename__")


class MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidSuccessMarkPaidOrdersLogistics(
    BaseModel
):
    fulfillment_plan: Optional[
        list[
            "MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidSuccessMarkPaidOrdersLogisticsFulfillmentPlan"
        ]
    ] = Field(alias="fulfillmentPlan")


class MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidSuccessMarkPaidOrdersLogisticsFulfillmentPlan(
    BaseModel
):
    plan_type: str = Field(alias="planType")
    logistics_plan_steps: Optional[
        list[
            "MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidSuccessMarkPaidOrdersLogisticsFulfillmentPlanLogisticsPlanSteps"
        ]
    ] = Field(alias="logisticsPlanSteps")


class MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidSuccessMarkPaidOrdersLogisticsFulfillmentPlanLogisticsPlanSteps(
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
    method_name: "MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidSuccessMarkPaidOrdersLogisticsFulfillmentPlanLogisticsPlanStepsMethodName" = Field(
        alias="methodName"
    )


class MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidSuccessMarkPaidOrdersLogisticsFulfillmentPlanLogisticsPlanStepsMethodName(
    BaseModel
):
    id: str
    display_name: str = Field(alias="displayName")


class MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidSuccessMarkPaidOrdersOrderStateOrderAbandoned(
    BaseModel
):
    typename__: Literal["OrderAbandoned"] = Field(alias="__typename")
    label: str
    abandoned_at: str = Field(alias="abandonedAt")
    reason: Optional[str]


class MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidSuccessMarkPaidOrdersOrderStateOrderCancelled(
    BaseModel
):
    typename__: Literal["OrderCancelled"] = Field(alias="__typename")
    label: str
    cancelled_at: str = Field(alias="cancelledAt")
    reason: Optional[str]


class MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidSuccessMarkPaidOrdersOrderStateOrderConfirmed(
    BaseModel
):
    typename__: Literal["OrderConfirmed"] = Field(alias="__typename")
    label: str
    funding_state: Union[
        "MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidSuccessMarkPaidOrdersOrderStateOrderConfirmedFundingStatePaymentsCompleted",
        "MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidSuccessMarkPaidOrdersOrderStateOrderConfirmedFundingStatePaymentsFailure",
        "MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidSuccessMarkPaidOrdersOrderStateOrderConfirmedFundingStatePaymentsInProgress",
        "MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidSuccessMarkPaidOrdersOrderStateOrderConfirmedFundingStatePaymentsNotStarted",
    ] = Field(alias="fundingState", discriminator="typename__")
    confirmed_at: str = Field(alias="confirmedAt")


class MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidSuccessMarkPaidOrdersOrderStateOrderConfirmedFundingStatePaymentsCompleted(
    BaseModel
):
    typename__: Literal["PaymentsCompleted"] = Field(alias="__typename")
    label: str


class MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidSuccessMarkPaidOrdersOrderStateOrderConfirmedFundingStatePaymentsFailure(
    BaseModel
):
    typename__: Literal["PaymentsFailure"] = Field(alias="__typename")
    label: str


class MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidSuccessMarkPaidOrdersOrderStateOrderConfirmedFundingStatePaymentsInProgress(
    BaseModel
):
    typename__: Literal["PaymentsInProgress"] = Field(alias="__typename")
    label: str


class MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidSuccessMarkPaidOrdersOrderStateOrderConfirmedFundingStatePaymentsNotStarted(
    BaseModel
):
    typename__: Literal["PaymentsNotStarted"] = Field(alias="__typename")
    label: str


class MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidSuccessMarkPaidOrdersOrderStateOrderPlaced(
    BaseModel
):
    typename__: Literal["OrderPlaced"] = Field(alias="__typename")
    label: str


MarkOrdersPaid.model_rebuild()
MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidCompleteFailure.model_rebuild()
MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidPartialFailure.model_rebuild()
MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidPartialFailureMarkPaidOrders.model_rebuild()
MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidPartialFailureMarkPaidOrdersLogistics.model_rebuild()
MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidPartialFailureMarkPaidOrdersLogisticsFulfillmentPlan.model_rebuild()
MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidPartialFailureMarkPaidOrdersLogisticsFulfillmentPlanLogisticsPlanSteps.model_rebuild()
MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidPartialFailureMarkPaidOrdersOrderStateOrderConfirmed.model_rebuild()
MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidSuccess.model_rebuild()
MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidSuccessMarkPaidOrders.model_rebuild()
MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidSuccessMarkPaidOrdersLogistics.model_rebuild()
MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidSuccessMarkPaidOrdersLogisticsFulfillmentPlan.model_rebuild()
MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidSuccessMarkPaidOrdersLogisticsFulfillmentPlanLogisticsPlanSteps.model_rebuild()
MarkOrdersPaidMarkOrdersPaidMarkOrdersPaidSuccessMarkPaidOrdersOrderStateOrderConfirmed.model_rebuild()
