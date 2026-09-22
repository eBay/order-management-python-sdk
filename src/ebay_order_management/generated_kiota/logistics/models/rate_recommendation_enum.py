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

from enum import Enum

class RateRecommendationEnum(str, Enum):
    BUYER_CHOSEN = "BUYER_CHOSEN",
    CHEAPEST_ON_TIME = "CHEAPEST_ON_TIME",
    EBAY_PLUS_OK = "EBAY_PLUS_OK",
    FASTEST_ON_TIME = "FASTEST_ON_TIME",
    GUARANTEED_DELIVERY_OK = "GUARANTEED_DELIVERY_OK",

