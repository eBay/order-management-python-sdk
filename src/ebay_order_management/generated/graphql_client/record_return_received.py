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


class RecordReturnReceived(BaseModel):
    record_return_received: Union[
        "RecordReturnReceivedRecordReturnReceivedOrderReturn",
        "RecordReturnReceivedRecordReturnReceivedReturnActionNotPermittedError",
        "RecordReturnReceivedRecordReturnReceivedReturnNotFoundError",
    ] = Field(alias="recordReturnReceived", discriminator="typename__")


class RecordReturnReceivedRecordReturnReceivedOrderReturn(BaseModel):
    typename__: Literal["OrderReturn"] = Field(alias="__typename")
    return_id: str = Field(alias="returnId")
    status: Union[
        "RecordReturnReceivedRecordReturnReceivedOrderReturnStatusReturnStatus",
        "RecordReturnReceivedRecordReturnReceivedOrderReturnStatusReturnCancelled",
        "RecordReturnReceivedRecordReturnReceivedOrderReturnStatusReturnClosed",
        "RecordReturnReceivedRecordReturnReceivedOrderReturnStatusReturnDeclined",
        "RecordReturnReceivedRecordReturnReceivedOrderReturnStatusReturnOpen",
        "RecordReturnReceivedRecordReturnReceivedOrderReturnStatusReturnRequested",
    ] = Field(discriminator="typename__")
    closed_at: Optional[str] = Field(alias="closedAt")


class RecordReturnReceivedRecordReturnReceivedOrderReturnStatusReturnStatus(BaseModel):
    typename__: Literal["ReturnStatus"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class RecordReturnReceivedRecordReturnReceivedOrderReturnStatusReturnCancelled(
    BaseModel
):
    typename__: Literal["ReturnCancelled"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class RecordReturnReceivedRecordReturnReceivedOrderReturnStatusReturnClosed(BaseModel):
    typename__: Literal["ReturnClosed"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class RecordReturnReceivedRecordReturnReceivedOrderReturnStatusReturnDeclined(
    BaseModel
):
    typename__: Literal["ReturnDeclined"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class RecordReturnReceivedRecordReturnReceivedOrderReturnStatusReturnOpen(BaseModel):
    typename__: Literal["ReturnOpen"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class RecordReturnReceivedRecordReturnReceivedOrderReturnStatusReturnRequested(
    BaseModel
):
    typename__: Literal["ReturnRequested"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class RecordReturnReceivedRecordReturnReceivedReturnActionNotPermittedError(BaseModel):
    typename__: Literal["ReturnActionNotPermittedError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    available_actions: Optional[
        list[
            "RecordReturnReceivedRecordReturnReceivedReturnActionNotPermittedErrorAvailableActions"
        ]
    ] = Field(alias="availableActions")


class RecordReturnReceivedRecordReturnReceivedReturnActionNotPermittedErrorAvailableActions(
    BaseModel
):
    typename__: Literal[
        "ApproveReturnAction",
        "DeclineReturnAction",
        "NegotiateOnReturnAction",
        "ProcessReturnRefundAction",
        "ProvideRmaNumberReturnAction",
        "ProvideShipmentInfoReturnAction",
        "RecordReturnReceivedAction",
        "ReturnAction",
        "ReturnReferralAction",
        "SendMessageReturnAction",
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class RecordReturnReceivedRecordReturnReceivedReturnNotFoundError(BaseModel):
    typename__: Literal["ReturnNotFoundError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    requested_return_id: str = Field(alias="requestedReturnId")


RecordReturnReceived.model_rebuild()
RecordReturnReceivedRecordReturnReceivedOrderReturn.model_rebuild()
RecordReturnReceivedRecordReturnReceivedReturnActionNotPermittedError.model_rebuild()
