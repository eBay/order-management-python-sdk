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


class ProvideRmaNumber(BaseModel):
    provide_rma_number: Union[
        "ProvideRmaNumberProvideRmaNumberOrderReturn",
        "ProvideRmaNumberProvideRmaNumberProvideRmaNumberInputValidationError",
        "ProvideRmaNumberProvideRmaNumberReturnActionNotPermittedError",
        "ProvideRmaNumberProvideRmaNumberReturnNotFoundError",
    ] = Field(alias="provideRmaNumber", discriminator="typename__")


class ProvideRmaNumberProvideRmaNumberOrderReturn(BaseModel):
    typename__: Literal["OrderReturn"] = Field(alias="__typename")
    return_id: str = Field(alias="returnId")
    status: Union[
        "ProvideRmaNumberProvideRmaNumberOrderReturnStatusReturnStatus",
        "ProvideRmaNumberProvideRmaNumberOrderReturnStatusReturnCancelled",
        "ProvideRmaNumberProvideRmaNumberOrderReturnStatusReturnClosed",
        "ProvideRmaNumberProvideRmaNumberOrderReturnStatusReturnDeclined",
        "ProvideRmaNumberProvideRmaNumberOrderReturnStatusReturnOpen",
        "ProvideRmaNumberProvideRmaNumberOrderReturnStatusReturnRequested",
    ] = Field(discriminator="typename__")


class ProvideRmaNumberProvideRmaNumberOrderReturnStatusReturnStatus(BaseModel):
    typename__: Literal["ReturnStatus"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class ProvideRmaNumberProvideRmaNumberOrderReturnStatusReturnCancelled(BaseModel):
    typename__: Literal["ReturnCancelled"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class ProvideRmaNumberProvideRmaNumberOrderReturnStatusReturnClosed(BaseModel):
    typename__: Literal["ReturnClosed"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class ProvideRmaNumberProvideRmaNumberOrderReturnStatusReturnDeclined(BaseModel):
    typename__: Literal["ReturnDeclined"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class ProvideRmaNumberProvideRmaNumberOrderReturnStatusReturnOpen(BaseModel):
    typename__: Literal["ReturnOpen"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class ProvideRmaNumberProvideRmaNumberOrderReturnStatusReturnRequested(BaseModel):
    typename__: Literal["ReturnRequested"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class ProvideRmaNumberProvideRmaNumberProvideRmaNumberInputValidationError(BaseModel):
    typename__: Literal["ProvideRmaNumberInputValidationError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    violations: list[
        Annotated[
            Union[
                "ProvideRmaNumberProvideRmaNumberProvideRmaNumberInputValidationErrorViolationsProvideRmaNumberInputViolation",
                "ProvideRmaNumberProvideRmaNumberProvideRmaNumberInputValidationErrorViolationsReturnRmaNumberViolation",
            ],
            Field(discriminator="typename__"),
        ]
    ]


class ProvideRmaNumberProvideRmaNumberProvideRmaNumberInputValidationErrorViolationsProvideRmaNumberInputViolation(
    BaseModel
):
    typename__: Literal["ProvideRmaNumberInputViolation"] = Field(alias="__typename")
    code: str
    display_message: str = Field(alias="displayMessage")


class ProvideRmaNumberProvideRmaNumberProvideRmaNumberInputValidationErrorViolationsReturnRmaNumberViolation(
    BaseModel
):
    typename__: Literal["ReturnRmaNumberViolation"] = Field(alias="__typename")
    code: str
    display_message: str = Field(alias="displayMessage")
    code: str
    display_message: str = Field(alias="displayMessage")
    contains_invalid_characters: bool = Field(alias="containsInvalidCharacters")
    exceeded_length: bool = Field(alias="exceededLength")
    constraint: "ProvideRmaNumberProvideRmaNumberProvideRmaNumberInputValidationErrorViolationsReturnRmaNumberViolationConstraint"


class ProvideRmaNumberProvideRmaNumberProvideRmaNumberInputValidationErrorViolationsReturnRmaNumberViolationConstraint(
    BaseModel
):
    rma_number_required: bool = Field(alias="rmaNumberRequired")
    character_limit: "ProvideRmaNumberProvideRmaNumberProvideRmaNumberInputValidationErrorViolationsReturnRmaNumberViolationConstraintCharacterLimit" = Field(
        alias="characterLimit"
    )


class ProvideRmaNumberProvideRmaNumberProvideRmaNumberInputValidationErrorViolationsReturnRmaNumberViolationConstraintCharacterLimit(
    BaseModel
):
    min_length: int = Field(alias="minLength")
    max_length: int = Field(alias="maxLength")


class ProvideRmaNumberProvideRmaNumberReturnActionNotPermittedError(BaseModel):
    typename__: Literal["ReturnActionNotPermittedError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    available_actions: Optional[
        list[
            "ProvideRmaNumberProvideRmaNumberReturnActionNotPermittedErrorAvailableActions"
        ]
    ] = Field(alias="availableActions")


class ProvideRmaNumberProvideRmaNumberReturnActionNotPermittedErrorAvailableActions(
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


class ProvideRmaNumberProvideRmaNumberReturnNotFoundError(BaseModel):
    typename__: Literal["ReturnNotFoundError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    requested_return_id: str = Field(alias="requestedReturnId")


ProvideRmaNumber.model_rebuild()
ProvideRmaNumberProvideRmaNumberOrderReturn.model_rebuild()
ProvideRmaNumberProvideRmaNumberProvideRmaNumberInputValidationError.model_rebuild()
ProvideRmaNumberProvideRmaNumberProvideRmaNumberInputValidationErrorViolationsReturnRmaNumberViolation.model_rebuild()
ProvideRmaNumberProvideRmaNumberProvideRmaNumberInputValidationErrorViolationsReturnRmaNumberViolationConstraint.model_rebuild()
ProvideRmaNumberProvideRmaNumberReturnActionNotPermittedError.model_rebuild()
