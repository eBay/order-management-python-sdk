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

class DisputeReasonEnum(str, Enum):
    TRANSACTION_ISSUE = "TRANSACTION_ISSUE",
    FRAUD = "FRAUD",
    ITEM_NOT_RECEIVED = "ITEM_NOT_RECEIVED",
    SIGNIFICANTLY_NOT_AS_DESCRIBED = "SIGNIFICANTLY_NOT_AS_DESCRIBED",
    CREDIT_NOT_PROCESSED = "CREDIT_NOT_PROCESSED",
    COUNTERFEIT = "COUNTERFEIT",
    DUPLICATE_AMOUNT = "DUPLICATE_AMOUNT",
    INCORRECT_AMOUNT = "INCORRECT_AMOUNT",
    CANCELLATION = "CANCELLATION",
    RETURN_REFUND_NOT_PROCESSED = "RETURN_REFUND_NOT_PROCESSED",
    AUTHORIZATION_FAILED = "AUTHORIZATION_FAILED",

