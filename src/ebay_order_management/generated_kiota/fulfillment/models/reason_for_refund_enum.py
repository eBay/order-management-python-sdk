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

class ReasonForRefundEnum(str, Enum):
    BUYER_CANCEL = "BUYER_CANCEL",
    SELLER_CANCEL = "SELLER_CANCEL",
    ITEM_NOT_RECEIVED = "ITEM_NOT_RECEIVED",
    BUYER_RETURN = "BUYER_RETURN",
    ITEM_NOT_AS_DESCRIBED = "ITEM_NOT_AS_DESCRIBED",
    OTHER_ADJUSTMENT = "OTHER_ADJUSTMENT",
    SHIPPING_DISCOUNT = "SHIPPING_DISCOUNT",

