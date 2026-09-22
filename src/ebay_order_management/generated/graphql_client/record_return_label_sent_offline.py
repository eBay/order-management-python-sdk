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


class RecordReturnLabelSentOffline(BaseModel):
    record_return_label_sent_offline: Union[
        "RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineOrderReturn",
        "RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineRecordReturnLabelSentOfflineInputValidationError",
        "RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineReturnActionNotPermittedError",
        "RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineReturnNotFoundError",
    ] = Field(alias="recordReturnLabelSentOffline", discriminator="typename__")


class RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineOrderReturn(BaseModel):
    typename__: Literal["OrderReturn"] = Field(alias="__typename")
    return_id: str = Field(alias="returnId")
    status: Union[
        "RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineOrderReturnStatusReturnStatus",
        "RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineOrderReturnStatusReturnCancelled",
        "RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineOrderReturnStatusReturnClosed",
        "RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineOrderReturnStatusReturnDeclined",
        "RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineOrderReturnStatusReturnOpen",
        "RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineOrderReturnStatusReturnRequested",
    ] = Field(discriminator="typename__")
    closed_at: Optional[str] = Field(alias="closedAt")
    requested_at: str = Field(alias="requestedAt")
    requester: PostPurchaseActorRole


class RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineOrderReturnStatusReturnStatus(
    BaseModel
):
    typename__: Literal["ReturnStatus"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineOrderReturnStatusReturnCancelled(
    BaseModel
):
    typename__: Literal["ReturnCancelled"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineOrderReturnStatusReturnClosed(
    BaseModel
):
    typename__: Literal["ReturnClosed"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineOrderReturnStatusReturnDeclined(
    BaseModel
):
    typename__: Literal["ReturnDeclined"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineOrderReturnStatusReturnOpen(
    BaseModel
):
    typename__: Literal["ReturnOpen"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineOrderReturnStatusReturnRequested(
    BaseModel
):
    typename__: Literal["ReturnRequested"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineRecordReturnLabelSentOfflineInputValidationError(
    BaseModel
):
    typename__: Literal["RecordReturnLabelSentOfflineInputValidationError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    violations: list[
        Annotated[
            Union[
                "RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineRecordReturnLabelSentOfflineInputValidationErrorViolationsRecordReturnLabelSentOfflineInputViolation",
                "RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineRecordReturnLabelSentOfflineInputValidationErrorViolationsReturnShippingCarrierNameViolation",
                "RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineRecordReturnLabelSentOfflineInputValidationErrorViolationsReturnTrackingNumberViolation",
            ],
            Field(discriminator="typename__"),
        ]
    ]


class RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineRecordReturnLabelSentOfflineInputValidationErrorViolationsRecordReturnLabelSentOfflineInputViolation(
    BaseModel
):
    typename__: Literal["RecordReturnLabelSentOfflineInputViolation"] = Field(
        alias="__typename"
    )
    code: str
    display_message: str = Field(alias="displayMessage")


class RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineRecordReturnLabelSentOfflineInputValidationErrorViolationsReturnShippingCarrierNameViolation(
    BaseModel
):
    typename__: Literal["ReturnShippingCarrierNameViolation"] = Field(
        alias="__typename"
    )
    code: str
    display_message: str = Field(alias="displayMessage")
    code: str
    display_message: str = Field(alias="displayMessage")
    contains_invalid_characters: bool = Field(alias="containsInvalidCharacters")
    exceeded_length: bool = Field(alias="exceededLength")
    constraint: "RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineRecordReturnLabelSentOfflineInputValidationErrorViolationsReturnShippingCarrierNameViolationConstraint"


class RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineRecordReturnLabelSentOfflineInputValidationErrorViolationsReturnShippingCarrierNameViolationConstraint(
    BaseModel
):
    character_limit: "RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineRecordReturnLabelSentOfflineInputValidationErrorViolationsReturnShippingCarrierNameViolationConstraintCharacterLimit" = Field(
        alias="characterLimit"
    )


class RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineRecordReturnLabelSentOfflineInputValidationErrorViolationsReturnShippingCarrierNameViolationConstraintCharacterLimit(
    BaseModel
):
    min_length: int = Field(alias="minLength")
    max_length: int = Field(alias="maxLength")


class RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineRecordReturnLabelSentOfflineInputValidationErrorViolationsReturnTrackingNumberViolation(
    BaseModel
):
    typename__: Literal["ReturnTrackingNumberViolation"] = Field(alias="__typename")
    code: str
    display_message: str = Field(alias="displayMessage")
    code: str
    display_message: str = Field(alias="displayMessage")
    contains_invalid_characters: bool = Field(alias="containsInvalidCharacters")
    exceeded_length: bool = Field(alias="exceededLength")
    duplicate_tracking_number: bool = Field(alias="duplicateTrackingNumber")
    constraint: "RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineRecordReturnLabelSentOfflineInputValidationErrorViolationsReturnTrackingNumberViolationConstraint"


class RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineRecordReturnLabelSentOfflineInputValidationErrorViolationsReturnTrackingNumberViolationConstraint(
    BaseModel
):
    character_limit: "RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineRecordReturnLabelSentOfflineInputValidationErrorViolationsReturnTrackingNumberViolationConstraintCharacterLimit" = Field(
        alias="characterLimit"
    )


class RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineRecordReturnLabelSentOfflineInputValidationErrorViolationsReturnTrackingNumberViolationConstraintCharacterLimit(
    BaseModel
):
    min_length: int = Field(alias="minLength")
    max_length: int = Field(alias="maxLength")


class RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineReturnActionNotPermittedError(
    BaseModel
):
    typename__: Literal["ReturnActionNotPermittedError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    available_actions: Optional[
        list[
            "RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineReturnActionNotPermittedErrorAvailableActions"
        ]
    ] = Field(alias="availableActions")


class RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineReturnActionNotPermittedErrorAvailableActions(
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


class RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineReturnNotFoundError(
    BaseModel
):
    typename__: Literal["ReturnNotFoundError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    requested_return_id: str = Field(alias="requestedReturnId")


RecordReturnLabelSentOffline.model_rebuild()
RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineOrderReturn.model_rebuild()
RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineRecordReturnLabelSentOfflineInputValidationError.model_rebuild()
RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineRecordReturnLabelSentOfflineInputValidationErrorViolationsReturnShippingCarrierNameViolation.model_rebuild()
RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineRecordReturnLabelSentOfflineInputValidationErrorViolationsReturnShippingCarrierNameViolationConstraint.model_rebuild()
RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineRecordReturnLabelSentOfflineInputValidationErrorViolationsReturnTrackingNumberViolation.model_rebuild()
RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineRecordReturnLabelSentOfflineInputValidationErrorViolationsReturnTrackingNumberViolationConstraint.model_rebuild()
RecordReturnLabelSentOfflineRecordReturnLabelSentOfflineReturnActionNotPermittedError.model_rebuild()
