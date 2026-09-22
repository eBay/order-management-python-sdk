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

from typing import Literal, Optional, Union

from pydantic import Field

from .base_model import BaseModel
from .enums import PostPurchaseActorRole


class ContractCancellation(BaseModel):
    contract_cancellation: Union[
        "ContractCancellationContractCancellationContractCancellationNotFoundError",
        "ContractCancellationContractCancellationContractCancellationSuccess",
    ] = Field(alias="contractCancellation", discriminator="typename__")


class ContractCancellationContractCancellationContractCancellationNotFoundError(
    BaseModel
):
    typename__: Literal["ContractCancellationNotFoundError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    requested_contract_cancellation_id: str = Field(
        alias="requestedContractCancellationId"
    )


class ContractCancellationContractCancellationContractCancellationSuccess(BaseModel):
    typename__: Literal["ContractCancellationSuccess"] = Field(alias="__typename")
    contract_cancellation: "ContractCancellationContractCancellationContractCancellationSuccessContractCancellation" = Field(
        alias="contractCancellation"
    )


class ContractCancellationContractCancellationContractCancellationSuccessContractCancellation(
    BaseModel
):
    typename__: Literal[
        "ContractCancellation",
        "ItemCommitmentCancellation",
        "OrderCancellation",
        "PurchaseQuoteCancellation",
    ] = Field(alias="__typename")
    cancellation_id: str = Field(alias="cancellationId")
    closed_at: Optional[str] = Field(alias="closedAt")
    reason: "ContractCancellationContractCancellationContractCancellationSuccessContractCancellationReason"
    refunds: Optional[
        list[
            "ContractCancellationContractCancellationContractCancellationSuccessContractCancellationRefunds"
        ]
    ]
    requested_at: str = Field(alias="requestedAt")
    requester: PostPurchaseActorRole
    requester_note: Optional[str] = Field(alias="requesterNote")
    status: "ContractCancellationContractCancellationContractCancellationSuccessContractCancellationStatus"


class ContractCancellationContractCancellationContractCancellationSuccessContractCancellationReason(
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


class ContractCancellationContractCancellationContractCancellationSuccessContractCancellationRefunds(
    BaseModel
):
    refund_id: str = Field(alias="refundId")


class ContractCancellationContractCancellationContractCancellationSuccessContractCancellationStatus(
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


ContractCancellation.model_rebuild()
ContractCancellationContractCancellationContractCancellationSuccess.model_rebuild()
ContractCancellationContractCancellationContractCancellationSuccessContractCancellation.model_rebuild()
