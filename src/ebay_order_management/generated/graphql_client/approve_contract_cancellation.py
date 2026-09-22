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


class ApproveContractCancellation(BaseModel):
    approve_contract_cancellation: Union[
        "ApproveContractCancellationApproveContractCancellationApproveContractCancellationSuccess",
        "ApproveContractCancellationApproveContractCancellationContractCancellationActionNotPermittedError",
        "ApproveContractCancellationApproveContractCancellationContractCancellationNotFoundError",
        "ApproveContractCancellationApproveContractCancellationRefundAuthorizationFailedError",
        "ApproveContractCancellationApproveContractCancellationRefundBlockedByPaymentDisputeError",
        "ApproveContractCancellationApproveContractCancellationRefundInstrumentDeclinedError",
        "ApproveContractCancellationApproveContractCancellationRefundInstrumentInsufficientFundsError",
        "ApproveContractCancellationApproveContractCancellationRefundInstrumentInvalidError",
        "ApproveContractCancellationApproveContractCancellationRefundProcessingError",
    ] = Field(alias="approveContractCancellation", discriminator="typename__")


class ApproveContractCancellationApproveContractCancellationApproveContractCancellationSuccess(
    BaseModel
):
    typename__: Literal["ApproveContractCancellationSuccess"] = Field(
        alias="__typename"
    )
    contract_cancellation: "ApproveContractCancellationApproveContractCancellationApproveContractCancellationSuccessContractCancellation" = Field(
        alias="contractCancellation"
    )


class ApproveContractCancellationApproveContractCancellationApproveContractCancellationSuccessContractCancellation(
    BaseModel
):
    typename__: Literal[
        "ContractCancellation",
        "ItemCommitmentCancellation",
        "OrderCancellation",
        "PurchaseQuoteCancellation",
    ] = Field(alias="__typename")
    cancellation_id: str = Field(alias="cancellationId")
    status: "ApproveContractCancellationApproveContractCancellationApproveContractCancellationSuccessContractCancellationStatus"
    closed_at: Optional[str] = Field(alias="closedAt")
    requested_at: str = Field(alias="requestedAt")
    reason: "ApproveContractCancellationApproveContractCancellationApproveContractCancellationSuccessContractCancellationReason"
    refunds: Optional[
        list[
            "ApproveContractCancellationApproveContractCancellationApproveContractCancellationSuccessContractCancellationRefunds"
        ]
    ]
    requester: PostPurchaseActorRole
    requester_note: Optional[str] = Field(alias="requesterNote")


class ApproveContractCancellationApproveContractCancellationApproveContractCancellationSuccessContractCancellationStatus(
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


class ApproveContractCancellationApproveContractCancellationApproveContractCancellationSuccessContractCancellationReason(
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


class ApproveContractCancellationApproveContractCancellationApproveContractCancellationSuccessContractCancellationRefunds(
    BaseModel
):
    refund_id: str = Field(alias="refundId")


class ApproveContractCancellationApproveContractCancellationContractCancellationActionNotPermittedError(
    BaseModel
):
    typename__: Literal["ContractCancellationActionNotPermittedError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    available_actions: Optional[
        list[
            "ApproveContractCancellationApproveContractCancellationContractCancellationActionNotPermittedErrorAvailableActions"
        ]
    ] = Field(alias="availableActions")


class ApproveContractCancellationApproveContractCancellationContractCancellationActionNotPermittedErrorAvailableActions(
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


class ApproveContractCancellationApproveContractCancellationContractCancellationNotFoundError(
    BaseModel
):
    typename__: Literal["ContractCancellationNotFoundError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    requested_contract_cancellation_id: str = Field(
        alias="requestedContractCancellationId"
    )


class ApproveContractCancellationApproveContractCancellationRefundAuthorizationFailedError(
    BaseModel
):
    typename__: Literal["RefundAuthorizationFailedError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class ApproveContractCancellationApproveContractCancellationRefundBlockedByPaymentDisputeError(
    BaseModel
):
    typename__: Literal["RefundBlockedByPaymentDisputeError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class ApproveContractCancellationApproveContractCancellationRefundInstrumentDeclinedError(
    BaseModel
):
    typename__: Literal["RefundInstrumentDeclinedError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class ApproveContractCancellationApproveContractCancellationRefundInstrumentInsufficientFundsError(
    BaseModel
):
    typename__: Literal["RefundInstrumentInsufficientFundsError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class ApproveContractCancellationApproveContractCancellationRefundInstrumentInvalidError(
    BaseModel
):
    typename__: Literal["RefundInstrumentInvalidError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class ApproveContractCancellationApproveContractCancellationRefundProcessingError(
    BaseModel
):
    typename__: Literal["RefundProcessingError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


ApproveContractCancellation.model_rebuild()
ApproveContractCancellationApproveContractCancellationApproveContractCancellationSuccess.model_rebuild()
ApproveContractCancellationApproveContractCancellationApproveContractCancellationSuccessContractCancellation.model_rebuild()
ApproveContractCancellationApproveContractCancellationContractCancellationActionNotPermittedError.model_rebuild()
