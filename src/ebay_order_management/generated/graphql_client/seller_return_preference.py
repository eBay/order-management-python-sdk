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
from .enums import ListingMarketplace, ReturnPreferenceStatus


class SellerReturnPreference(BaseModel):
    seller_return_preference: Union[
        "SellerReturnPreferenceSellerReturnPreferenceReturnPreferenceNotFoundError",
        "SellerReturnPreferenceSellerReturnPreferenceSellerReturnPreferences",
    ] = Field(alias="sellerReturnPreference", discriminator="typename__")


class SellerReturnPreferenceSellerReturnPreferenceReturnPreferenceNotFoundError(
    BaseModel
):
    typename__: Literal["ReturnPreferenceNotFoundError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class SellerReturnPreferenceSellerReturnPreferenceSellerReturnPreferences(BaseModel):
    typename__: Literal["SellerReturnPreferences"] = Field(alias="__typename")
    listing_marketplace: ListingMarketplace = Field(alias="listingMarketplace")
    rma_preference: Optional[
        "SellerReturnPreferenceSellerReturnPreferenceSellerReturnPreferencesRmaPreference"
    ] = Field(alias="rmaPreference")


class SellerReturnPreferenceSellerReturnPreferenceSellerReturnPreferencesRmaPreference(
    BaseModel
):
    preference_status: ReturnPreferenceStatus = Field(alias="preferenceStatus")


SellerReturnPreference.model_rebuild()
SellerReturnPreferenceSellerReturnPreferenceSellerReturnPreferences.model_rebuild()
