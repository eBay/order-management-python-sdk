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


class ApproveReturn(BaseModel):
    approve_return: Union[
        "ApproveReturnApproveReturnApproveReturnInputValidationError",
        "ApproveReturnApproveReturnOrderReturn",
        "ApproveReturnApproveReturnReturnActionNotPermittedError",
        "ApproveReturnApproveReturnReturnNotFoundError",
    ] = Field(alias="approveReturn", discriminator="typename__")


class ApproveReturnApproveReturnApproveReturnInputValidationError(BaseModel):
    typename__: Literal["ApproveReturnInputValidationError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    violations: list[
        "ApproveReturnApproveReturnApproveReturnInputValidationErrorViolations"
    ]


class ApproveReturnApproveReturnApproveReturnInputValidationErrorViolations(BaseModel):
    typename__: Literal["ApproveReturnInputViolation", "ReturnNoteViolation"] = Field(
        alias="__typename"
    )
    code: str
    display_message: str = Field(alias="displayMessage")


class ApproveReturnApproveReturnOrderReturn(BaseModel):
    typename__: Literal["OrderReturn"] = Field(alias="__typename")
    return_id: str = Field(alias="returnId")
    status: Union[
        "ApproveReturnApproveReturnOrderReturnStatusReturnStatus",
        "ApproveReturnApproveReturnOrderReturnStatusReturnCancelled",
        "ApproveReturnApproveReturnOrderReturnStatusReturnClosed",
        "ApproveReturnApproveReturnOrderReturnStatusReturnDeclined",
        "ApproveReturnApproveReturnOrderReturnStatusReturnOpen",
        "ApproveReturnApproveReturnOrderReturnStatusReturnRequested",
    ] = Field(discriminator="typename__")


class ApproveReturnApproveReturnOrderReturnStatusReturnStatus(BaseModel):
    typename__: Literal["ReturnStatus"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class ApproveReturnApproveReturnOrderReturnStatusReturnCancelled(BaseModel):
    typename__: Literal["ReturnCancelled"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class ApproveReturnApproveReturnOrderReturnStatusReturnClosed(BaseModel):
    typename__: Literal["ReturnClosed"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class ApproveReturnApproveReturnOrderReturnStatusReturnDeclined(BaseModel):
    typename__: Literal["ReturnDeclined"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class ApproveReturnApproveReturnOrderReturnStatusReturnOpen(BaseModel):
    typename__: Literal["ReturnOpen"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class ApproveReturnApproveReturnOrderReturnStatusReturnRequested(BaseModel):
    typename__: Literal["ReturnRequested"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class ApproveReturnApproveReturnReturnActionNotPermittedError(BaseModel):
    typename__: Literal["ReturnActionNotPermittedError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    available_actions: Optional[
        list[
            Annotated[
                Union[
                    "ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsReturnAction",
                    "ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsApproveReturnAction",
                    "ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsDeclineReturnAction",
                    "ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsNegotiateOnReturnAction",
                    "ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsProcessReturnRefundAction",
                    "ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsProvideRmaNumberReturnAction",
                    "ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsProvideShipmentInfoReturnAction",
                    "ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsRecordReturnReceivedAction",
                    "ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralAction",
                    "ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsSendMessageReturnAction",
                ],
                Field(discriminator="typename__"),
            ]
        ]
    ] = Field(alias="availableActions")


class ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsReturnAction(
    BaseModel
):
    typename__: Literal["ReturnAction"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsApproveReturnAction(
    BaseModel
):
    typename__: Literal["ApproveReturnAction"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsDeclineReturnAction(
    BaseModel
):
    typename__: Literal["DeclineReturnAction"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsNegotiateOnReturnAction(
    BaseModel
):
    typename__: Literal["NegotiateOnReturnAction"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsProcessReturnRefundAction(
    BaseModel
):
    typename__: Literal["ProcessReturnRefundAction"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsProvideRmaNumberReturnAction(
    BaseModel
):
    typename__: Literal["ProvideRmaNumberReturnAction"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsProvideShipmentInfoReturnAction(
    BaseModel
):
    typename__: Literal["ProvideShipmentInfoReturnAction"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsRecordReturnReceivedAction(
    BaseModel
):
    typename__: Literal["RecordReturnReceivedAction"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralAction(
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
                "ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsDamagedItemReturned",
                "ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsNoRefundForReturnShipping",
                "ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsOtherReferralReason",
                "ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsReceivedEmptyBox",
                "ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsRefundNotReceived",
                "ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsRefundedBuyer",
                "ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsReplacementSent",
                "ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsReturnNotReceived",
                "ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsReturnedWrongItem",
                "ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsUnableToReachAgreement",
                "ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsUnresponsiveTradingPartner",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="referralReasons")


class ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsDamagedItemReturned(
    BaseModel
):
    typename__: Literal["DamagedItemReturned"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsNoRefundForReturnShipping(
    BaseModel
):
    typename__: Literal["NoRefundForReturnShipping"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsOtherReferralReason(
    BaseModel
):
    typename__: Literal["OtherReferralReason"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsReceivedEmptyBox(
    BaseModel
):
    typename__: Literal["ReceivedEmptyBox"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsRefundNotReceived(
    BaseModel
):
    typename__: Literal["RefundNotReceived"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsRefundedBuyer(
    BaseModel
):
    typename__: Literal["RefundedBuyer"] = Field(alias="__typename")


class ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsReplacementSent(
    BaseModel
):
    typename__: Literal["ReplacementSent"] = Field(alias="__typename")


class ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsReturnNotReceived(
    BaseModel
):
    typename__: Literal["ReturnNotReceived"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsReturnedWrongItem(
    BaseModel
):
    typename__: Literal["ReturnedWrongItem"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsUnableToReachAgreement(
    BaseModel
):
    typename__: Literal["UnableToReachAgreement"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralActionReferralReasonsUnresponsiveTradingPartner(
    BaseModel
):
    typename__: Literal["UnresponsiveTradingPartner"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsSendMessageReturnAction(
    BaseModel
):
    typename__: Literal["SendMessageReturnAction"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class ApproveReturnApproveReturnReturnNotFoundError(BaseModel):
    typename__: Literal["ReturnNotFoundError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    requested_return_id: str = Field(alias="requestedReturnId")


ApproveReturn.model_rebuild()
ApproveReturnApproveReturnApproveReturnInputValidationError.model_rebuild()
ApproveReturnApproveReturnOrderReturn.model_rebuild()
ApproveReturnApproveReturnReturnActionNotPermittedError.model_rebuild()
ApproveReturnApproveReturnReturnActionNotPermittedErrorAvailableActionsReturnReferralAction.model_rebuild()
