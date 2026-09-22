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


class ProcessReturnRefund(BaseModel):
    process_return_refund: Union[
        "ProcessReturnRefundProcessReturnRefundMultipleRefundWithholdingsNotAllowedError",
        "ProcessReturnRefundProcessReturnRefundOrderReturn",
        "ProcessReturnRefundProcessReturnRefundProcessReturnRefundInputValidationError",
        "ProcessReturnRefundProcessReturnRefundRefundAuthorizationFailedError",
        "ProcessReturnRefundProcessReturnRefundRefundBlockedByPaymentDisputeError",
        "ProcessReturnRefundProcessReturnRefundRefundInstrumentDeclinedError",
        "ProcessReturnRefundProcessReturnRefundRefundInstrumentInsufficientFundsError",
        "ProcessReturnRefundProcessReturnRefundRefundInstrumentInvalidError",
        "ProcessReturnRefundProcessReturnRefundRefundProcessingError",
        "ProcessReturnRefundProcessReturnRefundReturnActionNotPermittedError",
        "ProcessReturnRefundProcessReturnRefundReturnLineItemNotFoundError",
        "ProcessReturnRefundProcessReturnRefundReturnNotFoundError",
    ] = Field(alias="processReturnRefund", discriminator="typename__")


class ProcessReturnRefundProcessReturnRefundMultipleRefundWithholdingsNotAllowedError(
    BaseModel
):
    typename__: Literal["MultipleRefundWithholdingsNotAllowedError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    max_allowed: int = Field(alias="maxAllowed")
    provided_count: int = Field(alias="providedCount")


class ProcessReturnRefundProcessReturnRefundOrderReturn(BaseModel):
    typename__: Literal["OrderReturn"] = Field(alias="__typename")
    return_id: str = Field(alias="returnId")
    status: Union[
        "ProcessReturnRefundProcessReturnRefundOrderReturnStatusReturnStatus",
        "ProcessReturnRefundProcessReturnRefundOrderReturnStatusReturnCancelled",
        "ProcessReturnRefundProcessReturnRefundOrderReturnStatusReturnClosed",
        "ProcessReturnRefundProcessReturnRefundOrderReturnStatusReturnDeclined",
        "ProcessReturnRefundProcessReturnRefundOrderReturnStatusReturnOpen",
        "ProcessReturnRefundProcessReturnRefundOrderReturnStatusReturnRequested",
    ] = Field(discriminator="typename__")


class ProcessReturnRefundProcessReturnRefundOrderReturnStatusReturnStatus(BaseModel):
    typename__: Literal["ReturnStatus"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class ProcessReturnRefundProcessReturnRefundOrderReturnStatusReturnCancelled(BaseModel):
    typename__: Literal["ReturnCancelled"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class ProcessReturnRefundProcessReturnRefundOrderReturnStatusReturnClosed(BaseModel):
    typename__: Literal["ReturnClosed"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class ProcessReturnRefundProcessReturnRefundOrderReturnStatusReturnDeclined(BaseModel):
    typename__: Literal["ReturnDeclined"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class ProcessReturnRefundProcessReturnRefundOrderReturnStatusReturnOpen(BaseModel):
    typename__: Literal["ReturnOpen"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class ProcessReturnRefundProcessReturnRefundOrderReturnStatusReturnRequested(BaseModel):
    typename__: Literal["ReturnRequested"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class ProcessReturnRefundProcessReturnRefundProcessReturnRefundInputValidationError(
    BaseModel
):
    typename__: Literal["ProcessReturnRefundInputValidationError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    violations: list[
        Annotated[
            Union[
                "ProcessReturnRefundProcessReturnRefundProcessReturnRefundInputValidationErrorViolationsProcessReturnRefundInputViolation",
                "ProcessReturnRefundProcessReturnRefundProcessReturnRefundInputValidationErrorViolationsItemPriceRefundWithholdViolation",
                "ProcessReturnRefundProcessReturnRefundProcessReturnRefundInputValidationErrorViolationsShippingPriceRefundWithholdViolation",
            ],
            Field(discriminator="typename__"),
        ]
    ]


class ProcessReturnRefundProcessReturnRefundProcessReturnRefundInputValidationErrorViolationsProcessReturnRefundInputViolation(
    BaseModel
):
    typename__: Literal["ProcessReturnRefundInputViolation"] = Field(alias="__typename")
    code: str
    display_message: str = Field(alias="displayMessage")


class ProcessReturnRefundProcessReturnRefundProcessReturnRefundInputValidationErrorViolationsItemPriceRefundWithholdViolation(
    BaseModel
):
    typename__: Literal["ItemPriceRefundWithholdViolation"] = Field(alias="__typename")
    code: str
    display_message: str = Field(alias="displayMessage")
    code: str
    display_message: str = Field(alias="displayMessage")
    constraint: "ProcessReturnRefundProcessReturnRefundProcessReturnRefundInputValidationErrorViolationsItemPriceRefundWithholdViolationConstraint"


class ProcessReturnRefundProcessReturnRefundProcessReturnRefundInputValidationErrorViolationsItemPriceRefundWithholdViolationConstraint(
    BaseModel
):
    allowed_percentage_range: "ProcessReturnRefundProcessReturnRefundProcessReturnRefundInputValidationErrorViolationsItemPriceRefundWithholdViolationConstraintAllowedPercentageRange" = Field(
        alias="allowedPercentageRange"
    )


class ProcessReturnRefundProcessReturnRefundProcessReturnRefundInputValidationErrorViolationsItemPriceRefundWithholdViolationConstraintAllowedPercentageRange(
    BaseModel
):
    min_value: int = Field(alias="minValue")
    max_value: int = Field(alias="maxValue")


class ProcessReturnRefundProcessReturnRefundProcessReturnRefundInputValidationErrorViolationsShippingPriceRefundWithholdViolation(
    BaseModel
):
    typename__: Literal["ShippingPriceRefundWithholdViolation"] = Field(
        alias="__typename"
    )
    code: str
    display_message: str = Field(alias="displayMessage")
    code: str
    display_message: str = Field(alias="displayMessage")


class ProcessReturnRefundProcessReturnRefundRefundAuthorizationFailedError(BaseModel):
    typename__: Literal["RefundAuthorizationFailedError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class ProcessReturnRefundProcessReturnRefundRefundBlockedByPaymentDisputeError(
    BaseModel
):
    typename__: Literal["RefundBlockedByPaymentDisputeError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class ProcessReturnRefundProcessReturnRefundRefundInstrumentDeclinedError(BaseModel):
    typename__: Literal["RefundInstrumentDeclinedError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class ProcessReturnRefundProcessReturnRefundRefundInstrumentInsufficientFundsError(
    BaseModel
):
    typename__: Literal["RefundInstrumentInsufficientFundsError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class ProcessReturnRefundProcessReturnRefundRefundInstrumentInvalidError(BaseModel):
    typename__: Literal["RefundInstrumentInvalidError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class ProcessReturnRefundProcessReturnRefundRefundProcessingError(BaseModel):
    typename__: Literal["RefundProcessingError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class ProcessReturnRefundProcessReturnRefundReturnActionNotPermittedError(BaseModel):
    typename__: Literal["ReturnActionNotPermittedError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    available_actions: Optional[
        list[
            "ProcessReturnRefundProcessReturnRefundReturnActionNotPermittedErrorAvailableActions"
        ]
    ] = Field(alias="availableActions")


class ProcessReturnRefundProcessReturnRefundReturnActionNotPermittedErrorAvailableActions(
    BaseModel
):
    typename__: Literal[
        "ApproveReturnAction",
        "DeclineReturnAction",
        "NegotiateOnReturnAction",
        "ProcessReturnRefundAction",
        "ProvideRmaNumberReturnAction",
        "ProvideShipmentInfoReturnAction",
        "RecordReturnReceivedAction",
        "ReturnAction",
        "ReturnReferralAction",
        "SendMessageReturnAction",
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class ProcessReturnRefundProcessReturnRefundReturnLineItemNotFoundError(BaseModel):
    typename__: Literal["ReturnLineItemNotFoundError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    requested_line_item_ids: list[str] = Field(alias="requestedLineItemIds")


class ProcessReturnRefundProcessReturnRefundReturnNotFoundError(BaseModel):
    typename__: Literal["ReturnNotFoundError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    requested_return_id: str = Field(alias="requestedReturnId")


ProcessReturnRefund.model_rebuild()
ProcessReturnRefundProcessReturnRefundOrderReturn.model_rebuild()
ProcessReturnRefundProcessReturnRefundProcessReturnRefundInputValidationError.model_rebuild()
ProcessReturnRefundProcessReturnRefundProcessReturnRefundInputValidationErrorViolationsItemPriceRefundWithholdViolation.model_rebuild()
ProcessReturnRefundProcessReturnRefundProcessReturnRefundInputValidationErrorViolationsItemPriceRefundWithholdViolationConstraint.model_rebuild()
ProcessReturnRefundProcessReturnRefundReturnActionNotPermittedError.model_rebuild()
