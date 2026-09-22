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
from .enums import PostPurchaseActorRole


class SendReturnMessage(BaseModel):
    send_return_message: Union[
        "SendReturnMessageSendReturnMessageOrderReturn",
        "SendReturnMessageSendReturnMessageReturnActionNotPermittedError",
        "SendReturnMessageSendReturnMessageReturnNotFoundError",
        "SendReturnMessageSendReturnMessageSendReturnMessageInputValidationError",
    ] = Field(alias="sendReturnMessage", discriminator="typename__")


class SendReturnMessageSendReturnMessageOrderReturn(BaseModel):
    typename__: Literal["OrderReturn"] = Field(alias="__typename")
    return_id: str = Field(alias="returnId")
    status: Union[
        "SendReturnMessageSendReturnMessageOrderReturnStatusReturnStatus",
        "SendReturnMessageSendReturnMessageOrderReturnStatusReturnCancelled",
        "SendReturnMessageSendReturnMessageOrderReturnStatusReturnClosed",
        "SendReturnMessageSendReturnMessageOrderReturnStatusReturnDeclined",
        "SendReturnMessageSendReturnMessageOrderReturnStatusReturnOpen",
        "SendReturnMessageSendReturnMessageOrderReturnStatusReturnRequested",
    ] = Field(discriminator="typename__")
    closed_at: Optional[str] = Field(alias="closedAt")
    requester: PostPurchaseActorRole
    requested_at: str = Field(alias="requestedAt")


class SendReturnMessageSendReturnMessageOrderReturnStatusReturnStatus(BaseModel):
    typename__: Literal["ReturnStatus"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class SendReturnMessageSendReturnMessageOrderReturnStatusReturnCancelled(BaseModel):
    typename__: Literal["ReturnCancelled"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class SendReturnMessageSendReturnMessageOrderReturnStatusReturnClosed(BaseModel):
    typename__: Literal["ReturnClosed"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class SendReturnMessageSendReturnMessageOrderReturnStatusReturnDeclined(BaseModel):
    typename__: Literal["ReturnDeclined"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class SendReturnMessageSendReturnMessageOrderReturnStatusReturnOpen(BaseModel):
    typename__: Literal["ReturnOpen"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class SendReturnMessageSendReturnMessageOrderReturnStatusReturnRequested(BaseModel):
    typename__: Literal["ReturnRequested"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class SendReturnMessageSendReturnMessageReturnActionNotPermittedError(BaseModel):
    typename__: Literal["ReturnActionNotPermittedError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    available_actions: Optional[
        list[
            "SendReturnMessageSendReturnMessageReturnActionNotPermittedErrorAvailableActions"
        ]
    ] = Field(alias="availableActions")


class SendReturnMessageSendReturnMessageReturnActionNotPermittedErrorAvailableActions(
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


class SendReturnMessageSendReturnMessageReturnNotFoundError(BaseModel):
    typename__: Literal["ReturnNotFoundError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    requested_return_id: str = Field(alias="requestedReturnId")


class SendReturnMessageSendReturnMessageSendReturnMessageInputValidationError(
    BaseModel
):
    typename__: Literal["SendReturnMessageInputValidationError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    violations: list[
        Annotated[
            Union[
                "SendReturnMessageSendReturnMessageSendReturnMessageInputValidationErrorViolationsSendMessageInputViolation",
                "SendReturnMessageSendReturnMessageSendReturnMessageInputValidationErrorViolationsReturnNoteViolation",
            ],
            Field(discriminator="typename__"),
        ]
    ]


class SendReturnMessageSendReturnMessageSendReturnMessageInputValidationErrorViolationsSendMessageInputViolation(
    BaseModel
):
    typename__: Literal["SendMessageInputViolation"] = Field(alias="__typename")
    code: str
    display_message: str = Field(alias="displayMessage")


class SendReturnMessageSendReturnMessageSendReturnMessageInputValidationErrorViolationsReturnNoteViolation(
    BaseModel
):
    typename__: Literal["ReturnNoteViolation"] = Field(alias="__typename")
    code: str
    display_message: str = Field(alias="displayMessage")
    code: str
    display_message: str = Field(alias="displayMessage")
    exceeded_length: bool = Field(alias="exceededLength")
    constraint: "SendReturnMessageSendReturnMessageSendReturnMessageInputValidationErrorViolationsReturnNoteViolationConstraint"


class SendReturnMessageSendReturnMessageSendReturnMessageInputValidationErrorViolationsReturnNoteViolationConstraint(
    BaseModel
):
    character_limit: "SendReturnMessageSendReturnMessageSendReturnMessageInputValidationErrorViolationsReturnNoteViolationConstraintCharacterLimit" = Field(
        alias="characterLimit"
    )


class SendReturnMessageSendReturnMessageSendReturnMessageInputValidationErrorViolationsReturnNoteViolationConstraintCharacterLimit(
    BaseModel
):
    min_length: int = Field(alias="minLength")
    max_length: int = Field(alias="maxLength")


SendReturnMessage.model_rebuild()
SendReturnMessageSendReturnMessageOrderReturn.model_rebuild()
SendReturnMessageSendReturnMessageReturnActionNotPermittedError.model_rebuild()
SendReturnMessageSendReturnMessageSendReturnMessageInputValidationError.model_rebuild()
SendReturnMessageSendReturnMessageSendReturnMessageInputValidationErrorViolationsReturnNoteViolation.model_rebuild()
SendReturnMessageSendReturnMessageSendReturnMessageInputValidationErrorViolationsReturnNoteViolationConstraint.model_rebuild()
