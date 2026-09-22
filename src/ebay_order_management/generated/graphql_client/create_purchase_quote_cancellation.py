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


class CreatePurchaseQuoteCancellation(BaseModel):
    create_purchase_quote_cancellation: Union[
        "CreatePurchaseQuoteCancellationCreatePurchaseQuoteCancellationCreatePurchaseQuoteCancellationSuccess",
        "CreatePurchaseQuoteCancellationCreatePurchaseQuoteCancellationPurchaseQuoteCancellationEligibilityError",
        "CreatePurchaseQuoteCancellationCreatePurchaseQuoteCancellationPurchaseQuoteNotFoundError",
    ] = Field(alias="createPurchaseQuoteCancellation", discriminator="typename__")


class CreatePurchaseQuoteCancellationCreatePurchaseQuoteCancellationCreatePurchaseQuoteCancellationSuccess(
    BaseModel
):
    typename__: Literal["CreatePurchaseQuoteCancellationSuccess"] = Field(
        alias="__typename"
    )
    purchase_quote_cancellation: "CreatePurchaseQuoteCancellationCreatePurchaseQuoteCancellationCreatePurchaseQuoteCancellationSuccessPurchaseQuoteCancellation" = Field(
        alias="purchaseQuoteCancellation"
    )


class CreatePurchaseQuoteCancellationCreatePurchaseQuoteCancellationCreatePurchaseQuoteCancellationSuccessPurchaseQuoteCancellation(
    BaseModel
):
    cancellation_id: str = Field(alias="cancellationId")
    status: "CreatePurchaseQuoteCancellationCreatePurchaseQuoteCancellationCreatePurchaseQuoteCancellationSuccessPurchaseQuoteCancellationStatus"


class CreatePurchaseQuoteCancellationCreatePurchaseQuoteCancellationCreatePurchaseQuoteCancellationSuccessPurchaseQuoteCancellationStatus(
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


class CreatePurchaseQuoteCancellationCreatePurchaseQuoteCancellationPurchaseQuoteCancellationEligibilityError(
    BaseModel
):
    typename__: Literal["PurchaseQuoteCancellationEligibilityError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    ineligibility_reasons: list[
        Annotated[
            Union[
                "CreatePurchaseQuoteCancellationCreatePurchaseQuoteCancellationPurchaseQuoteCancellationEligibilityErrorIneligibilityReasonsPurchaseQuoteCancellationIneligibilityReason",
                "CreatePurchaseQuoteCancellationCreatePurchaseQuoteCancellationPurchaseQuoteCancellationEligibilityErrorIneligibilityReasonsPurchaseQuoteCancellationReasonNotAllowed",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="ineligibilityReasons")


class CreatePurchaseQuoteCancellationCreatePurchaseQuoteCancellationPurchaseQuoteCancellationEligibilityErrorIneligibilityReasonsPurchaseQuoteCancellationIneligibilityReason(
    BaseModel
):
    typename__: Literal[
        "CancellationPurchaseQuoteIneligible",
        "PurchaseQuoteCancellationConflictWithWindowElapsed",
        "PurchaseQuoteCancellationExistsConflict",
        "PurchaseQuoteCancellationIneligibilityReason",
    ] = Field(alias="__typename")
    code: str
    display_message: str = Field(alias="displayMessage")
    purchase_quote_id: str = Field(alias="purchaseQuoteId")


class CreatePurchaseQuoteCancellationCreatePurchaseQuoteCancellationPurchaseQuoteCancellationEligibilityErrorIneligibilityReasonsPurchaseQuoteCancellationReasonNotAllowed(
    BaseModel
):
    typename__: Literal["PurchaseQuoteCancellationReasonNotAllowed"] = Field(
        alias="__typename"
    )
    code: str
    display_message: str = Field(alias="displayMessage")
    purchase_quote_id: str = Field(alias="purchaseQuoteId")
    available_reasons: list[
        Optional[
            "CreatePurchaseQuoteCancellationCreatePurchaseQuoteCancellationPurchaseQuoteCancellationEligibilityErrorIneligibilityReasonsPurchaseQuoteCancellationReasonNotAllowedAvailableReasons"
        ]
    ] = Field(alias="availableReasons")


class CreatePurchaseQuoteCancellationCreatePurchaseQuoteCancellationPurchaseQuoteCancellationEligibilityErrorIneligibilityReasonsPurchaseQuoteCancellationReasonNotAllowedAvailableReasons(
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


class CreatePurchaseQuoteCancellationCreatePurchaseQuoteCancellationPurchaseQuoteNotFoundError(
    BaseModel
):
    typename__: Literal["PurchaseQuoteNotFoundError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    purchase_quote_id: str = Field(alias="purchaseQuoteId")


CreatePurchaseQuoteCancellation.model_rebuild()
CreatePurchaseQuoteCancellationCreatePurchaseQuoteCancellationCreatePurchaseQuoteCancellationSuccess.model_rebuild()
CreatePurchaseQuoteCancellationCreatePurchaseQuoteCancellationCreatePurchaseQuoteCancellationSuccessPurchaseQuoteCancellation.model_rebuild()
CreatePurchaseQuoteCancellationCreatePurchaseQuoteCancellationPurchaseQuoteCancellationEligibilityError.model_rebuild()
CreatePurchaseQuoteCancellationCreatePurchaseQuoteCancellationPurchaseQuoteCancellationEligibilityErrorIneligibilityReasonsPurchaseQuoteCancellationReasonNotAllowed.model_rebuild()
