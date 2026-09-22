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


class CommitToPurchase(BaseModel):
    commit_to_purchase: Union[
        "CommitToPurchaseCommitToPurchaseCommitToPurchaseBusinessRulesViolated",
        "CommitToPurchaseCommitToPurchaseCommitToPurchaseSuccess",
        "CommitToPurchaseCommitToPurchaseReferenceArgumentsNotFound",
    ] = Field(alias="commitToPurchase", discriminator="typename__")


class CommitToPurchaseCommitToPurchaseCommitToPurchaseBusinessRulesViolated(BaseModel):
    typename__: Literal["CommitToPurchaseBusinessRulesViolated"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    violations: list[
        "CommitToPurchaseCommitToPurchaseCommitToPurchaseBusinessRulesViolatedViolations"
    ]


class CommitToPurchaseCommitToPurchaseCommitToPurchaseBusinessRulesViolatedViolations(
    BaseModel
):
    typename__: Literal[
        "CommitmentAdultVerificationRequiredViolation",
        "CommitmentBusinessRuleViolation",
        "CommitmentBuyerAccountPolicyViolation",
        "CommitmentBuyerAccountRestrictionViolation",
        "CommitmentBuyerBlockedBySellerViolation",
        "CommitmentBuyerEligibilityViolation",
        "CommitmentBuyerItemCountLimitViolation",
        "CommitmentBuyerLowFeedbackScoreViolation",
        "CommitmentBuyerUpiStrikeViolation",
        "CommitmentBuyerValidationViolation",
        "CommitmentDailyDealItemLimitReachedViolation",
        "CommitmentDefaultBusinessRuleViolation",
        "CommitmentHoldByResolutionViolation",
        "CommitmentItemNotEligibleViolation",
        "CommitmentItemSalePendingViolation",
        "CommitmentPriceMismatchViolation",
        "CommitmentPrivacyUserAgreementNotAcceptedViolation",
        "CommitmentPrivateSaleViolation",
        "CommitmentSaleHasEndedViolation",
        "CommitmentSelfPurchaseViolation",
        "CommitmentSellerStoreOnVacationViolation",
        "CommitmentShipToLocationExclusionViolation",
    ] = Field(alias="__typename")
    rule_description: str = Field(alias="ruleDescription")


class CommitToPurchaseCommitToPurchaseCommitToPurchaseSuccess(BaseModel):
    typename__: Literal["CommitToPurchaseSuccess"] = Field(alias="__typename")
    commitment: "CommitToPurchaseCommitToPurchaseCommitToPurchaseSuccessCommitment"


class CommitToPurchaseCommitToPurchaseCommitToPurchaseSuccessCommitment(BaseModel):
    item_commitment_id: str = Field(alias="itemCommitmentId")


class CommitToPurchaseCommitToPurchaseReferenceArgumentsNotFound(BaseModel):
    typename__: Literal["ReferenceArgumentsNotFound"] = Field(alias="__typename")
    argument_names: list[str] = Field(alias="argumentNames")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


CommitToPurchase.model_rebuild()
CommitToPurchaseCommitToPurchaseCommitToPurchaseBusinessRulesViolated.model_rebuild()
CommitToPurchaseCommitToPurchaseCommitToPurchaseSuccess.model_rebuild()
