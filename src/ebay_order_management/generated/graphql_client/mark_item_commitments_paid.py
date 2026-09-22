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

from typing import Literal, Union

from pydantic import Field

from .base_model import BaseModel


class MarkItemCommitmentsPaid(BaseModel):
    mark_item_commitments_paid: Union[
        "MarkItemCommitmentsPaidMarkItemCommitmentsPaidMarkItemCommitmentsPaidCompleteFailure",
        "MarkItemCommitmentsPaidMarkItemCommitmentsPaidMarkItemCommitmentsPaidPartialFailure",
        "MarkItemCommitmentsPaidMarkItemCommitmentsPaidMarkItemCommitmentsPaidSuccess",
    ] = Field(alias="markItemCommitmentsPaid", discriminator="typename__")


class MarkItemCommitmentsPaidMarkItemCommitmentsPaidMarkItemCommitmentsPaidCompleteFailure(
    BaseModel
):
    typename__: Literal["MarkItemCommitmentsPaidCompleteFailure"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    failures: list[
        "MarkItemCommitmentsPaidMarkItemCommitmentsPaidMarkItemCommitmentsPaidCompleteFailureFailures"
    ]


class MarkItemCommitmentsPaidMarkItemCommitmentsPaidMarkItemCommitmentsPaidCompleteFailureFailures(
    BaseModel
):
    input_item_commitment_id: str = Field(alias="inputItemCommitmentId")
    error_code: str = Field(alias="errorCode")
    display_message: str = Field(alias="displayMessage")
    retryable: bool


class MarkItemCommitmentsPaidMarkItemCommitmentsPaidMarkItemCommitmentsPaidPartialFailure(
    BaseModel
):
    typename__: Literal["MarkItemCommitmentsPaidPartialFailure"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    mark_paid_item_commitments: list[
        "MarkItemCommitmentsPaidMarkItemCommitmentsPaidMarkItemCommitmentsPaidPartialFailureMarkPaidItemCommitments"
    ] = Field(alias="markPaidItemCommitments")
    failures: list[
        "MarkItemCommitmentsPaidMarkItemCommitmentsPaidMarkItemCommitmentsPaidPartialFailureFailures"
    ]


class MarkItemCommitmentsPaidMarkItemCommitmentsPaidMarkItemCommitmentsPaidPartialFailureMarkPaidItemCommitments(
    BaseModel
):
    item_commitment_id: str = Field(alias="itemCommitmentId")


class MarkItemCommitmentsPaidMarkItemCommitmentsPaidMarkItemCommitmentsPaidPartialFailureFailures(
    BaseModel
):
    input_item_commitment_id: str = Field(alias="inputItemCommitmentId")
    error_code: str = Field(alias="errorCode")
    display_message: str = Field(alias="displayMessage")
    retryable: bool


class MarkItemCommitmentsPaidMarkItemCommitmentsPaidMarkItemCommitmentsPaidSuccess(
    BaseModel
):
    typename__: Literal["MarkItemCommitmentsPaidSuccess"] = Field(alias="__typename")
    mark_paid_item_commitments: list[
        "MarkItemCommitmentsPaidMarkItemCommitmentsPaidMarkItemCommitmentsPaidSuccessMarkPaidItemCommitments"
    ] = Field(alias="markPaidItemCommitments")


class MarkItemCommitmentsPaidMarkItemCommitmentsPaidMarkItemCommitmentsPaidSuccessMarkPaidItemCommitments(
    BaseModel
):
    item_commitment_id: str = Field(alias="itemCommitmentId")


MarkItemCommitmentsPaid.model_rebuild()
MarkItemCommitmentsPaidMarkItemCommitmentsPaidMarkItemCommitmentsPaidCompleteFailure.model_rebuild()
MarkItemCommitmentsPaidMarkItemCommitmentsPaidMarkItemCommitmentsPaidPartialFailure.model_rebuild()
MarkItemCommitmentsPaidMarkItemCommitmentsPaidMarkItemCommitmentsPaidSuccess.model_rebuild()
