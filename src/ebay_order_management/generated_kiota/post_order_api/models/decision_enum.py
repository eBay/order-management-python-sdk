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

class DecisionEnum(str, Enum):
    PROVIDE_RMA = "PROVIDE_RMA",
    APPROVE = "APPROVE",
    APPROVE_WITHOUT_EBAY_LABEL = "APPROVE_WITHOUT_EBAY_LABEL",
    DECLINE = "DECLINE",
    OFFER_RETURN = "OFFER_RETURN",
    OFFER_RETURN_WITHOUT_LABEL = "OFFER_RETURN_WITHOUT_LABEL",
    OFFER_PARTIAL_REFUND = "OFFER_PARTIAL_REFUND",
    ACCEPT_PARTIAL_REFUND = "ACCEPT_PARTIAL_REFUND",
    DECLINE_PARTIAL_REFUND = "DECLINE_PARTIAL_REFUND",
    OFFER_REPLACEMENT = "OFFER_REPLACEMENT",
    ACCEPT_REPLACEMENT_OFFER = "ACCEPT_REPLACEMENT_OFFER",
    DECLINE_REPLACEMENT_OFFER = "DECLINE_REPLACEMENT_OFFER",
    UNKNOWN = "UNKNOWN",

