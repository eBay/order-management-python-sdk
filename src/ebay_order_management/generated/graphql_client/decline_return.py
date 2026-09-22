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


class DeclineReturn(BaseModel):
    decline_return: Union[
        "DeclineReturnDeclineReturnDeclineReturnInputValidationError",
        "DeclineReturnDeclineReturnOrderReturn",
        "DeclineReturnDeclineReturnReturnActionNotPermittedError",
        "DeclineReturnDeclineReturnReturnNotFoundError",
    ] = Field(alias="declineReturn", discriminator="typename__")


class DeclineReturnDeclineReturnDeclineReturnInputValidationError(BaseModel):
    typename__: Literal["DeclineReturnInputValidationError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    violations: list[
        Annotated[
            Union[
                "DeclineReturnDeclineReturnDeclineReturnInputValidationErrorViolationsDeclineReturnInputViolation",
                "DeclineReturnDeclineReturnDeclineReturnInputValidationErrorViolationsReturnNoteViolation",
            ],
            Field(discriminator="typename__"),
        ]
    ]


class DeclineReturnDeclineReturnDeclineReturnInputValidationErrorViolationsDeclineReturnInputViolation(
    BaseModel
):
    typename__: Literal["DeclineReturnInputViolation"] = Field(alias="__typename")
    code: str
    display_message: str = Field(alias="displayMessage")


class DeclineReturnDeclineReturnDeclineReturnInputValidationErrorViolationsReturnNoteViolation(
    BaseModel
):
    typename__: Literal["ReturnNoteViolation"] = Field(alias="__typename")
    code: str
    display_message: str = Field(alias="displayMessage")
    code: str
    display_message: str = Field(alias="displayMessage")
    exceeded_length: bool = Field(alias="exceededLength")
    constraint: "DeclineReturnDeclineReturnDeclineReturnInputValidationErrorViolationsReturnNoteViolationConstraint"


class DeclineReturnDeclineReturnDeclineReturnInputValidationErrorViolationsReturnNoteViolationConstraint(
    BaseModel
):
    character_limit: "DeclineReturnDeclineReturnDeclineReturnInputValidationErrorViolationsReturnNoteViolationConstraintCharacterLimit" = Field(
        alias="characterLimit"
    )


class DeclineReturnDeclineReturnDeclineReturnInputValidationErrorViolationsReturnNoteViolationConstraintCharacterLimit(
    BaseModel
):
    min_length: int = Field(alias="minLength")
    max_length: int = Field(alias="maxLength")


class DeclineReturnDeclineReturnOrderReturn(BaseModel):
    typename__: Literal["OrderReturn"] = Field(alias="__typename")
    return_id: str = Field(alias="returnId")
    status: Union[
        "DeclineReturnDeclineReturnOrderReturnStatusReturnStatus",
        "DeclineReturnDeclineReturnOrderReturnStatusReturnCancelled",
        "DeclineReturnDeclineReturnOrderReturnStatusReturnClosed",
        "DeclineReturnDeclineReturnOrderReturnStatusReturnDeclined",
        "DeclineReturnDeclineReturnOrderReturnStatusReturnOpen",
        "DeclineReturnDeclineReturnOrderReturnStatusReturnRequested",
    ] = Field(discriminator="typename__")


class DeclineReturnDeclineReturnOrderReturnStatusReturnStatus(BaseModel):
    typename__: Literal["ReturnStatus"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class DeclineReturnDeclineReturnOrderReturnStatusReturnCancelled(BaseModel):
    typename__: Literal["ReturnCancelled"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class DeclineReturnDeclineReturnOrderReturnStatusReturnClosed(BaseModel):
    typename__: Literal["ReturnClosed"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class DeclineReturnDeclineReturnOrderReturnStatusReturnDeclined(BaseModel):
    typename__: Literal["ReturnDeclined"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class DeclineReturnDeclineReturnOrderReturnStatusReturnOpen(BaseModel):
    typename__: Literal["ReturnOpen"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class DeclineReturnDeclineReturnOrderReturnStatusReturnRequested(BaseModel):
    typename__: Literal["ReturnRequested"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class DeclineReturnDeclineReturnReturnActionNotPermittedError(BaseModel):
    typename__: Literal["ReturnActionNotPermittedError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    available_actions: Optional[
        list[
            Annotated[
                Union[
                    "DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsReturnAction",
                    "DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsApproveReturnAction",
                    "DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsDeclineReturnAction",
                    "DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsNegotiateOnReturnAction",
                    "DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsProcessReturnRefundAction",
                    "DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsProvideRmaNumberReturnAction",
                    "DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsProvideShipmentInfoReturnAction",
                    "DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsRecordReturnReceivedAction",
                    "DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralAction",
                    "DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsSendMessageReturnAction",
                ],
                Field(discriminator="typename__"),
            ]
        ]
    ] = Field(alias="availableActions")


class DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsReturnAction(
    BaseModel
):
    typename__: Literal["ReturnAction"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsApproveReturnAction(
    BaseModel
):
    typename__: Literal["ApproveReturnAction"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsDeclineReturnAction(
    BaseModel
):
    typename__: Literal["DeclineReturnAction"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsNegotiateOnReturnAction(
    BaseModel
):
    typename__: Literal["NegotiateOnReturnAction"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsProcessReturnRefundAction(
    BaseModel
):
    typename__: Literal["ProcessReturnRefundAction"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsProvideRmaNumberReturnAction(
    BaseModel
):
    typename__: Literal["ProvideRmaNumberReturnAction"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsProvideShipmentInfoReturnAction(
    BaseModel
):
    typename__: Literal["ProvideShipmentInfoReturnAction"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsRecordReturnReceivedAction(
    BaseModel
):
    typename__: Literal["RecordReturnReceivedAction"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralAction(
    BaseModel
):
    typename__: Literal["ReturnReferralAction"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")
    referral_reasons: list[
        Annotated[
            Union[
                "DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsDamagedItemReturned",
                "DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsNoRefundForReturnShipping",
                "DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsOtherReferralReason",
                "DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsReceivedEmptyBox",
                "DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsRefundNotReceived",
                "DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsRefundedBuyer",
                "DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsReplacementSent",
                "DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsReturnNotReceived",
                "DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsReturnedWrongItem",
                "DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsUnableToReachAgreement",
                "DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsUnresponsiveTradingPartner",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="referralReasons")


class DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsDamagedItemReturned(
    BaseModel
):
    typename__: Literal["DamagedItemReturned"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsNoRefundForReturnShipping(
    BaseModel
):
    typename__: Literal["NoRefundForReturnShipping"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsOtherReferralReason(
    BaseModel
):
    typename__: Literal["OtherReferralReason"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsReceivedEmptyBox(
    BaseModel
):
    typename__: Literal["ReceivedEmptyBox"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsRefundNotReceived(
    BaseModel
):
    typename__: Literal["RefundNotReceived"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsRefundedBuyer(
    BaseModel
):
    typename__: Literal["RefundedBuyer"] = Field(alias="__typename")


class DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsReplacementSent(
    BaseModel
):
    typename__: Literal["ReplacementSent"] = Field(alias="__typename")


class DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsReturnNotReceived(
    BaseModel
):
    typename__: Literal["ReturnNotReceived"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsReturnedWrongItem(
    BaseModel
):
    typename__: Literal["ReturnedWrongItem"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsUnableToReachAgreement(
    BaseModel
):
    typename__: Literal["UnableToReachAgreement"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsUnresponsiveTradingPartner(
    BaseModel
):
    typename__: Literal["UnresponsiveTradingPartner"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsSendMessageReturnAction(
    BaseModel
):
    typename__: Literal["SendMessageReturnAction"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class DeclineReturnDeclineReturnReturnNotFoundError(BaseModel):
    typename__: Literal["ReturnNotFoundError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    requested_return_id: str = Field(alias="requestedReturnId")


DeclineReturn.model_rebuild()
DeclineReturnDeclineReturnDeclineReturnInputValidationError.model_rebuild()
DeclineReturnDeclineReturnDeclineReturnInputValidationErrorViolationsReturnNoteViolation.model_rebuild()
DeclineReturnDeclineReturnDeclineReturnInputValidationErrorViolationsReturnNoteViolationConstraint.model_rebuild()
DeclineReturnDeclineReturnOrderReturn.model_rebuild()
DeclineReturnDeclineReturnReturnActionNotPermittedError.model_rebuild()
DeclineReturnDeclineReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralAction.model_rebuild()
