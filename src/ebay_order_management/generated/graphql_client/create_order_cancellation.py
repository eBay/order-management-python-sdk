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

from typing import Annotated, Literal, Optional, Union

from pydantic import Field

from .base_model import BaseModel


class CreateOrderCancellation(BaseModel):
    create_order_cancellation: Union[
        "CreateOrderCancellationCreateOrderCancellationCreateOrderCancellationSuccess",
        "CreateOrderCancellationCreateOrderCancellationOrderCancellationEligibilityError",
        "CreateOrderCancellationCreateOrderCancellationOrderLineItemCancellationEligibilityError",
        "CreateOrderCancellationCreateOrderCancellationOrderNotFoundError",
        "CreateOrderCancellationCreateOrderCancellationRefundAuthorizationFailedError",
        "CreateOrderCancellationCreateOrderCancellationRefundBlockedByPaymentDisputeError",
        "CreateOrderCancellationCreateOrderCancellationRefundInstrumentDeclinedError",
        "CreateOrderCancellationCreateOrderCancellationRefundInstrumentInsufficientFundsError",
        "CreateOrderCancellationCreateOrderCancellationRefundInstrumentInvalidError",
        "CreateOrderCancellationCreateOrderCancellationRefundProcessingError",
    ] = Field(alias="createOrderCancellation", discriminator="typename__")


class CreateOrderCancellationCreateOrderCancellationCreateOrderCancellationSuccess(
    BaseModel
):
    typename__: Literal["CreateOrderCancellationSuccess"] = Field(alias="__typename")
    order_cancellation: "CreateOrderCancellationCreateOrderCancellationCreateOrderCancellationSuccessOrderCancellation" = Field(
        alias="orderCancellation"
    )


class CreateOrderCancellationCreateOrderCancellationCreateOrderCancellationSuccessOrderCancellation(
    BaseModel
):
    cancellation_id: str = Field(alias="cancellationId")
    status: "CreateOrderCancellationCreateOrderCancellationCreateOrderCancellationSuccessOrderCancellationStatus"


class CreateOrderCancellationCreateOrderCancellationCreateOrderCancellationSuccessOrderCancellationStatus(
    BaseModel
):
    typename__: Literal[
        "ContractCancellationAwaitingActionFromSeller",
        "ContractCancellationCompleted",
        "ContractCancellationDeclined",
        "ContractCancellationPending",
        "ContractCancellationStatus",
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class CreateOrderCancellationCreateOrderCancellationOrderCancellationEligibilityError(
    BaseModel
):
    typename__: Literal["OrderCancellationEligibilityError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    ineligibility_reasons: list[
        Annotated[
            Union[
                "CreateOrderCancellationCreateOrderCancellationOrderCancellationEligibilityErrorIneligibilityReasonsOrderCancellationIneligibilityReason",
                "CreateOrderCancellationCreateOrderCancellationOrderCancellationEligibilityErrorIneligibilityReasonsOrderCancellationReasonNotAllowed",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="ineligibilityReasons")


class CreateOrderCancellationCreateOrderCancellationOrderCancellationEligibilityErrorIneligibilityReasonsOrderCancellationIneligibilityReason(
    BaseModel
):
    typename__: Literal[
        "CancellationOrderIneligible",
        "OrderCancellationConflictWithWindowElapsed",
        "OrderCancellationExistsConflict",
        "OrderCancellationIneligibilityReason",
    ] = Field(alias="__typename")
    code: str
    display_message: str = Field(alias="displayMessage")
    order_id: str = Field(alias="orderId")


class CreateOrderCancellationCreateOrderCancellationOrderCancellationEligibilityErrorIneligibilityReasonsOrderCancellationReasonNotAllowed(
    BaseModel
):
    typename__: Literal["OrderCancellationReasonNotAllowed"] = Field(alias="__typename")
    code: str
    display_message: str = Field(alias="displayMessage")
    order_id: str = Field(alias="orderId")
    available_reasons: list[
        Optional[
            "CreateOrderCancellationCreateOrderCancellationOrderCancellationEligibilityErrorIneligibilityReasonsOrderCancellationReasonNotAllowedAvailableReasons"
        ]
    ] = Field(alias="availableReasons")


class CreateOrderCancellationCreateOrderCancellationOrderCancellationEligibilityErrorIneligibilityReasonsOrderCancellationReasonNotAllowedAvailableReasons(
    BaseModel
):
    typename__: Literal[
        "BuyerRequestedCancellation",
        "ContractCancellationReason",
        "ContractPlacedByMistakeCancellation",
        "FoundCheaperPriceCancellation",
        "IncorrectPaymentMethodCancellation",
        "IncorrectShippingAddressCancellation",
        "IncorrectShippingMethodCancellation",
        "LateDeliveryCancellation",
        "NeedItemToBeShippedCancellation",
        "OtherCancellation",
        "OutOfStockCancellation",
        "PickupUnavailableCancellation",
        "RemorseCancellation",
        "ShippingAddressIssuesCancellation",
        "UndisclosedCancellation",
        "UnpaidContractCancellation",
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class CreateOrderCancellationCreateOrderCancellationOrderLineItemCancellationEligibilityError(
    BaseModel
):
    typename__: Literal["OrderLineItemCancellationEligibilityError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    ineligibility_reasons: list[
        "CreateOrderCancellationCreateOrderCancellationOrderLineItemCancellationEligibilityErrorIneligibilityReasons"
    ] = Field(alias="ineligibilityReasons")


class CreateOrderCancellationCreateOrderCancellationOrderLineItemCancellationEligibilityErrorIneligibilityReasons(
    BaseModel
):
    typename__: Literal[
        "CancellationConflictWithDispute",
        "CancellationConflictWithFulfillment",
        "CancellationConflictWithInquiry",
        "CancellationConflictWithPaymentIssue",
        "CancellationConflictWithRefund",
        "CancellationConflictWithReturn",
        "OrderLineItemCancellationIneligibilityReason",
    ] = Field(alias="__typename")
    code: str
    display_message: str = Field(alias="displayMessage")
    order_line_item_ids: list[str] = Field(alias="orderLineItemIds")


class CreateOrderCancellationCreateOrderCancellationOrderNotFoundError(BaseModel):
    typename__: Literal["OrderNotFoundError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    order_id: str = Field(alias="orderId")


class CreateOrderCancellationCreateOrderCancellationRefundAuthorizationFailedError(
    BaseModel
):
    typename__: Literal["RefundAuthorizationFailedError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class CreateOrderCancellationCreateOrderCancellationRefundBlockedByPaymentDisputeError(
    BaseModel
):
    typename__: Literal["RefundBlockedByPaymentDisputeError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class CreateOrderCancellationCreateOrderCancellationRefundInstrumentDeclinedError(
    BaseModel
):
    typename__: Literal["RefundInstrumentDeclinedError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class CreateOrderCancellationCreateOrderCancellationRefundInstrumentInsufficientFundsError(
    BaseModel
):
    typename__: Literal["RefundInstrumentInsufficientFundsError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class CreateOrderCancellationCreateOrderCancellationRefundInstrumentInvalidError(
    BaseModel
):
    typename__: Literal["RefundInstrumentInvalidError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class CreateOrderCancellationCreateOrderCancellationRefundProcessingError(BaseModel):
    typename__: Literal["RefundProcessingError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


CreateOrderCancellation.model_rebuild()
CreateOrderCancellationCreateOrderCancellationCreateOrderCancellationSuccess.model_rebuild()
CreateOrderCancellationCreateOrderCancellationCreateOrderCancellationSuccessOrderCancellation.model_rebuild()
CreateOrderCancellationCreateOrderCancellationOrderCancellationEligibilityError.model_rebuild()
CreateOrderCancellationCreateOrderCancellationOrderCancellationEligibilityErrorIneligibilityReasonsOrderCancellationReasonNotAllowed.model_rebuild()
CreateOrderCancellationCreateOrderCancellationOrderLineItemCancellationEligibilityError.model_rebuild()
