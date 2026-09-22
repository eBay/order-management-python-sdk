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

class ActivityEnum(str, Enum):
    DISPUTE_OPENED = "DISPUTE_OPENED",
    ADDITIONAL_EVIDENCE_REQUEST = "ADDITIONAL_EVIDENCE_REQUEST",
    EVIDENCE_PROVIDED = "EVIDENCE_PROVIDED",
    EVIDENCE_REQUEST_OVERDUE = "EVIDENCE_REQUEST_OVERDUE",
    DEFENCE_EXECUTED = "DEFENCE_EXECUTED",
    DISPUTE_CLOSED = "DISPUTE_CLOSED",
    SELLER_ACCEPT = "SELLER_ACCEPT",
    SELLER_ACCEPT_WITH_RETURN = "SELLER_ACCEPT_WITH_RETURN",
    SELLER_CONTEST = "SELLER_CONTEST",
    DISPUTE_UPDATED = "DISPUTE_UPDATED",
    SELLER_RESPONSE_OVERDUE = "SELLER_RESPONSE_OVERDUE",
    DISPUTE_REOPENED = "DISPUTE_REOPENED",
    DISPUTE_REVERSED = "DISPUTE_REVERSED",
    APPEAL_DENIED = "APPEAL_DENIED",
    APPEAL_GRANTED = "APPEAL_GRANTED",

