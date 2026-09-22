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
from .enums import PostPurchaseActorRole


class ProcessOrderInquiryRefund(BaseModel):
    process_order_inquiry_refund: Union[
        "ProcessOrderInquiryRefundProcessOrderInquiryRefundOrderInquiryActionNotPermittedError",
        "ProcessOrderInquiryRefundProcessOrderInquiryRefundOrderInquiryNotFoundError",
        "ProcessOrderInquiryRefundProcessOrderInquiryRefundProcessOrderInquiryRefundSuccess",
        "ProcessOrderInquiryRefundProcessOrderInquiryRefundRefundAuthorizationFailedError",
        "ProcessOrderInquiryRefundProcessOrderInquiryRefundRefundBlockedByPaymentDisputeError",
        "ProcessOrderInquiryRefundProcessOrderInquiryRefundRefundInstrumentDeclinedError",
        "ProcessOrderInquiryRefundProcessOrderInquiryRefundRefundInstrumentInsufficientFundsError",
        "ProcessOrderInquiryRefundProcessOrderInquiryRefundRefundInstrumentInvalidError",
        "ProcessOrderInquiryRefundProcessOrderInquiryRefundRefundProcessingError",
    ] = Field(alias="processOrderInquiryRefund", discriminator="typename__")


class ProcessOrderInquiryRefundProcessOrderInquiryRefundOrderInquiryActionNotPermittedError(
    BaseModel
):
    typename__: Literal["OrderInquiryActionNotPermittedError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    available_actions: Optional[
        list[
            "ProcessOrderInquiryRefundProcessOrderInquiryRefundOrderInquiryActionNotPermittedErrorAvailableActions"
        ]
    ] = Field(alias="availableActions")


class ProcessOrderInquiryRefundProcessOrderInquiryRefundOrderInquiryActionNotPermittedErrorAvailableActions(
    BaseModel
):
    typename__: Literal[
        "OrderInquiryAction",
        "OrderInquiryCloseAction",
        "OrderInquiryProvideInfoAction",
        "OrderInquiryReferralAction",
        "OrderInquiryRefundAction",
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class ProcessOrderInquiryRefundProcessOrderInquiryRefundOrderInquiryNotFoundError(
    BaseModel
):
    typename__: Literal["OrderInquiryNotFoundError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    inquiry_id: str = Field(alias="inquiryId")


class ProcessOrderInquiryRefundProcessOrderInquiryRefundProcessOrderInquiryRefundSuccess(
    BaseModel
):
    typename__: Literal["ProcessOrderInquiryRefundSuccess"] = Field(alias="__typename")
    order_inquiry: Union[
        "ProcessOrderInquiryRefundProcessOrderInquiryRefundProcessOrderInquiryRefundSuccessOrderInquiryOrderInquiry",
        "ProcessOrderInquiryRefundProcessOrderInquiryRefundProcessOrderInquiryRefundSuccessOrderInquiryItemNotReceivedInquiry",
    ] = Field(alias="orderInquiry", discriminator="typename__")


class ProcessOrderInquiryRefundProcessOrderInquiryRefundProcessOrderInquiryRefundSuccessOrderInquiryOrderInquiry(
    BaseModel
):
    typename__: Literal["OrderInquiry"] = Field(alias="__typename")


class ProcessOrderInquiryRefundProcessOrderInquiryRefundProcessOrderInquiryRefundSuccessOrderInquiryItemNotReceivedInquiry(
    BaseModel
):
    typename__: Literal["ItemNotReceivedInquiry"] = Field(alias="__typename")
    inquiry_id: str = Field(alias="inquiryId")
    status: Union[
        "ProcessOrderInquiryRefundProcessOrderInquiryRefundProcessOrderInquiryRefundSuccessOrderInquiryItemNotReceivedInquiryStatusOrderInquiryStatus",
        "ProcessOrderInquiryRefundProcessOrderInquiryRefundProcessOrderInquiryRefundSuccessOrderInquiryItemNotReceivedInquiryStatusOrderInquiryClosed",
        "ProcessOrderInquiryRefundProcessOrderInquiryRefundProcessOrderInquiryRefundSuccessOrderInquiryItemNotReceivedInquiryStatusOrderInquiryOpen",
    ] = Field(discriminator="typename__")
    created_at: str = Field(alias="createdAt")
    closed_at: Optional[str] = Field(alias="closedAt")
    initiator: PostPurchaseActorRole
    responder: PostPurchaseActorRole
    inquirers: list[PostPurchaseActorRole]
    line_items: list[
        "ProcessOrderInquiryRefundProcessOrderInquiryRefundProcessOrderInquiryRefundSuccessOrderInquiryItemNotReceivedInquiryLineItems"
    ] = Field(alias="lineItems")
    seller_available_actions: Optional[
        "ProcessOrderInquiryRefundProcessOrderInquiryRefundProcessOrderInquiryRefundSuccessOrderInquiryItemNotReceivedInquirySellerAvailableActions"
    ] = Field(alias="sellerAvailableActions")
    refunds: Optional[
        list[
            "ProcessOrderInquiryRefundProcessOrderInquiryRefundProcessOrderInquiryRefundSuccessOrderInquiryItemNotReceivedInquiryRefunds"
        ]
    ]


class ProcessOrderInquiryRefundProcessOrderInquiryRefundProcessOrderInquiryRefundSuccessOrderInquiryItemNotReceivedInquiryStatusOrderInquiryStatus(
    BaseModel
):
    typename__: Literal["OrderInquiryStatus"] = Field(alias="__typename")


class ProcessOrderInquiryRefundProcessOrderInquiryRefundProcessOrderInquiryRefundSuccessOrderInquiryItemNotReceivedInquiryStatusOrderInquiryClosed(
    BaseModel
):
    typename__: Literal["OrderInquiryClosed"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class ProcessOrderInquiryRefundProcessOrderInquiryRefundProcessOrderInquiryRefundSuccessOrderInquiryItemNotReceivedInquiryStatusOrderInquiryOpen(
    BaseModel
):
    typename__: Literal["OrderInquiryOpen"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class ProcessOrderInquiryRefundProcessOrderInquiryRefundProcessOrderInquiryRefundSuccessOrderInquiryItemNotReceivedInquiryLineItems(
    BaseModel
):
    inquiry_line_item_id: str = Field(alias="inquiryLineItemId")
    quantity: Optional[int]
    order_line_item: "ProcessOrderInquiryRefundProcessOrderInquiryRefundProcessOrderInquiryRefundSuccessOrderInquiryItemNotReceivedInquiryLineItemsOrderLineItem" = Field(
        alias="orderLineItem"
    )


class ProcessOrderInquiryRefundProcessOrderInquiryRefundProcessOrderInquiryRefundSuccessOrderInquiryItemNotReceivedInquiryLineItemsOrderLineItem(
    BaseModel
):
    order_line_item_id: str = Field(alias="orderLineItemId")


class ProcessOrderInquiryRefundProcessOrderInquiryRefundProcessOrderInquiryRefundSuccessOrderInquiryItemNotReceivedInquirySellerAvailableActions(
    BaseModel
):
    respond_by_action: Optional[
        "ProcessOrderInquiryRefundProcessOrderInquiryRefundProcessOrderInquiryRefundSuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsRespondByAction"
    ] = Field(alias="respondByAction")
    secondary_actions: Optional[
        list[
            "ProcessOrderInquiryRefundProcessOrderInquiryRefundProcessOrderInquiryRefundSuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsSecondaryActions"
        ]
    ] = Field(alias="secondaryActions")


class ProcessOrderInquiryRefundProcessOrderInquiryRefundProcessOrderInquiryRefundSuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsRespondByAction(
    BaseModel
):
    respond_action: "ProcessOrderInquiryRefundProcessOrderInquiryRefundProcessOrderInquiryRefundSuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsRespondByActionRespondAction" = Field(
        alias="respondAction"
    )
    response_due_at: str = Field(alias="responseDueAt")


class ProcessOrderInquiryRefundProcessOrderInquiryRefundProcessOrderInquiryRefundSuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsRespondByActionRespondAction(
    BaseModel
):
    typename__: Literal[
        "OrderInquiryAction",
        "OrderInquiryCloseAction",
        "OrderInquiryProvideInfoAction",
        "OrderInquiryReferralAction",
        "OrderInquiryRefundAction",
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class ProcessOrderInquiryRefundProcessOrderInquiryRefundProcessOrderInquiryRefundSuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsSecondaryActions(
    BaseModel
):
    typename__: Literal[
        "OrderInquiryAction",
        "OrderInquiryCloseAction",
        "OrderInquiryProvideInfoAction",
        "OrderInquiryReferralAction",
        "OrderInquiryRefundAction",
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class ProcessOrderInquiryRefundProcessOrderInquiryRefundProcessOrderInquiryRefundSuccessOrderInquiryItemNotReceivedInquiryRefunds(
    BaseModel
):
    refund_id: str = Field(alias="refundId")


class ProcessOrderInquiryRefundProcessOrderInquiryRefundRefundAuthorizationFailedError(
    BaseModel
):
    typename__: Literal["RefundAuthorizationFailedError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class ProcessOrderInquiryRefundProcessOrderInquiryRefundRefundBlockedByPaymentDisputeError(
    BaseModel
):
    typename__: Literal["RefundBlockedByPaymentDisputeError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class ProcessOrderInquiryRefundProcessOrderInquiryRefundRefundInstrumentDeclinedError(
    BaseModel
):
    typename__: Literal["RefundInstrumentDeclinedError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class ProcessOrderInquiryRefundProcessOrderInquiryRefundRefundInstrumentInsufficientFundsError(
    BaseModel
):
    typename__: Literal["RefundInstrumentInsufficientFundsError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class ProcessOrderInquiryRefundProcessOrderInquiryRefundRefundInstrumentInvalidError(
    BaseModel
):
    typename__: Literal["RefundInstrumentInvalidError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class ProcessOrderInquiryRefundProcessOrderInquiryRefundRefundProcessingError(
    BaseModel
):
    typename__: Literal["RefundProcessingError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


ProcessOrderInquiryRefund.model_rebuild()
ProcessOrderInquiryRefundProcessOrderInquiryRefundOrderInquiryActionNotPermittedError.model_rebuild()
ProcessOrderInquiryRefundProcessOrderInquiryRefundProcessOrderInquiryRefundSuccess.model_rebuild()
ProcessOrderInquiryRefundProcessOrderInquiryRefundProcessOrderInquiryRefundSuccessOrderInquiryItemNotReceivedInquiry.model_rebuild()
ProcessOrderInquiryRefundProcessOrderInquiryRefundProcessOrderInquiryRefundSuccessOrderInquiryItemNotReceivedInquiryLineItems.model_rebuild()
ProcessOrderInquiryRefundProcessOrderInquiryRefundProcessOrderInquiryRefundSuccessOrderInquiryItemNotReceivedInquirySellerAvailableActions.model_rebuild()
ProcessOrderInquiryRefundProcessOrderInquiryRefundProcessOrderInquiryRefundSuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsRespondByAction.model_rebuild()
