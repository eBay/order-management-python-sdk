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


class SubmitReturnReferral(BaseModel):
    submit_return_referral: Union[
        "SubmitReturnReferralSubmitReturnReferralOrderReturn",
        "SubmitReturnReferralSubmitReturnReferralReturnActionNotPermittedError",
        "SubmitReturnReferralSubmitReturnReferralReturnNotFoundError",
        "SubmitReturnReferralSubmitReturnReferralSubmitReturnReferralInputValidationError",
    ] = Field(alias="submitReturnReferral", discriminator="typename__")


class SubmitReturnReferralSubmitReturnReferralOrderReturn(BaseModel):
    typename__: Literal["OrderReturn"] = Field(alias="__typename")
    return_id: str = Field(alias="returnId")
    status: Union[
        "SubmitReturnReferralSubmitReturnReferralOrderReturnStatusReturnStatus",
        "SubmitReturnReferralSubmitReturnReferralOrderReturnStatusReturnCancelled",
        "SubmitReturnReferralSubmitReturnReferralOrderReturnStatusReturnClosed",
        "SubmitReturnReferralSubmitReturnReferralOrderReturnStatusReturnDeclined",
        "SubmitReturnReferralSubmitReturnReferralOrderReturnStatusReturnOpen",
        "SubmitReturnReferralSubmitReturnReferralOrderReturnStatusReturnRequested",
    ] = Field(discriminator="typename__")
    closed_at: Optional[str] = Field(alias="closedAt")


class SubmitReturnReferralSubmitReturnReferralOrderReturnStatusReturnStatus(BaseModel):
    typename__: Literal["ReturnStatus"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class SubmitReturnReferralSubmitReturnReferralOrderReturnStatusReturnCancelled(
    BaseModel
):
    typename__: Literal["ReturnCancelled"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class SubmitReturnReferralSubmitReturnReferralOrderReturnStatusReturnClosed(BaseModel):
    typename__: Literal["ReturnClosed"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class SubmitReturnReferralSubmitReturnReferralOrderReturnStatusReturnDeclined(
    BaseModel
):
    typename__: Literal["ReturnDeclined"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class SubmitReturnReferralSubmitReturnReferralOrderReturnStatusReturnOpen(BaseModel):
    typename__: Literal["ReturnOpen"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class SubmitReturnReferralSubmitReturnReferralOrderReturnStatusReturnRequested(
    BaseModel
):
    typename__: Literal["ReturnRequested"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class SubmitReturnReferralSubmitReturnReferralReturnActionNotPermittedError(BaseModel):
    typename__: Literal["ReturnActionNotPermittedError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    available_actions: Optional[
        list[
            "SubmitReturnReferralSubmitReturnReferralReturnActionNotPermittedErrorAvailableActions"
        ]
    ] = Field(alias="availableActions")


class SubmitReturnReferralSubmitReturnReferralReturnActionNotPermittedErrorAvailableActions(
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


class SubmitReturnReferralSubmitReturnReferralReturnNotFoundError(BaseModel):
    typename__: Literal["ReturnNotFoundError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    requested_return_id: str = Field(alias="requestedReturnId")


class SubmitReturnReferralSubmitReturnReferralSubmitReturnReferralInputValidationError(
    BaseModel
):
    typename__: Literal["SubmitReturnReferralInputValidationError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    violations: list[
        Annotated[
            Union[
                "SubmitReturnReferralSubmitReturnReferralSubmitReturnReferralInputValidationErrorViolationsSubmitReturnReferralInputViolation",
                "SubmitReturnReferralSubmitReturnReferralSubmitReturnReferralInputValidationErrorViolationsReturnReferralReasonViolation",
            ],
            Field(discriminator="typename__"),
        ]
    ]


class SubmitReturnReferralSubmitReturnReferralSubmitReturnReferralInputValidationErrorViolationsSubmitReturnReferralInputViolation(
    BaseModel
):
    typename__: Literal["SubmitReturnReferralInputViolation"] = Field(
        alias="__typename"
    )
    code: str
    display_message: str = Field(alias="displayMessage")


class SubmitReturnReferralSubmitReturnReferralSubmitReturnReferralInputValidationErrorViolationsReturnReferralReasonViolation(
    BaseModel
):
    typename__: Literal["ReturnReferralReasonViolation"] = Field(alias="__typename")
    code: str
    display_message: str = Field(alias="displayMessage")
    code: str
    display_message: str = Field(alias="displayMessage")
    invalid_referral_reason: bool = Field(alias="invalidReferralReason")
    constraint: "SubmitReturnReferralSubmitReturnReferralSubmitReturnReferralInputValidationErrorViolationsReturnReferralReasonViolationConstraint"


class SubmitReturnReferralSubmitReturnReferralSubmitReturnReferralInputValidationErrorViolationsReturnReferralReasonViolationConstraint(
    BaseModel
):
    valid_referral_reasons: list[
        Annotated[
            Union[
                "SubmitReturnReferralSubmitReturnReferralSubmitReturnReferralInputValidationErrorViolationsReturnReferralReasonViolationConstraintValidReferralReasonsDamagedItemReturned",
                "SubmitReturnReferralSubmitReturnReferralSubmitReturnReferralInputValidationErrorViolationsReturnReferralReasonViolationConstraintValidReferralReasonsNoRefundForReturnShipping",
                "SubmitReturnReferralSubmitReturnReferralSubmitReturnReferralInputValidationErrorViolationsReturnReferralReasonViolationConstraintValidReferralReasonsOtherReferralReason",
                "SubmitReturnReferralSubmitReturnReferralSubmitReturnReferralInputValidationErrorViolationsReturnReferralReasonViolationConstraintValidReferralReasonsReceivedEmptyBox",
                "SubmitReturnReferralSubmitReturnReferralSubmitReturnReferralInputValidationErrorViolationsReturnReferralReasonViolationConstraintValidReferralReasonsRefundNotReceived",
                "SubmitReturnReferralSubmitReturnReferralSubmitReturnReferralInputValidationErrorViolationsReturnReferralReasonViolationConstraintValidReferralReasonsRefundedBuyer",
                "SubmitReturnReferralSubmitReturnReferralSubmitReturnReferralInputValidationErrorViolationsReturnReferralReasonViolationConstraintValidReferralReasonsReplacementSent",
                "SubmitReturnReferralSubmitReturnReferralSubmitReturnReferralInputValidationErrorViolationsReturnReferralReasonViolationConstraintValidReferralReasonsReturnNotReceived",
                "SubmitReturnReferralSubmitReturnReferralSubmitReturnReferralInputValidationErrorViolationsReturnReferralReasonViolationConstraintValidReferralReasonsReturnedWrongItem",
                "SubmitReturnReferralSubmitReturnReferralSubmitReturnReferralInputValidationErrorViolationsReturnReferralReasonViolationConstraintValidReferralReasonsUnableToReachAgreement",
                "SubmitReturnReferralSubmitReturnReferralSubmitReturnReferralInputValidationErrorViolationsReturnReferralReasonViolationConstraintValidReferralReasonsUnresponsiveTradingPartner",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="validReferralReasons")


class SubmitReturnReferralSubmitReturnReferralSubmitReturnReferralInputValidationErrorViolationsReturnReferralReasonViolationConstraintValidReferralReasonsDamagedItemReturned(
    BaseModel
):
    typename__: Literal["DamagedItemReturned"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class SubmitReturnReferralSubmitReturnReferralSubmitReturnReferralInputValidationErrorViolationsReturnReferralReasonViolationConstraintValidReferralReasonsNoRefundForReturnShipping(
    BaseModel
):
    typename__: Literal["NoRefundForReturnShipping"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class SubmitReturnReferralSubmitReturnReferralSubmitReturnReferralInputValidationErrorViolationsReturnReferralReasonViolationConstraintValidReferralReasonsOtherReferralReason(
    BaseModel
):
    typename__: Literal["OtherReferralReason"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class SubmitReturnReferralSubmitReturnReferralSubmitReturnReferralInputValidationErrorViolationsReturnReferralReasonViolationConstraintValidReferralReasonsReceivedEmptyBox(
    BaseModel
):
    typename__: Literal["ReceivedEmptyBox"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class SubmitReturnReferralSubmitReturnReferralSubmitReturnReferralInputValidationErrorViolationsReturnReferralReasonViolationConstraintValidReferralReasonsRefundNotReceived(
    BaseModel
):
    typename__: Literal["RefundNotReceived"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class SubmitReturnReferralSubmitReturnReferralSubmitReturnReferralInputValidationErrorViolationsReturnReferralReasonViolationConstraintValidReferralReasonsRefundedBuyer(
    BaseModel
):
    typename__: Literal["RefundedBuyer"] = Field(alias="__typename")


class SubmitReturnReferralSubmitReturnReferralSubmitReturnReferralInputValidationErrorViolationsReturnReferralReasonViolationConstraintValidReferralReasonsReplacementSent(
    BaseModel
):
    typename__: Literal["ReplacementSent"] = Field(alias="__typename")


class SubmitReturnReferralSubmitReturnReferralSubmitReturnReferralInputValidationErrorViolationsReturnReferralReasonViolationConstraintValidReferralReasonsReturnNotReceived(
    BaseModel
):
    typename__: Literal["ReturnNotReceived"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class SubmitReturnReferralSubmitReturnReferralSubmitReturnReferralInputValidationErrorViolationsReturnReferralReasonViolationConstraintValidReferralReasonsReturnedWrongItem(
    BaseModel
):
    typename__: Literal["ReturnedWrongItem"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class SubmitReturnReferralSubmitReturnReferralSubmitReturnReferralInputValidationErrorViolationsReturnReferralReasonViolationConstraintValidReferralReasonsUnableToReachAgreement(
    BaseModel
):
    typename__: Literal["UnableToReachAgreement"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class SubmitReturnReferralSubmitReturnReferralSubmitReturnReferralInputValidationErrorViolationsReturnReferralReasonViolationConstraintValidReferralReasonsUnresponsiveTradingPartner(
    BaseModel
):
    typename__: Literal["UnresponsiveTradingPartner"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


SubmitReturnReferral.model_rebuild()
SubmitReturnReferralSubmitReturnReferralOrderReturn.model_rebuild()
SubmitReturnReferralSubmitReturnReferralReturnActionNotPermittedError.model_rebuild()
SubmitReturnReferralSubmitReturnReferralSubmitReturnReferralInputValidationError.model_rebuild()
SubmitReturnReferralSubmitReturnReferralSubmitReturnReferralInputValidationErrorViolationsReturnReferralReasonViolation.model_rebuild()
SubmitReturnReferralSubmitReturnReferralSubmitReturnReferralInputValidationErrorViolationsReturnReferralReasonViolationConstraint.model_rebuild()
