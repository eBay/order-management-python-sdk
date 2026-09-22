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


class CreateItemCommitmentCancellation(BaseModel):
    create_item_commitment_cancellation: Union[
        "CreateItemCommitmentCancellationCreateItemCommitmentCancellationCreateItemCommitmentCancellationSuccess",
        "CreateItemCommitmentCancellationCreateItemCommitmentCancellationItemCommitmentCancellationEligibilityError",
        "CreateItemCommitmentCancellationCreateItemCommitmentCancellationItemCommitmentNotFoundError",
    ] = Field(alias="createItemCommitmentCancellation", discriminator="typename__")


class CreateItemCommitmentCancellationCreateItemCommitmentCancellationCreateItemCommitmentCancellationSuccess(
    BaseModel
):
    typename__: Literal["CreateItemCommitmentCancellationSuccess"] = Field(
        alias="__typename"
    )
    item_commitment_cancellation: "CreateItemCommitmentCancellationCreateItemCommitmentCancellationCreateItemCommitmentCancellationSuccessItemCommitmentCancellation" = Field(
        alias="itemCommitmentCancellation"
    )


class CreateItemCommitmentCancellationCreateItemCommitmentCancellationCreateItemCommitmentCancellationSuccessItemCommitmentCancellation(
    BaseModel
):
    cancellation_id: str = Field(alias="cancellationId")
    status: "CreateItemCommitmentCancellationCreateItemCommitmentCancellationCreateItemCommitmentCancellationSuccessItemCommitmentCancellationStatus"
    closed_at: Optional[str] = Field(alias="closedAt")


class CreateItemCommitmentCancellationCreateItemCommitmentCancellationCreateItemCommitmentCancellationSuccessItemCommitmentCancellationStatus(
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


class CreateItemCommitmentCancellationCreateItemCommitmentCancellationItemCommitmentCancellationEligibilityError(
    BaseModel
):
    typename__: Literal["ItemCommitmentCancellationEligibilityError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    ineligibility_reasons: list[
        Annotated[
            Union[
                "CreateItemCommitmentCancellationCreateItemCommitmentCancellationItemCommitmentCancellationEligibilityErrorIneligibilityReasonsItemCommitmentCancellationIneligibilityReason",
                "CreateItemCommitmentCancellationCreateItemCommitmentCancellationItemCommitmentCancellationEligibilityErrorIneligibilityReasonsItemCommitmentCancellationReasonNotAllowed",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="ineligibilityReasons")


class CreateItemCommitmentCancellationCreateItemCommitmentCancellationItemCommitmentCancellationEligibilityErrorIneligibilityReasonsItemCommitmentCancellationIneligibilityReason(
    BaseModel
):
    typename__: Literal[
        "CancellationItemCommitmentIneligible",
        "ItemCommitmentCancellationConflictWithWindowElapsed",
        "ItemCommitmentCancellationExistsConflict",
        "ItemCommitmentCancellationIneligibilityReason",
    ] = Field(alias="__typename")
    code: str
    display_message: str = Field(alias="displayMessage")
    item_commitment_id: str = Field(alias="itemCommitmentId")


class CreateItemCommitmentCancellationCreateItemCommitmentCancellationItemCommitmentCancellationEligibilityErrorIneligibilityReasonsItemCommitmentCancellationReasonNotAllowed(
    BaseModel
):
    typename__: Literal["ItemCommitmentCancellationReasonNotAllowed"] = Field(
        alias="__typename"
    )
    code: str
    display_message: str = Field(alias="displayMessage")
    item_commitment_id: str = Field(alias="itemCommitmentId")
    available_reasons: list[
        Optional[
            "CreateItemCommitmentCancellationCreateItemCommitmentCancellationItemCommitmentCancellationEligibilityErrorIneligibilityReasonsItemCommitmentCancellationReasonNotAllowedAvailableReasons"
        ]
    ] = Field(alias="availableReasons")


class CreateItemCommitmentCancellationCreateItemCommitmentCancellationItemCommitmentCancellationEligibilityErrorIneligibilityReasonsItemCommitmentCancellationReasonNotAllowedAvailableReasons(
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


class CreateItemCommitmentCancellationCreateItemCommitmentCancellationItemCommitmentNotFoundError(
    BaseModel
):
    typename__: Literal["ItemCommitmentNotFoundError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    item_commitment_id: str = Field(alias="itemCommitmentId")


CreateItemCommitmentCancellation.model_rebuild()
CreateItemCommitmentCancellationCreateItemCommitmentCancellationCreateItemCommitmentCancellationSuccess.model_rebuild()
CreateItemCommitmentCancellationCreateItemCommitmentCancellationCreateItemCommitmentCancellationSuccessItemCommitmentCancellation.model_rebuild()
CreateItemCommitmentCancellationCreateItemCommitmentCancellationItemCommitmentCancellationEligibilityError.model_rebuild()
CreateItemCommitmentCancellationCreateItemCommitmentCancellationItemCommitmentCancellationEligibilityErrorIneligibilityReasonsItemCommitmentCancellationReasonNotAllowed.model_rebuild()
