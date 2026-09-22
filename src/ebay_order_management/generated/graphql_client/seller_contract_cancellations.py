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


class SellerContractCancellations(BaseModel):
    seller_contract_cancellations: Union[
        "SellerContractCancellationsSellerContractCancellationsContractCancellationInvalidDateRangeError",
        "SellerContractCancellationsSellerContractCancellationsContractCancellationInvalidPageSizeError",
        "SellerContractCancellationsSellerContractCancellationsContractCancellationInvalidSearchInputError",
        "SellerContractCancellationsSellerContractCancellationsSellerContractCancellationsSuccess",
    ] = Field(alias="sellerContractCancellations", discriminator="typename__")


class SellerContractCancellationsSellerContractCancellationsContractCancellationInvalidDateRangeError(
    BaseModel
):
    typename__: Literal["ContractCancellationInvalidDateRangeError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class SellerContractCancellationsSellerContractCancellationsContractCancellationInvalidPageSizeError(
    BaseModel
):
    typename__: Literal["ContractCancellationInvalidPageSizeError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    max_allowed_page_size: int = Field(alias="maxAllowedPageSize")


class SellerContractCancellationsSellerContractCancellationsContractCancellationInvalidSearchInputError(
    BaseModel
):
    typename__: Literal["ContractCancellationInvalidSearchInputError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class SellerContractCancellationsSellerContractCancellationsSellerContractCancellationsSuccess(
    BaseModel
):
    typename__: Literal["SellerContractCancellationsSuccess"] = Field(
        alias="__typename"
    )
    contract_cancellations: list[
        "SellerContractCancellationsSellerContractCancellationsSellerContractCancellationsSuccessContractCancellations"
    ] = Field(alias="contractCancellations")
    pagination: "SellerContractCancellationsSellerContractCancellationsSellerContractCancellationsSuccessPagination"


class SellerContractCancellationsSellerContractCancellationsSellerContractCancellationsSuccessContractCancellations(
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
    reason: "SellerContractCancellationsSellerContractCancellationsSellerContractCancellationsSuccessContractCancellationsReason"
    refunds: Optional[
        list[
            "SellerContractCancellationsSellerContractCancellationsSellerContractCancellationsSuccessContractCancellationsRefunds"
        ]
    ]
    requested_at: str = Field(alias="requestedAt")
    requester: PostPurchaseActorRole
    requester_note: Optional[str] = Field(alias="requesterNote")
    status: "SellerContractCancellationsSellerContractCancellationsSellerContractCancellationsSuccessContractCancellationsStatus"


class SellerContractCancellationsSellerContractCancellationsSellerContractCancellationsSuccessContractCancellationsReason(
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


class SellerContractCancellationsSellerContractCancellationsSellerContractCancellationsSuccessContractCancellationsRefunds(
    BaseModel
):
    refund_id: str = Field(alias="refundId")


class SellerContractCancellationsSellerContractCancellationsSellerContractCancellationsSuccessContractCancellationsStatus(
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


class SellerContractCancellationsSellerContractCancellationsSellerContractCancellationsSuccessPagination(
    BaseModel
):
    next_cursor: Optional[str] = Field(alias="nextCursor")
    previous_cursor: Optional[str] = Field(alias="previousCursor")


SellerContractCancellations.model_rebuild()
SellerContractCancellationsSellerContractCancellationsSellerContractCancellationsSuccess.model_rebuild()
SellerContractCancellationsSellerContractCancellationsSellerContractCancellationsSuccessContractCancellations.model_rebuild()
