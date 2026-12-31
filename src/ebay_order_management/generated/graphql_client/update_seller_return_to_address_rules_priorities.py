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
from .enums import CountryAlpha2Code, CurrencyAlpha3Code, ReturnRuleLogicalOperator


class UpdateSellerReturnToAddressRulesPriorities(BaseModel):
    update_seller_return_to_address_rules_priorities: Union[
        "UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesReturnRuleDuplicateRuleIdsError",
        "UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesReturnRuleFeatureNotEnabledError",
        "UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesReturnRuleInvalidRuleIdsError",
        "UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesReturnRuleMissingRuleIdsError",
        "UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccess",
    ] = Field(
        alias="updateSellerReturnToAddressRulesPriorities", discriminator="typename__"
    )


class UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesReturnRuleDuplicateRuleIdsError(
    BaseModel
):
    typename__: Literal["ReturnRuleDuplicateRuleIdsError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    duplicate_rule_ids: list[str] = Field(alias="duplicateRuleIds")


class UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesReturnRuleFeatureNotEnabledError(
    BaseModel
):
    typename__: Literal["ReturnRuleFeatureNotEnabledError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesReturnRuleInvalidRuleIdsError(
    BaseModel
):
    typename__: Literal["ReturnRuleInvalidRuleIdsError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    invalid_rule_ids: list[str] = Field(alias="invalidRuleIds")


class UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesReturnRuleMissingRuleIdsError(
    BaseModel
):
    typename__: Literal["ReturnRuleMissingRuleIdsError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    missing_rule_ids: list[str] = Field(alias="missingRuleIds")


class UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccess(
    BaseModel
):
    typename__: Literal["UpdateSellerReturnToAddressRulesPrioritiesSuccess"] = Field(
        alias="__typename"
    )
    return_to_address_rules: list[
        "UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccessReturnToAddressRules"
    ] = Field(alias="returnToAddressRules")


class UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccessReturnToAddressRules(
    BaseModel
):
    rule_id: str = Field(alias="ruleId")
    name: str
    priority: int
    status: "UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccessReturnToAddressRulesStatus"
    address_routing_strategy: Union[
        "UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccessReturnToAddressRulesAddressRoutingStrategyReturnToAddressRoutingStrategy",
        "UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccessReturnToAddressRulesAddressRoutingStrategyReturnToNearestSellerAddressStrategy",
        "UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccessReturnToAddressRulesAddressRoutingStrategyReturnToOriginalShipFromAddressStrategy",
        "UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccessReturnToAddressRulesAddressRoutingStrategyReturnToSpecificAddressStrategy",
    ] = Field(alias="addressRoutingStrategy", discriminator="typename__")
    condition_set: "UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccessReturnToAddressRulesConditionSet" = Field(
        alias="conditionSet"
    )


class UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccessReturnToAddressRulesStatus(
    BaseModel
):
    typename__: Literal[
        "ReturnRuleDisabledStatus", "ReturnRuleEnabledStatus", "SellerReturnRuleStatus"
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccessReturnToAddressRulesAddressRoutingStrategyReturnToAddressRoutingStrategy(
    BaseModel
):
    typename__: Literal["ReturnToAddressRoutingStrategy"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccessReturnToAddressRulesAddressRoutingStrategyReturnToNearestSellerAddressStrategy(
    BaseModel
):
    typename__: Literal["ReturnToNearestSellerAddressStrategy"] = Field(
        alias="__typename"
    )
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccessReturnToAddressRulesAddressRoutingStrategyReturnToOriginalShipFromAddressStrategy(
    BaseModel
):
    typename__: Literal["ReturnToOriginalShipFromAddressStrategy"] = Field(
        alias="__typename"
    )
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccessReturnToAddressRulesAddressRoutingStrategyReturnToSpecificAddressStrategy(
    BaseModel
):
    typename__: Literal["ReturnToSpecificAddressStrategy"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")
    return_address: "UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccessReturnToAddressRulesAddressRoutingStrategyReturnToSpecificAddressStrategyReturnAddress" = Field(
        alias="returnAddress"
    )


class UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccessReturnToAddressRulesAddressRoutingStrategyReturnToSpecificAddressStrategyReturnAddress(
    BaseModel
):
    address_id: Optional[str] = Field(alias="addressId")
    address_line_1: Optional[str] = Field(alias="addressLine1")
    address_line_2: Optional[str] = Field(alias="addressLine2")
    city: Optional[str]
    state_or_province: Optional[str] = Field(alias="stateOrProvince")
    postal_code: Optional[str] = Field(alias="postalCode")
    country_code: Optional[CountryAlpha2Code] = Field(alias="countryCode")


class UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccessReturnToAddressRulesConditionSet(
    BaseModel
):
    operator: ReturnRuleLogicalOperator
    conditions: list[
        Annotated[
            Union[
                "UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccessReturnToAddressRulesConditionSetConditionsReturnItemCategoryCondition",
                "UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccessReturnToAddressRulesConditionSetConditionsReturnItemLocationCountryCondition",
                "UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccessReturnToAddressRulesConditionSetConditionsReturnListingGroupCondition",
                "UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccessReturnToAddressRulesConditionSetConditionsReturnReasonCondition",
                "UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccessReturnToAddressRulesConditionSetConditionsReturnRefundRangeCondition",
                "UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccessReturnToAddressRulesConditionSetConditionsReturnShipmentOriginCountryCondition",
            ],
            Field(discriminator="typename__"),
        ]
    ]


class UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccessReturnToAddressRulesConditionSetConditionsReturnItemCategoryCondition(
    BaseModel
):
    typename__: Literal["ReturnItemCategoryCondition"] = Field(alias="__typename")
    categories: list[
        "UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccessReturnToAddressRulesConditionSetConditionsReturnItemCategoryConditionCategories"
    ]


class UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccessReturnToAddressRulesConditionSetConditionsReturnItemCategoryConditionCategories(
    BaseModel
):
    category_id: str = Field(alias="categoryId")


class UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccessReturnToAddressRulesConditionSetConditionsReturnItemLocationCountryCondition(
    BaseModel
):
    typename__: Literal["ReturnItemLocationCountryCondition"] = Field(
        alias="__typename"
    )
    item_location_countries: list[CountryAlpha2Code] = Field(
        alias="itemLocationCountries"
    )


class UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccessReturnToAddressRulesConditionSetConditionsReturnListingGroupCondition(
    BaseModel
):
    typename__: Literal["ReturnListingGroupCondition"] = Field(alias="__typename")
    return_rule_listing_group_id: str = Field(alias="returnRuleListingGroupId")


class UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccessReturnToAddressRulesConditionSetConditionsReturnReasonCondition(
    BaseModel
):
    typename__: Literal["ReturnReasonCondition"] = Field(alias="__typename")
    return_reason_list: list[
        "UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccessReturnToAddressRulesConditionSetConditionsReturnReasonConditionReturnReasonList"
    ] = Field(alias="returnReasonList")


class UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccessReturnToAddressRulesConditionSetConditionsReturnReasonConditionReturnReasonList(
    BaseModel
):
    typename__: Literal[
        "ArrivedLate",
        "Counterfeit",
        "DamagedItemReceived",
        "Defective",
        "DidNotLikeItem",
        "FitCompatibilityIssue",
        "FoundBetterPrice",
        "ItemMiscategorized",
        "ItemNotPickedUp",
        "MissingParts",
        "NoLongerNeedItem",
        "NotAsDescribed",
        "OrderedAccidentally",
        "OrderedWrongSize",
        "OtherReturnReason",
        "PurchaseContractWithdrawal",
        "ReturnReason",
        "ReturnReasonUndisclosed",
        "WrongItemReceived",
    ] = Field(alias="__typename")
    display_text: str = Field(alias="displayText")
    code: str


class UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccessReturnToAddressRulesConditionSetConditionsReturnRefundRangeCondition(
    BaseModel
):
    typename__: Literal["ReturnRefundRangeCondition"] = Field(alias="__typename")
    max_refund_amount: Optional[
        "UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccessReturnToAddressRulesConditionSetConditionsReturnRefundRangeConditionMaxRefundAmount"
    ] = Field(alias="maxRefundAmount")
    min_refund_amount: "UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccessReturnToAddressRulesConditionSetConditionsReturnRefundRangeConditionMinRefundAmount" = Field(
        alias="minRefundAmount"
    )


class UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccessReturnToAddressRulesConditionSetConditionsReturnRefundRangeConditionMaxRefundAmount(
    BaseModel
):
    currency: Optional[CurrencyAlpha3Code]
    value: str


class UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccessReturnToAddressRulesConditionSetConditionsReturnRefundRangeConditionMinRefundAmount(
    BaseModel
):
    currency: Optional[CurrencyAlpha3Code]
    value: str


class UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccessReturnToAddressRulesConditionSetConditionsReturnShipmentOriginCountryCondition(
    BaseModel
):
    typename__: Literal["ReturnShipmentOriginCountryCondition"] = Field(
        alias="__typename"
    )
    return_shipment_origin_countries: list[CountryAlpha2Code] = Field(
        alias="returnShipmentOriginCountries"
    )


UpdateSellerReturnToAddressRulesPriorities.model_rebuild()
UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccess.model_rebuild()
UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccessReturnToAddressRules.model_rebuild()
UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccessReturnToAddressRulesAddressRoutingStrategyReturnToSpecificAddressStrategy.model_rebuild()
UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccessReturnToAddressRulesConditionSet.model_rebuild()
UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccessReturnToAddressRulesConditionSetConditionsReturnItemCategoryCondition.model_rebuild()
UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccessReturnToAddressRulesConditionSetConditionsReturnReasonCondition.model_rebuild()
UpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesUpdateSellerReturnToAddressRulesPrioritiesSuccessReturnToAddressRulesConditionSetConditionsReturnRefundRangeCondition.model_rebuild()
