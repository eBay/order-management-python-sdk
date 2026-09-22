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


class ItemCommitmentsByIds(BaseModel):
    item_commitments_by_ids: Union[
        "ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsCompleteFailure",
        "ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsPartialFailure",
        "ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccess",
    ] = Field(alias="itemCommitmentsByIds", discriminator="typename__")


class ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsCompleteFailure(
    BaseModel
):
    typename__: Literal["ItemCommitmentsByIdsCompleteFailure"] = Field(
        alias="__typename"
    )
    failures: list[
        "ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsCompleteFailureFailures"
    ]
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsCompleteFailureFailures(
    BaseModel
):
    error_code: str = Field(alias="errorCode")
    display_message: str = Field(alias="displayMessage")
    input_item_commitment_id: str = Field(alias="inputItemCommitmentId")
    retryable: bool


class ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsPartialFailure(
    BaseModel
):
    typename__: Literal["ItemCommitmentsByIdsPartialFailure"] = Field(
        alias="__typename"
    )
    item_commitments: Optional[
        list[
            "ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsPartialFailureItemCommitments"
        ]
    ] = Field(alias="itemCommitments")
    failures: list[
        "ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsPartialFailureFailures"
    ]
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsPartialFailureItemCommitments(
    BaseModel
):
    item_commitment_id: str = Field(alias="itemCommitmentId")
    created_at: str = Field(alias="createdAt")
    updated_at: str = Field(alias="updatedAt")


class ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsPartialFailureFailures(
    BaseModel
):
    error_code: str = Field(alias="errorCode")
    display_message: str = Field(alias="displayMessage")
    input_item_commitment_id: str = Field(alias="inputItemCommitmentId")
    retryable: bool


class ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccess(BaseModel):
    typename__: Literal["ItemCommitmentsByIdsSuccess"] = Field(alias="__typename")
    item_commitments: Optional[
        list[
            "ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitments"
        ]
    ] = Field(alias="itemCommitments")


class ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitments(
    BaseModel
):
    item_commitment_id: str = Field(alias="itemCommitmentId")
    created_at: str = Field(alias="createdAt")
    updated_at: str = Field(alias="updatedAt")
    state: Union[
        "ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentAbandoned",
        "ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentActive",
        "ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentCancelled",
        "ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentCompleted",
        "ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentLocked",
    ] = Field(discriminator="typename__")


class ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentAbandoned(
    BaseModel
):
    typename__: Literal["ItemCommitmentAbandoned"] = Field(alias="__typename")
    label: str


class ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentActive(
    BaseModel
):
    typename__: Literal["ItemCommitmentActive"] = Field(alias="__typename")
    label: str
    funding_state: Union[
        "ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentActiveFundingStatePaymentsCompleted",
        "ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentActiveFundingStatePaymentsFailure",
        "ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentActiveFundingStatePaymentsInProgress",
        "ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentActiveFundingStatePaymentsNotStarted",
    ] = Field(alias="fundingState", discriminator="typename__")
    fulfillment_state: Union[
        "ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentActiveFulfillmentStateFulfillmentCompleted",
        "ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentActiveFulfillmentStateFulfillmentInProgress",
        "ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentActiveFulfillmentStateFulfillmentNotStarted",
        "ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentActiveFulfillmentStateFulfillmentPartiallyStarted",
    ] = Field(alias="fulfillmentState", discriminator="typename__")
    cancel_state: Optional[
        Annotated[
            Union[
                "ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentActiveCancelStateContractCancelCompleted",
                "ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentActiveCancelStateContractCancelPending",
                "ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentActiveCancelStateContractCancelRejected",
                "ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentActiveCancelStateContractCancelRequested",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="cancelState")
    return_state: Optional[
        Annotated[
            Union[
                "ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentActiveReturnStateItemCommitmentReturnClosed",
                "ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentActiveReturnStateItemCommitmentReturnRequested",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="returnState")


class ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentActiveFundingStatePaymentsCompleted(
    BaseModel
):
    typename__: Literal["PaymentsCompleted"] = Field(alias="__typename")
    label: str


class ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentActiveFundingStatePaymentsFailure(
    BaseModel
):
    typename__: Literal["PaymentsFailure"] = Field(alias="__typename")
    label: str


class ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentActiveFundingStatePaymentsInProgress(
    BaseModel
):
    typename__: Literal["PaymentsInProgress"] = Field(alias="__typename")
    label: str


class ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentActiveFundingStatePaymentsNotStarted(
    BaseModel
):
    typename__: Literal["PaymentsNotStarted"] = Field(alias="__typename")
    label: str


class ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentActiveFulfillmentStateFulfillmentCompleted(
    BaseModel
):
    typename__: Literal["FulfillmentCompleted"] = Field(alias="__typename")
    label: str
    completed_at: Optional[str] = Field(alias="completedAt")


class ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentActiveFulfillmentStateFulfillmentInProgress(
    BaseModel
):
    typename__: Literal["FulfillmentInProgress"] = Field(alias="__typename")
    label: str
    started_at: str = Field(alias="startedAt")


class ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentActiveFulfillmentStateFulfillmentNotStarted(
    BaseModel
):
    typename__: Literal["FulfillmentNotStarted"] = Field(alias="__typename")
    label: str


class ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentActiveFulfillmentStateFulfillmentPartiallyStarted(
    BaseModel
):
    typename__: Literal["FulfillmentPartiallyStarted"] = Field(alias="__typename")


class ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentActiveCancelStateContractCancelCompleted(
    BaseModel
):
    typename__: Literal["ContractCancelCompleted"] = Field(alias="__typename")
    label: str
    completed_at: str = Field(alias="completedAt")
    refund_outcome: Optional[str] = Field(alias="refundOutcome")


class ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentActiveCancelStateContractCancelPending(
    BaseModel
):
    typename__: Literal["ContractCancelPending"] = Field(alias="__typename")
    label: str
    started_at: str = Field(alias="startedAt")


class ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentActiveCancelStateContractCancelRejected(
    BaseModel
):
    typename__: Literal["ContractCancelRejected"] = Field(alias="__typename")
    label: str
    rejected_at: Optional[str] = Field(alias="rejectedAt")
    reason: Optional[str]


class ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentActiveCancelStateContractCancelRequested(
    BaseModel
):
    typename__: Literal["ContractCancelRequested"] = Field(alias="__typename")
    label: str
    requested_at: Optional[str] = Field(alias="requestedAt")


class ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentActiveReturnStateItemCommitmentReturnClosed(
    BaseModel
):
    typename__: Literal["ItemCommitmentReturnClosed"] = Field(alias="__typename")
    label: str


class ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentActiveReturnStateItemCommitmentReturnRequested(
    BaseModel
):
    typename__: Literal["ItemCommitmentReturnRequested"] = Field(alias="__typename")
    label: str


class ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentCancelled(
    BaseModel
):
    typename__: Literal["ItemCommitmentCancelled"] = Field(alias="__typename")
    label: str
    cancelled_at: str = Field(alias="cancelledAt")
    reason: Optional[str]
    cancel_state: Optional[
        Annotated[
            Union[
                "ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentCancelledCancelStateContractCancelCompleted",
                "ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentCancelledCancelStateContractCancelPending",
                "ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentCancelledCancelStateContractCancelRejected",
                "ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentCancelledCancelStateContractCancelRequested",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="cancelState")


class ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentCancelledCancelStateContractCancelCompleted(
    BaseModel
):
    typename__: Literal["ContractCancelCompleted"] = Field(alias="__typename")
    label: str
    completed_at: str = Field(alias="completedAt")
    refund_outcome: Optional[str] = Field(alias="refundOutcome")


class ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentCancelledCancelStateContractCancelPending(
    BaseModel
):
    typename__: Literal["ContractCancelPending"] = Field(alias="__typename")
    label: str
    started_at: str = Field(alias="startedAt")


class ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentCancelledCancelStateContractCancelRejected(
    BaseModel
):
    typename__: Literal["ContractCancelRejected"] = Field(alias="__typename")
    label: str
    rejected_at: Optional[str] = Field(alias="rejectedAt")
    reason: Optional[str]


class ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentCancelledCancelStateContractCancelRequested(
    BaseModel
):
    typename__: Literal["ContractCancelRequested"] = Field(alias="__typename")
    label: str
    requested_at: Optional[str] = Field(alias="requestedAt")


class ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentCompleted(
    BaseModel
):
    typename__: Literal["ItemCommitmentCompleted"] = Field(alias="__typename")
    label: str


class ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentLocked(
    BaseModel
):
    typename__: Literal["ItemCommitmentLocked"] = Field(alias="__typename")
    label: str


ItemCommitmentsByIds.model_rebuild()
ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsCompleteFailure.model_rebuild()
ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsPartialFailure.model_rebuild()
ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccess.model_rebuild()
ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitments.model_rebuild()
ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentActive.model_rebuild()
ItemCommitmentsByIdsItemCommitmentsByIdsItemCommitmentsByIdsSuccessItemCommitmentsStateItemCommitmentCancelled.model_rebuild()
