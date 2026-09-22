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


class AttachReturnShipmentLabel(BaseModel):
    attach_return_shipment_label: Union[
        "AttachReturnShipmentLabelAttachReturnShipmentLabelAttachReturnShipmentLabelInputValidationError",
        "AttachReturnShipmentLabelAttachReturnShipmentLabelMultipleReturnLabelsNotSupportedError",
        "AttachReturnShipmentLabelAttachReturnShipmentLabelOrderReturn",
        "AttachReturnShipmentLabelAttachReturnShipmentLabelReturnActionNotPermittedError",
        "AttachReturnShipmentLabelAttachReturnShipmentLabelReturnNotFoundError",
        "AttachReturnShipmentLabelAttachReturnShipmentLabelReturnShipmentLabelNotFoundError",
        "AttachReturnShipmentLabelAttachReturnShipmentLabelReturnShippingLabelRequiredError",
    ] = Field(alias="attachReturnShipmentLabel", discriminator="typename__")


class AttachReturnShipmentLabelAttachReturnShipmentLabelAttachReturnShipmentLabelInputValidationError(
    BaseModel
):
    typename__: Literal["AttachReturnShipmentLabelInputValidationError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    violations: list[
        Annotated[
            Union[
                "AttachReturnShipmentLabelAttachReturnShipmentLabelAttachReturnShipmentLabelInputValidationErrorViolationsAttachReturnShipmentLabelInputViolation",
                "AttachReturnShipmentLabelAttachReturnShipmentLabelAttachReturnShipmentLabelInputValidationErrorViolationsReturnShippingCarrierNameViolation",
                "AttachReturnShipmentLabelAttachReturnShipmentLabelAttachReturnShipmentLabelInputValidationErrorViolationsReturnTrackingNumberViolation",
            ],
            Field(discriminator="typename__"),
        ]
    ]


class AttachReturnShipmentLabelAttachReturnShipmentLabelAttachReturnShipmentLabelInputValidationErrorViolationsAttachReturnShipmentLabelInputViolation(
    BaseModel
):
    typename__: Literal["AttachReturnShipmentLabelInputViolation"] = Field(
        alias="__typename"
    )
    code: str
    display_message: str = Field(alias="displayMessage")


class AttachReturnShipmentLabelAttachReturnShipmentLabelAttachReturnShipmentLabelInputValidationErrorViolationsReturnShippingCarrierNameViolation(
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
    constraint: "AttachReturnShipmentLabelAttachReturnShipmentLabelAttachReturnShipmentLabelInputValidationErrorViolationsReturnShippingCarrierNameViolationConstraint"


class AttachReturnShipmentLabelAttachReturnShipmentLabelAttachReturnShipmentLabelInputValidationErrorViolationsReturnShippingCarrierNameViolationConstraint(
    BaseModel
):
    character_limit: "AttachReturnShipmentLabelAttachReturnShipmentLabelAttachReturnShipmentLabelInputValidationErrorViolationsReturnShippingCarrierNameViolationConstraintCharacterLimit" = Field(
        alias="characterLimit"
    )


class AttachReturnShipmentLabelAttachReturnShipmentLabelAttachReturnShipmentLabelInputValidationErrorViolationsReturnShippingCarrierNameViolationConstraintCharacterLimit(
    BaseModel
):
    min_length: int = Field(alias="minLength")
    max_length: int = Field(alias="maxLength")


class AttachReturnShipmentLabelAttachReturnShipmentLabelAttachReturnShipmentLabelInputValidationErrorViolationsReturnTrackingNumberViolation(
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
    constraint: "AttachReturnShipmentLabelAttachReturnShipmentLabelAttachReturnShipmentLabelInputValidationErrorViolationsReturnTrackingNumberViolationConstraint"


class AttachReturnShipmentLabelAttachReturnShipmentLabelAttachReturnShipmentLabelInputValidationErrorViolationsReturnTrackingNumberViolationConstraint(
    BaseModel
):
    character_limit: "AttachReturnShipmentLabelAttachReturnShipmentLabelAttachReturnShipmentLabelInputValidationErrorViolationsReturnTrackingNumberViolationConstraintCharacterLimit" = Field(
        alias="characterLimit"
    )


class AttachReturnShipmentLabelAttachReturnShipmentLabelAttachReturnShipmentLabelInputValidationErrorViolationsReturnTrackingNumberViolationConstraintCharacterLimit(
    BaseModel
):
    min_length: int = Field(alias="minLength")
    max_length: int = Field(alias="maxLength")


class AttachReturnShipmentLabelAttachReturnShipmentLabelMultipleReturnLabelsNotSupportedError(
    BaseModel
):
    typename__: Literal["MultipleReturnLabelsNotSupportedError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class AttachReturnShipmentLabelAttachReturnShipmentLabelOrderReturn(BaseModel):
    typename__: Literal["OrderReturn"] = Field(alias="__typename")
    return_id: str = Field(alias="returnId")
    status: Union[
        "AttachReturnShipmentLabelAttachReturnShipmentLabelOrderReturnStatusReturnStatus",
        "AttachReturnShipmentLabelAttachReturnShipmentLabelOrderReturnStatusReturnCancelled",
        "AttachReturnShipmentLabelAttachReturnShipmentLabelOrderReturnStatusReturnClosed",
        "AttachReturnShipmentLabelAttachReturnShipmentLabelOrderReturnStatusReturnDeclined",
        "AttachReturnShipmentLabelAttachReturnShipmentLabelOrderReturnStatusReturnOpen",
        "AttachReturnShipmentLabelAttachReturnShipmentLabelOrderReturnStatusReturnRequested",
    ] = Field(discriminator="typename__")


class AttachReturnShipmentLabelAttachReturnShipmentLabelOrderReturnStatusReturnStatus(
    BaseModel
):
    typename__: Literal["ReturnStatus"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class AttachReturnShipmentLabelAttachReturnShipmentLabelOrderReturnStatusReturnCancelled(
    BaseModel
):
    typename__: Literal["ReturnCancelled"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class AttachReturnShipmentLabelAttachReturnShipmentLabelOrderReturnStatusReturnClosed(
    BaseModel
):
    typename__: Literal["ReturnClosed"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class AttachReturnShipmentLabelAttachReturnShipmentLabelOrderReturnStatusReturnDeclined(
    BaseModel
):
    typename__: Literal["ReturnDeclined"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class AttachReturnShipmentLabelAttachReturnShipmentLabelOrderReturnStatusReturnOpen(
    BaseModel
):
    typename__: Literal["ReturnOpen"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class AttachReturnShipmentLabelAttachReturnShipmentLabelOrderReturnStatusReturnRequested(
    BaseModel
):
    typename__: Literal["ReturnRequested"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class AttachReturnShipmentLabelAttachReturnShipmentLabelReturnActionNotPermittedError(
    BaseModel
):
    typename__: Literal["ReturnActionNotPermittedError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    available_actions: Optional[
        list[
            "AttachReturnShipmentLabelAttachReturnShipmentLabelReturnActionNotPermittedErrorAvailableActions"
        ]
    ] = Field(alias="availableActions")


class AttachReturnShipmentLabelAttachReturnShipmentLabelReturnActionNotPermittedErrorAvailableActions(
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


class AttachReturnShipmentLabelAttachReturnShipmentLabelReturnNotFoundError(BaseModel):
    typename__: Literal["ReturnNotFoundError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    requested_return_id: str = Field(alias="requestedReturnId")


class AttachReturnShipmentLabelAttachReturnShipmentLabelReturnShipmentLabelNotFoundError(
    BaseModel
):
    typename__: Literal["ReturnShipmentLabelNotFoundError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    requested_document_id: list[str] = Field(alias="requestedDocumentId")


class AttachReturnShipmentLabelAttachReturnShipmentLabelReturnShippingLabelRequiredError(
    BaseModel
):
    typename__: Literal["ReturnShippingLabelRequiredError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


AttachReturnShipmentLabel.model_rebuild()
AttachReturnShipmentLabelAttachReturnShipmentLabelAttachReturnShipmentLabelInputValidationError.model_rebuild()
AttachReturnShipmentLabelAttachReturnShipmentLabelAttachReturnShipmentLabelInputValidationErrorViolationsReturnShippingCarrierNameViolation.model_rebuild()
AttachReturnShipmentLabelAttachReturnShipmentLabelAttachReturnShipmentLabelInputValidationErrorViolationsReturnShippingCarrierNameViolationConstraint.model_rebuild()
AttachReturnShipmentLabelAttachReturnShipmentLabelAttachReturnShipmentLabelInputValidationErrorViolationsReturnTrackingNumberViolation.model_rebuild()
AttachReturnShipmentLabelAttachReturnShipmentLabelAttachReturnShipmentLabelInputValidationErrorViolationsReturnTrackingNumberViolationConstraint.model_rebuild()
AttachReturnShipmentLabelAttachReturnShipmentLabelOrderReturn.model_rebuild()
AttachReturnShipmentLabelAttachReturnShipmentLabelReturnActionNotPermittedError.model_rebuild()
