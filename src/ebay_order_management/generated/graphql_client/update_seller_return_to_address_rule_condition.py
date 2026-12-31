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


class UpdateSellerReturnToAddressRuleCondition(BaseModel):
    update_seller_return_to_address_rule_condition: Union[
        "UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnRuleFeatureNotEnabledError",
        "UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnRuleInvalidConditionsError",
        "UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnRuleMissingConditionError",
        "UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnRuleNameError",
        "UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnRuleNotFoundError",
        "UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRequiredError",
        "UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRule",
    ] = Field(
        alias="updateSellerReturnToAddressRuleCondition", discriminator="typename__"
    )


class UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnRuleFeatureNotEnabledError(
    BaseModel
):
    typename__: Literal["ReturnRuleFeatureNotEnabledError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnRuleInvalidConditionsError(
    BaseModel
):
    typename__: Literal["ReturnRuleInvalidConditionsError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    rule_condition_violation: list[
        "UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnRuleInvalidConditionsErrorRuleConditionViolation"
    ] = Field(alias="ruleConditionViolation")


class UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnRuleInvalidConditionsErrorRuleConditionViolation(
    BaseModel
):
    typename__: Literal[
        "ReturnRuleConditionViolation",
        "ReturnRuleDuplicateConditionViolation",
        "ReturnRuleItemCategoryConditionViolation",
        "ReturnRuleItemLocationCountryViolation",
        "ReturnRuleListingGroupConditionViolation",
        "ReturnRuleRefundRangeConditionViolation",
        "ReturnRuleShipmentOriginCountryViolation",
    ] = Field(alias="__typename")
    code: str
    display_message: str = Field(alias="displayMessage")


class UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnRuleMissingConditionError(
    BaseModel
):
    typename__: Literal["ReturnRuleMissingConditionError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnRuleNameError(
    BaseModel
):
    typename__: Literal["ReturnRuleNameError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    contains_invalid_characters: bool = Field(alias="containsInvalidCharacters")
    duplicate_rule_name: bool = Field(alias="duplicateRuleName")
    name_constraint: "UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnRuleNameErrorNameConstraint" = Field(
        alias="nameConstraint"
    )


class UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnRuleNameErrorNameConstraint(
    BaseModel
):
    allowed_pattern: str = Field(alias="allowedPattern")
    character_limit: "UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnRuleNameErrorNameConstraintCharacterLimit" = Field(
        alias="characterLimit"
    )


class UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnRuleNameErrorNameConstraintCharacterLimit(
    BaseModel
):
    max_length: int = Field(alias="maxLength")
    min_length: int = Field(alias="minLength")


class UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnRuleNotFoundError(
    BaseModel
):
    typename__: Literal["ReturnRuleNotFoundError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    requested_rule_id: str = Field(alias="requestedRuleId")


class UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRequiredError(
    BaseModel
):
    typename__: Literal["ReturnToAddressRequiredError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    address_routing_strategy: "UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRequiredErrorAddressRoutingStrategy" = Field(
        alias="addressRoutingStrategy"
    )


class UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRequiredErrorAddressRoutingStrategy(
    BaseModel
):
    typename__: Literal[
        "ReturnToAddressRoutingStrategy",
        "ReturnToNearestSellerAddressStrategy",
        "ReturnToOriginalShipFromAddressStrategy",
        "ReturnToSpecificAddressStrategy",
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRule(
    BaseModel
):
    typename__: Literal["ReturnToAddressRule"] = Field(alias="__typename")
    rule_id: str = Field(alias="ruleId")
    name: str
    priority: int
    status: "UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRuleStatus"
    address_routing_strategy: Union[
        "UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRuleAddressRoutingStrategyReturnToAddressRoutingStrategy",
        "UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRuleAddressRoutingStrategyReturnToSpecificAddressStrategy",
    ] = Field(alias="addressRoutingStrategy", discriminator="typename__")
    condition_set: "UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRuleConditionSet" = Field(
        alias="conditionSet"
    )


class UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRuleStatus(
    BaseModel
):
    typename__: Literal[
        "ReturnRuleDisabledStatus", "ReturnRuleEnabledStatus", "SellerReturnRuleStatus"
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRuleAddressRoutingStrategyReturnToAddressRoutingStrategy(
    BaseModel
):
    typename__: Literal[
        "ReturnToAddressRoutingStrategy",
        "ReturnToNearestSellerAddressStrategy",
        "ReturnToOriginalShipFromAddressStrategy",
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRuleAddressRoutingStrategyReturnToSpecificAddressStrategy(
    BaseModel
):
    typename__: Literal["ReturnToSpecificAddressStrategy"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    return_address: "UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRuleAddressRoutingStrategyReturnToSpecificAddressStrategyReturnAddress" = Field(
        alias="returnAddress"
    )


class UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRuleAddressRoutingStrategyReturnToSpecificAddressStrategyReturnAddress(
    BaseModel
):
    address_line_1: Optional[str] = Field(alias="addressLine1")
    city: Optional[str]
    state_or_province: Optional[str] = Field(alias="stateOrProvince")
    postal_code: Optional[str] = Field(alias="postalCode")
    country_code: Optional[CountryAlpha2Code] = Field(alias="countryCode")


class UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRuleConditionSet(
    BaseModel
):
    operator: ReturnRuleLogicalOperator
    conditions: list[
        Annotated[
            Union[
                "UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRuleConditionSetConditionsReturnItemCategoryCondition",
                "UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRuleConditionSetConditionsReturnItemLocationCountryCondition",
                "UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRuleConditionSetConditionsReturnListingGroupCondition",
                "UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRuleConditionSetConditionsReturnReasonCondition",
                "UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRuleConditionSetConditionsReturnRefundRangeCondition",
                "UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRuleConditionSetConditionsReturnShipmentOriginCountryCondition",
            ],
            Field(discriminator="typename__"),
        ]
    ]


class UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRuleConditionSetConditionsReturnItemCategoryCondition(
    BaseModel
):
    typename__: Literal["ReturnItemCategoryCondition"] = Field(alias="__typename")
    categories: list[
        "UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRuleConditionSetConditionsReturnItemCategoryConditionCategories"
    ]


class UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRuleConditionSetConditionsReturnItemCategoryConditionCategories(
    BaseModel
):
    category_id: str = Field(alias="categoryId")


class UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRuleConditionSetConditionsReturnItemLocationCountryCondition(
    BaseModel
):
    typename__: Literal["ReturnItemLocationCountryCondition"] = Field(
        alias="__typename"
    )
    item_location_countries: list[CountryAlpha2Code] = Field(
        alias="itemLocationCountries"
    )


class UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRuleConditionSetConditionsReturnListingGroupCondition(
    BaseModel
):
    typename__: Literal["ReturnListingGroupCondition"] = Field(alias="__typename")
    return_rule_listing_group_id: str = Field(alias="returnRuleListingGroupId")


class UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRuleConditionSetConditionsReturnReasonCondition(
    BaseModel
):
    typename__: Literal["ReturnReasonCondition"] = Field(alias="__typename")
    return_reason_list: list[
        "UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRuleConditionSetConditionsReturnReasonConditionReturnReasonList"
    ] = Field(alias="returnReasonList")


class UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRuleConditionSetConditionsReturnReasonConditionReturnReasonList(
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
    code: str
    display_text: str = Field(alias="displayText")


class UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRuleConditionSetConditionsReturnRefundRangeCondition(
    BaseModel
):
    typename__: Literal["ReturnRefundRangeCondition"] = Field(alias="__typename")
    min_refund_amount: "UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRuleConditionSetConditionsReturnRefundRangeConditionMinRefundAmount" = Field(
        alias="minRefundAmount"
    )
    max_refund_amount: Optional[
        "UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRuleConditionSetConditionsReturnRefundRangeConditionMaxRefundAmount"
    ] = Field(alias="maxRefundAmount")


class UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRuleConditionSetConditionsReturnRefundRangeConditionMinRefundAmount(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRuleConditionSetConditionsReturnRefundRangeConditionMaxRefundAmount(
    BaseModel
):
    value: str
    currency: Optional[CurrencyAlpha3Code]


class UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRuleConditionSetConditionsReturnShipmentOriginCountryCondition(
    BaseModel
):
    typename__: Literal["ReturnShipmentOriginCountryCondition"] = Field(
        alias="__typename"
    )
    return_shipment_origin_countries: list[CountryAlpha2Code] = Field(
        alias="returnShipmentOriginCountries"
    )


UpdateSellerReturnToAddressRuleCondition.model_rebuild()
UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnRuleInvalidConditionsError.model_rebuild()
UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnRuleNameError.model_rebuild()
UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnRuleNameErrorNameConstraint.model_rebuild()
UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRequiredError.model_rebuild()
UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRule.model_rebuild()
UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRuleAddressRoutingStrategyReturnToSpecificAddressStrategy.model_rebuild()
UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRuleConditionSet.model_rebuild()
UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRuleConditionSetConditionsReturnItemCategoryCondition.model_rebuild()
UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRuleConditionSetConditionsReturnReasonCondition.model_rebuild()
UpdateSellerReturnToAddressRuleConditionUpdateSellerReturnToAddressRuleConditionReturnToAddressRuleConditionSetConditionsReturnRefundRangeCondition.model_rebuild()
