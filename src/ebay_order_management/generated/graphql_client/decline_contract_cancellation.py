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


class DeclineContractCancellation(BaseModel):
    decline_contract_cancellation: Union[
        "DeclineContractCancellationDeclineContractCancellationContractCancellationActionNotPermittedError",
        "DeclineContractCancellationDeclineContractCancellationContractCancellationNotFoundError",
        "DeclineContractCancellationDeclineContractCancellationDeclineCancellationInputValidationError",
        "DeclineContractCancellationDeclineContractCancellationDeclineContractCancellationSuccess",
    ] = Field(alias="declineContractCancellation", discriminator="typename__")


class DeclineContractCancellationDeclineContractCancellationContractCancellationActionNotPermittedError(
    BaseModel
):
    typename__: Literal["ContractCancellationActionNotPermittedError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    available_actions: Optional[
        list[
            "DeclineContractCancellationDeclineContractCancellationContractCancellationActionNotPermittedErrorAvailableActions"
        ]
    ] = Field(alias="availableActions")


class DeclineContractCancellationDeclineContractCancellationContractCancellationActionNotPermittedErrorAvailableActions(
    BaseModel
):
    typename__: Literal[
        "ApproveContractCancellationAction",
        "ContractCancellationAction",
        "DeclineContractCancellationAction",
        "RetryRefundContractCancellationAction",
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class DeclineContractCancellationDeclineContractCancellationContractCancellationNotFoundError(
    BaseModel
):
    typename__: Literal["ContractCancellationNotFoundError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    requested_contract_cancellation_id: str = Field(
        alias="requestedContractCancellationId"
    )


class DeclineContractCancellationDeclineContractCancellationDeclineCancellationInputValidationError(
    BaseModel
):
    typename__: Literal["DeclineCancellationInputValidationError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    violations: list[
        Annotated[
            Union[
                "DeclineContractCancellationDeclineContractCancellationDeclineCancellationInputValidationErrorViolationsDeclineCancellationViolation",
                "DeclineContractCancellationDeclineContractCancellationDeclineCancellationInputValidationErrorViolationsCancellationShippedDateViolation",
                "DeclineContractCancellationDeclineContractCancellationDeclineCancellationInputValidationErrorViolationsCancellationShippingCarrierCodeViolation",
                "DeclineContractCancellationDeclineContractCancellationDeclineCancellationInputValidationErrorViolationsCancellationTrackingNumberViolation",
            ],
            Field(discriminator="typename__"),
        ]
    ]


class DeclineContractCancellationDeclineContractCancellationDeclineCancellationInputValidationErrorViolationsDeclineCancellationViolation(
    BaseModel
):
    typename__: Literal["DeclineCancellationViolation"] = Field(alias="__typename")
    code: str
    display_message: str = Field(alias="displayMessage")


class DeclineContractCancellationDeclineContractCancellationDeclineCancellationInputValidationErrorViolationsCancellationShippedDateViolation(
    BaseModel
):
    typename__: Literal["CancellationShippedDateViolation"] = Field(alias="__typename")
    code: str
    display_message: str = Field(alias="displayMessage")
    constraint: "DeclineContractCancellationDeclineContractCancellationDeclineCancellationInputValidationErrorViolationsCancellationShippedDateViolationConstraint"


class DeclineContractCancellationDeclineContractCancellationDeclineCancellationInputValidationErrorViolationsCancellationShippedDateViolationConstraint(
    BaseModel
):
    from_date: str = Field(alias="fromDate")
    to_date: str = Field(alias="toDate")


class DeclineContractCancellationDeclineContractCancellationDeclineCancellationInputValidationErrorViolationsCancellationShippingCarrierCodeViolation(
    BaseModel
):
    typename__: Literal["CancellationShippingCarrierCodeViolation"] = Field(
        alias="__typename"
    )
    code: str
    display_message: str = Field(alias="displayMessage")
    constraint: "DeclineContractCancellationDeclineContractCancellationDeclineCancellationInputValidationErrorViolationsCancellationShippingCarrierCodeViolationConstraint"
    exceeded_length: bool = Field(alias="exceededLength")
    contains_invalid_characters: bool = Field(alias="containsInvalidCharacters")


class DeclineContractCancellationDeclineContractCancellationDeclineCancellationInputValidationErrorViolationsCancellationShippingCarrierCodeViolationConstraint(
    BaseModel
):
    character_limit: "DeclineContractCancellationDeclineContractCancellationDeclineCancellationInputValidationErrorViolationsCancellationShippingCarrierCodeViolationConstraintCharacterLimit" = Field(
        alias="characterLimit"
    )


class DeclineContractCancellationDeclineContractCancellationDeclineCancellationInputValidationErrorViolationsCancellationShippingCarrierCodeViolationConstraintCharacterLimit(
    BaseModel
):
    min_length: int = Field(alias="minLength")
    max_length: int = Field(alias="maxLength")


class DeclineContractCancellationDeclineContractCancellationDeclineCancellationInputValidationErrorViolationsCancellationTrackingNumberViolation(
    BaseModel
):
    typename__: Literal["CancellationTrackingNumberViolation"] = Field(
        alias="__typename"
    )
    code: str
    display_message: str = Field(alias="displayMessage")
    constraint: "DeclineContractCancellationDeclineContractCancellationDeclineCancellationInputValidationErrorViolationsCancellationTrackingNumberViolationConstraint"
    exceeded_length: bool = Field(alias="exceededLength")
    contains_invalid_characters: bool = Field(alias="containsInvalidCharacters")


class DeclineContractCancellationDeclineContractCancellationDeclineCancellationInputValidationErrorViolationsCancellationTrackingNumberViolationConstraint(
    BaseModel
):
    character_limit: "DeclineContractCancellationDeclineContractCancellationDeclineCancellationInputValidationErrorViolationsCancellationTrackingNumberViolationConstraintCharacterLimit" = Field(
        alias="characterLimit"
    )


class DeclineContractCancellationDeclineContractCancellationDeclineCancellationInputValidationErrorViolationsCancellationTrackingNumberViolationConstraintCharacterLimit(
    BaseModel
):
    min_length: int = Field(alias="minLength")
    max_length: int = Field(alias="maxLength")


class DeclineContractCancellationDeclineContractCancellationDeclineContractCancellationSuccess(
    BaseModel
):
    typename__: Literal["DeclineContractCancellationSuccess"] = Field(
        alias="__typename"
    )
    contract_cancellation: "DeclineContractCancellationDeclineContractCancellationDeclineContractCancellationSuccessContractCancellation" = Field(
        alias="contractCancellation"
    )


class DeclineContractCancellationDeclineContractCancellationDeclineContractCancellationSuccessContractCancellation(
    BaseModel
):
    typename__: Literal[
        "ContractCancellation",
        "ItemCommitmentCancellation",
        "OrderCancellation",
        "PurchaseQuoteCancellation",
    ] = Field(alias="__typename")
    cancellation_id: str = Field(alias="cancellationId")
    status: "DeclineContractCancellationDeclineContractCancellationDeclineContractCancellationSuccessContractCancellationStatus"
    closed_at: Optional[str] = Field(alias="closedAt")
    reason: "DeclineContractCancellationDeclineContractCancellationDeclineContractCancellationSuccessContractCancellationReason"
    refunds: Optional[
        list[
            "DeclineContractCancellationDeclineContractCancellationDeclineContractCancellationSuccessContractCancellationRefunds"
        ]
    ]
    requested_at: str = Field(alias="requestedAt")
    requester: PostPurchaseActorRole
    requester_note: Optional[str] = Field(alias="requesterNote")


class DeclineContractCancellationDeclineContractCancellationDeclineContractCancellationSuccessContractCancellationStatus(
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


class DeclineContractCancellationDeclineContractCancellationDeclineContractCancellationSuccessContractCancellationReason(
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


class DeclineContractCancellationDeclineContractCancellationDeclineContractCancellationSuccessContractCancellationRefunds(
    BaseModel
):
    refund_id: str = Field(alias="refundId")


DeclineContractCancellation.model_rebuild()
DeclineContractCancellationDeclineContractCancellationContractCancellationActionNotPermittedError.model_rebuild()
DeclineContractCancellationDeclineContractCancellationDeclineCancellationInputValidationError.model_rebuild()
DeclineContractCancellationDeclineContractCancellationDeclineCancellationInputValidationErrorViolationsCancellationShippedDateViolation.model_rebuild()
DeclineContractCancellationDeclineContractCancellationDeclineCancellationInputValidationErrorViolationsCancellationShippingCarrierCodeViolation.model_rebuild()
DeclineContractCancellationDeclineContractCancellationDeclineCancellationInputValidationErrorViolationsCancellationShippingCarrierCodeViolationConstraint.model_rebuild()
DeclineContractCancellationDeclineContractCancellationDeclineCancellationInputValidationErrorViolationsCancellationTrackingNumberViolation.model_rebuild()
DeclineContractCancellationDeclineContractCancellationDeclineCancellationInputValidationErrorViolationsCancellationTrackingNumberViolationConstraint.model_rebuild()
DeclineContractCancellationDeclineContractCancellationDeclineContractCancellationSuccess.model_rebuild()
DeclineContractCancellationDeclineContractCancellationDeclineContractCancellationSuccessContractCancellation.model_rebuild()
