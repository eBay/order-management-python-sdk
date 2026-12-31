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


class UpdateSellerReturnRuleStatus(BaseModel):
    update_seller_return_rule_status: Union[
        "UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnResponseRule",
        "UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnRuleFeatureNotEnabledError",
        "UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnRuleNotFoundError",
        "UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnRuleStatusUpdateBlockedError",
        "UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnToAddressRule",
    ] = Field(alias="updateSellerReturnRuleStatus", discriminator="typename__")


class UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnResponseRule(
    BaseModel
):
    typename__: Literal["ReturnResponseRule"] = Field(alias="__typename")
    rule_id: str = Field(alias="ruleId")
    name: str
    priority: int
    status: "UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnResponseRuleStatus"
    response_strategy: "UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnResponseRuleResponseStrategy" = Field(
        alias="responseStrategy"
    )
    condition_set: "UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnResponseRuleConditionSet" = Field(
        alias="conditionSet"
    )


class UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnResponseRuleStatus(
    BaseModel
):
    typename__: Literal[
        "ReturnRuleDisabledStatus", "ReturnRuleEnabledStatus", "SellerReturnRuleStatus"
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnResponseRuleResponseStrategy(
    BaseModel
):
    typename__: Literal[
        "ReturnResponseKeepItemStrategy",
        "ReturnResponseReturnItemStrategy",
        "ReturnResponseStrategy",
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnResponseRuleConditionSet(
    BaseModel
):
    conditions: list[
        Annotated[
            Union[
                "UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnResponseRuleConditionSetConditionsReturnItemCategoryCondition",
                "UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnResponseRuleConditionSetConditionsReturnItemLocationCountryCondition",
                "UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnResponseRuleConditionSetConditionsReturnListingGroupCondition",
                "UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnResponseRuleConditionSetConditionsReturnReasonCondition",
                "UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnResponseRuleConditionSetConditionsReturnRefundRangeCondition",
                "UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnResponseRuleConditionSetConditionsReturnShipmentOriginCountryCondition",
            ],
            Field(discriminator="typename__"),
        ]
    ]
    operator: ReturnRuleLogicalOperator


class UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnResponseRuleConditionSetConditionsReturnItemCategoryCondition(
    BaseModel
):
    typename__: Literal["ReturnItemCategoryCondition"] = Field(alias="__typename")
    categories: list[
        "UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnResponseRuleConditionSetConditionsReturnItemCategoryConditionCategories"
    ]


class UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnResponseRuleConditionSetConditionsReturnItemCategoryConditionCategories(
    BaseModel
):
    id: str


class UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnResponseRuleConditionSetConditionsReturnItemLocationCountryCondition(
    BaseModel
):
    typename__: Literal["ReturnItemLocationCountryCondition"] = Field(
        alias="__typename"
    )
    item_location_countries: list[CountryAlpha2Code] = Field(
        alias="itemLocationCountries"
    )


class UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnResponseRuleConditionSetConditionsReturnListingGroupCondition(
    BaseModel
):
    typename__: Literal["ReturnListingGroupCondition"] = Field(alias="__typename")
    return_rule_listing_group_id: str = Field(alias="returnRuleListingGroupId")


class UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnResponseRuleConditionSetConditionsReturnReasonCondition(
    BaseModel
):
    typename__: Literal["ReturnReasonCondition"] = Field(alias="__typename")
    return_reason_list: list[
        "UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnResponseRuleConditionSetConditionsReturnReasonConditionReturnReasonList"
    ] = Field(alias="returnReasonList")


class UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnResponseRuleConditionSetConditionsReturnReasonConditionReturnReasonList(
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


class UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnResponseRuleConditionSetConditionsReturnRefundRangeCondition(
    BaseModel
):
    typename__: Literal["ReturnRefundRangeCondition"] = Field(alias="__typename")
    max_refund_amount: Optional[
        "UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnResponseRuleConditionSetConditionsReturnRefundRangeConditionMaxRefundAmount"
    ] = Field(alias="maxRefundAmount")
    min_refund_amount: "UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnResponseRuleConditionSetConditionsReturnRefundRangeConditionMinRefundAmount" = Field(
        alias="minRefundAmount"
    )


class UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnResponseRuleConditionSetConditionsReturnRefundRangeConditionMaxRefundAmount(
    BaseModel
):
    currency: Optional[CurrencyAlpha3Code]
    value: str


class UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnResponseRuleConditionSetConditionsReturnRefundRangeConditionMinRefundAmount(
    BaseModel
):
    currency: Optional[CurrencyAlpha3Code]
    value: str


class UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnResponseRuleConditionSetConditionsReturnShipmentOriginCountryCondition(
    BaseModel
):
    typename__: Literal["ReturnShipmentOriginCountryCondition"] = Field(
        alias="__typename"
    )
    return_shipment_origin_countries: list[CountryAlpha2Code] = Field(
        alias="returnShipmentOriginCountries"
    )


class UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnRuleFeatureNotEnabledError(
    BaseModel
):
    typename__: Literal["ReturnRuleFeatureNotEnabledError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnRuleNotFoundError(
    BaseModel
):
    typename__: Literal["ReturnRuleNotFoundError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    requested_rule_id: str = Field(alias="requestedRuleId")


class UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnRuleStatusUpdateBlockedError(
    BaseModel
):
    typename__: Literal["ReturnRuleStatusUpdateBlockedError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    requested_rule_id: str = Field(alias="requestedRuleId")


class UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnToAddressRule(
    BaseModel
):
    typename__: Literal["ReturnToAddressRule"] = Field(alias="__typename")
    rule_id: str = Field(alias="ruleId")
    name: str
    priority: int
    status: "UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnToAddressRuleStatus"
    address_routing_strategy: Union[
        "UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnToAddressRuleAddressRoutingStrategyReturnToAddressRoutingStrategy",
        "UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnToAddressRuleAddressRoutingStrategyReturnToNearestSellerAddressStrategy",
        "UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnToAddressRuleAddressRoutingStrategyReturnToOriginalShipFromAddressStrategy",
        "UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnToAddressRuleAddressRoutingStrategyReturnToSpecificAddressStrategy",
    ] = Field(alias="addressRoutingStrategy", discriminator="typename__")
    condition_set: "UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnToAddressRuleConditionSet" = Field(
        alias="conditionSet"
    )


class UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnToAddressRuleStatus(
    BaseModel
):
    typename__: Literal[
        "ReturnRuleDisabledStatus", "ReturnRuleEnabledStatus", "SellerReturnRuleStatus"
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnToAddressRuleAddressRoutingStrategyReturnToAddressRoutingStrategy(
    BaseModel
):
    typename__: Literal["ReturnToAddressRoutingStrategy"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnToAddressRuleAddressRoutingStrategyReturnToNearestSellerAddressStrategy(
    BaseModel
):
    typename__: Literal["ReturnToNearestSellerAddressStrategy"] = Field(
        alias="__typename"
    )
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnToAddressRuleAddressRoutingStrategyReturnToOriginalShipFromAddressStrategy(
    BaseModel
):
    typename__: Literal["ReturnToOriginalShipFromAddressStrategy"] = Field(
        alias="__typename"
    )
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnToAddressRuleAddressRoutingStrategyReturnToSpecificAddressStrategy(
    BaseModel
):
    typename__: Literal["ReturnToSpecificAddressStrategy"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")
    return_address: "UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnToAddressRuleAddressRoutingStrategyReturnToSpecificAddressStrategyReturnAddress" = Field(
        alias="returnAddress"
    )


class UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnToAddressRuleAddressRoutingStrategyReturnToSpecificAddressStrategyReturnAddress(
    BaseModel
):
    address_id: Optional[str] = Field(alias="addressId")
    address_line_1: Optional[str] = Field(alias="addressLine1")
    address_line_2: Optional[str] = Field(alias="addressLine2")
    city: Optional[str]
    state_or_province: Optional[str] = Field(alias="stateOrProvince")
    postal_code: Optional[str] = Field(alias="postalCode")
    country_code: Optional[CountryAlpha2Code] = Field(alias="countryCode")


class UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnToAddressRuleConditionSet(
    BaseModel
):
    conditions: list[
        Annotated[
            Union[
                "UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnToAddressRuleConditionSetConditionsReturnItemCategoryCondition",
                "UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnToAddressRuleConditionSetConditionsReturnItemLocationCountryCondition",
                "UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnToAddressRuleConditionSetConditionsReturnListingGroupCondition",
                "UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnToAddressRuleConditionSetConditionsReturnReasonCondition",
                "UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnToAddressRuleConditionSetConditionsReturnRefundRangeCondition",
                "UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnToAddressRuleConditionSetConditionsReturnShipmentOriginCountryCondition",
            ],
            Field(discriminator="typename__"),
        ]
    ]
    operator: ReturnRuleLogicalOperator


class UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnToAddressRuleConditionSetConditionsReturnItemCategoryCondition(
    BaseModel
):
    typename__: Literal["ReturnItemCategoryCondition"] = Field(alias="__typename")
    categories: list[
        "UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnToAddressRuleConditionSetConditionsReturnItemCategoryConditionCategories"
    ]


class UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnToAddressRuleConditionSetConditionsReturnItemCategoryConditionCategories(
    BaseModel
):
    category_id: str = Field(alias="categoryId")


class UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnToAddressRuleConditionSetConditionsReturnItemLocationCountryCondition(
    BaseModel
):
    typename__: Literal["ReturnItemLocationCountryCondition"] = Field(
        alias="__typename"
    )
    item_location_countries: list[CountryAlpha2Code] = Field(
        alias="itemLocationCountries"
    )


class UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnToAddressRuleConditionSetConditionsReturnListingGroupCondition(
    BaseModel
):
    typename__: Literal["ReturnListingGroupCondition"] = Field(alias="__typename")
    return_rule_listing_group_id: str = Field(alias="returnRuleListingGroupId")


class UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnToAddressRuleConditionSetConditionsReturnReasonCondition(
    BaseModel
):
    typename__: Literal["ReturnReasonCondition"] = Field(alias="__typename")
    return_reason_list: list[
        "UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnToAddressRuleConditionSetConditionsReturnReasonConditionReturnReasonList"
    ] = Field(alias="returnReasonList")


class UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnToAddressRuleConditionSetConditionsReturnReasonConditionReturnReasonList(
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


class UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnToAddressRuleConditionSetConditionsReturnRefundRangeCondition(
    BaseModel
):
    typename__: Literal["ReturnRefundRangeCondition"] = Field(alias="__typename")
    max_refund_amount: Optional[
        "UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnToAddressRuleConditionSetConditionsReturnRefundRangeConditionMaxRefundAmount"
    ] = Field(alias="maxRefundAmount")
    min_refund_amount: "UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnToAddressRuleConditionSetConditionsReturnRefundRangeConditionMinRefundAmount" = Field(
        alias="minRefundAmount"
    )


class UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnToAddressRuleConditionSetConditionsReturnRefundRangeConditionMaxRefundAmount(
    BaseModel
):
    currency: Optional[CurrencyAlpha3Code]
    value: str


class UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnToAddressRuleConditionSetConditionsReturnRefundRangeConditionMinRefundAmount(
    BaseModel
):
    currency: Optional[CurrencyAlpha3Code]
    value: str


class UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnToAddressRuleConditionSetConditionsReturnShipmentOriginCountryCondition(
    BaseModel
):
    typename__: Literal["ReturnShipmentOriginCountryCondition"] = Field(
        alias="__typename"
    )
    return_shipment_origin_countries: list[CountryAlpha2Code] = Field(
        alias="returnShipmentOriginCountries"
    )


UpdateSellerReturnRuleStatus.model_rebuild()
UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnResponseRule.model_rebuild()
UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnResponseRuleConditionSet.model_rebuild()
UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnResponseRuleConditionSetConditionsReturnItemCategoryCondition.model_rebuild()
UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnResponseRuleConditionSetConditionsReturnReasonCondition.model_rebuild()
UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnResponseRuleConditionSetConditionsReturnRefundRangeCondition.model_rebuild()
UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnToAddressRule.model_rebuild()
UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnToAddressRuleAddressRoutingStrategyReturnToSpecificAddressStrategy.model_rebuild()
UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnToAddressRuleConditionSet.model_rebuild()
UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnToAddressRuleConditionSetConditionsReturnItemCategoryCondition.model_rebuild()
UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnToAddressRuleConditionSetConditionsReturnReasonCondition.model_rebuild()
UpdateSellerReturnRuleStatusUpdateSellerReturnRuleStatusReturnToAddressRuleConditionSetConditionsReturnRefundRangeCondition.model_rebuild()
