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

class EvidenceTypeEnum(str, Enum):
    PROOF_OF_DELIVERY = "PROOF_OF_DELIVERY",
    PROOF_OF_AUTHENTICITY = "PROOF_OF_AUTHENTICITY",
    PROOF_OF_ITEM_AS_DESCRIBED = "PROOF_OF_ITEM_AS_DESCRIBED",
    PROOF_OF_CREDIT_NOT_DUE = "PROOF_OF_CREDIT_NOT_DUE",
    PROOF_OF_RETURN_NOT_RECEIVED = "PROOF_OF_RETURN_NOT_RECEIVED",
    PROOF_OF_DELIVERY_AS_FILE = "PROOF_OF_DELIVERY_AS_FILE",
    PROOF_OF_DELIVERY_SIGNATURE = "PROOF_OF_DELIVERY_SIGNATURE",
    PROOF_OF_PICKUP = "PROOF_OF_PICKUP",
    OPTIONAL_SUPPORTING_DOCUMENTS = "OPTIONAL_SUPPORTING_DOCUMENTS",

