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


class BulkUpdateItemCommitmentTags(BaseModel):
    bulk_update_item_commitment_tags: Union[
        "BulkUpdateItemCommitmentTagsBulkUpdateItemCommitmentTagsBulkUpdateItemCommitmentTagsCompleteFailure",
        "BulkUpdateItemCommitmentTagsBulkUpdateItemCommitmentTagsBulkUpdateItemCommitmentTagsPartialFailure",
        "BulkUpdateItemCommitmentTagsBulkUpdateItemCommitmentTagsBulkUpdateItemCommitmentTagsSuccess",
    ] = Field(alias="bulkUpdateItemCommitmentTags", discriminator="typename__")


class BulkUpdateItemCommitmentTagsBulkUpdateItemCommitmentTagsBulkUpdateItemCommitmentTagsCompleteFailure(
    BaseModel
):
    typename__: Literal["BulkUpdateItemCommitmentTagsCompleteFailure"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    failures: list[
        "BulkUpdateItemCommitmentTagsBulkUpdateItemCommitmentTagsBulkUpdateItemCommitmentTagsCompleteFailureFailures"
    ]


class BulkUpdateItemCommitmentTagsBulkUpdateItemCommitmentTagsBulkUpdateItemCommitmentTagsCompleteFailureFailures(
    BaseModel
):
    input_item_commitment_id: str = Field(alias="inputItemCommitmentId")
    error_code: str = Field(alias="errorCode")
    display_message: str = Field(alias="displayMessage")
    retryable: bool


class BulkUpdateItemCommitmentTagsBulkUpdateItemCommitmentTagsBulkUpdateItemCommitmentTagsPartialFailure(
    BaseModel
):
    typename__: Literal["BulkUpdateItemCommitmentTagsPartialFailure"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    updated_item_commitments: list[
        "BulkUpdateItemCommitmentTagsBulkUpdateItemCommitmentTagsBulkUpdateItemCommitmentTagsPartialFailureUpdatedItemCommitments"
    ] = Field(alias="updatedItemCommitments")
    failures: list[
        "BulkUpdateItemCommitmentTagsBulkUpdateItemCommitmentTagsBulkUpdateItemCommitmentTagsPartialFailureFailures"
    ]


class BulkUpdateItemCommitmentTagsBulkUpdateItemCommitmentTagsBulkUpdateItemCommitmentTagsPartialFailureUpdatedItemCommitments(
    BaseModel
):
    item_commitment_id: str = Field(alias="itemCommitmentId")


class BulkUpdateItemCommitmentTagsBulkUpdateItemCommitmentTagsBulkUpdateItemCommitmentTagsPartialFailureFailures(
    BaseModel
):
    input_item_commitment_id: str = Field(alias="inputItemCommitmentId")
    error_code: str = Field(alias="errorCode")
    display_message: str = Field(alias="displayMessage")
    retryable: bool


class BulkUpdateItemCommitmentTagsBulkUpdateItemCommitmentTagsBulkUpdateItemCommitmentTagsSuccess(
    BaseModel
):
    typename__: Literal["BulkUpdateItemCommitmentTagsSuccess"] = Field(
        alias="__typename"
    )
    updated_item_commitments: list[
        "BulkUpdateItemCommitmentTagsBulkUpdateItemCommitmentTagsBulkUpdateItemCommitmentTagsSuccessUpdatedItemCommitments"
    ] = Field(alias="updatedItemCommitments")


class BulkUpdateItemCommitmentTagsBulkUpdateItemCommitmentTagsBulkUpdateItemCommitmentTagsSuccessUpdatedItemCommitments(
    BaseModel
):
    item_commitment_id: str = Field(alias="itemCommitmentId")


BulkUpdateItemCommitmentTags.model_rebuild()
BulkUpdateItemCommitmentTagsBulkUpdateItemCommitmentTagsBulkUpdateItemCommitmentTagsCompleteFailure.model_rebuild()
BulkUpdateItemCommitmentTagsBulkUpdateItemCommitmentTagsBulkUpdateItemCommitmentTagsPartialFailure.model_rebuild()
BulkUpdateItemCommitmentTagsBulkUpdateItemCommitmentTagsBulkUpdateItemCommitmentTagsSuccess.model_rebuild()
