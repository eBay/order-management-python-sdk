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
from .enums import FilenameExtension, PostPurchaseActorRole


class SellerOrderInquiries(BaseModel):
    seller_order_inquiries: Union[
        "SellerOrderInquiriesSellerOrderInquiriesOrderInquiryInvalidDateRangeError",
        "SellerOrderInquiriesSellerOrderInquiriesOrderInquiryInvalidPageSizeError",
        "SellerOrderInquiriesSellerOrderInquiriesOrderInquiryInvalidSearchInputError",
        "SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiries",
    ] = Field(alias="sellerOrderInquiries", discriminator="typename__")


class SellerOrderInquiriesSellerOrderInquiriesOrderInquiryInvalidDateRangeError(
    BaseModel
):
    typename__: Literal["OrderInquiryInvalidDateRangeError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class SellerOrderInquiriesSellerOrderInquiriesOrderInquiryInvalidPageSizeError(
    BaseModel
):
    typename__: Literal["OrderInquiryInvalidPageSizeError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    max_allowed_page_size: int = Field(alias="maxAllowedPageSize")
    min_allowed_page_size: int = Field(alias="minAllowedPageSize")
    requested_page_size: int = Field(alias="requestedPageSize")


class SellerOrderInquiriesSellerOrderInquiriesOrderInquiryInvalidSearchInputError(
    BaseModel
):
    typename__: Literal["OrderInquiryInvalidSearchInputError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiries(BaseModel):
    typename__: Literal["SellerOrderInquiries"] = Field(alias="__typename")
    order_inquiries: Optional[
        list[
            Annotated[
                Union[
                    "SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesOrderInquiry",
                    "SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesItemNotReceivedInquiry",
                ],
                Field(discriminator="typename__"),
            ]
        ]
    ] = Field(alias="orderInquiries")
    pagination: "SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesPagination"


class SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesOrderInquiry(
    BaseModel
):
    typename__: Literal["OrderInquiry"] = Field(alias="__typename")
    closed_at: Optional[str] = Field(alias="closedAt")
    created_at: str = Field(alias="createdAt")
    initiator: PostPurchaseActorRole
    inquirers: list[PostPurchaseActorRole]
    inquiry_id: str = Field(alias="inquiryId")
    provided_information: list[
        "SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesOrderInquiryProvidedInformation"
    ] = Field(alias="providedInformation")
    requested_information: Optional[
        list[
            "SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesOrderInquiryRequestedInformation"
        ]
    ] = Field(alias="requestedInformation")
    responder: PostPurchaseActorRole
    status: "SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesOrderInquiryStatus"


class SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesOrderInquiryProvidedInformation(
    BaseModel
):
    submitted_at: str = Field(alias="submittedAt")
    submitted_information: list[
        Annotated[
            Union[
                "SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesOrderInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTracking",
                "SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesOrderInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmation",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="submittedInformation")
    submitter: PostPurchaseActorRole


class SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesOrderInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTracking(
    BaseModel
):
    typename__: Literal["OrderInquiryShipmentTracking"] = Field(alias="__typename")
    tracking_number: str = Field(alias="trackingNumber")
    shipping_carrier: "SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesOrderInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTrackingShippingCarrier" = Field(
        alias="shippingCarrier"
    )


class SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesOrderInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTrackingShippingCarrier(
    BaseModel
):
    carrier_code: str = Field(alias="carrierCode")
    unsupported_carrier_name: Optional[str] = Field(alias="unsupportedCarrierName")


class SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesOrderInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmation(
    BaseModel
):
    typename__: Literal["OrderInquirySignatureConfirmation"] = Field(alias="__typename")
    signature_confirmation_proof: "SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesOrderInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmationSignatureConfirmationProof" = Field(
        alias="signatureConfirmationProof"
    )
    tracking_number: str = Field(alias="trackingNumber")


class SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesOrderInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmationSignatureConfirmationProof(
    BaseModel
):
    document_id: str = Field(alias="documentId")
    document_name: str = Field(alias="documentName")
    filename_extension: FilenameExtension = Field(alias="filenameExtension")
    uploaded_at: str = Field(alias="uploadedAt")


class SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesOrderInquiryRequestedInformation(
    BaseModel
):
    typename__: Literal[
        "OrderInquiryInformationRequested",
        "ShipmentTrackingInformationRequested",
        "SignatureConfirmationRequested",
    ] = Field(alias="__typename")
    requested_at: str = Field(alias="requestedAt")
    requester: PostPurchaseActorRole


class SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesOrderInquiryStatus(
    BaseModel
):
    typename__: Literal[
        "OrderInquiryClosed", "OrderInquiryOpen", "OrderInquiryStatus"
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesItemNotReceivedInquiry(
    BaseModel
):
    typename__: Literal["ItemNotReceivedInquiry"] = Field(alias="__typename")
    closed_at: Optional[str] = Field(alias="closedAt")
    created_at: str = Field(alias="createdAt")
    initiator: PostPurchaseActorRole
    inquirers: list[PostPurchaseActorRole]
    inquiry_id: str = Field(alias="inquiryId")
    provided_information: list[
        "SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesItemNotReceivedInquiryProvidedInformation"
    ] = Field(alias="providedInformation")
    requested_information: Optional[
        list[
            "SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesItemNotReceivedInquiryRequestedInformation"
        ]
    ] = Field(alias="requestedInformation")
    responder: PostPurchaseActorRole
    status: "SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesItemNotReceivedInquiryStatus"
    inquiry_id: str = Field(alias="inquiryId")
    status: Union[
        "SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesItemNotReceivedInquiryStatusOrderInquiryStatus",
        "SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesItemNotReceivedInquiryStatusOrderInquiryClosed",
        "SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesItemNotReceivedInquiryStatusOrderInquiryOpen",
    ] = Field(discriminator="typename__")
    created_at: str = Field(alias="createdAt")
    closed_at: Optional[str] = Field(alias="closedAt")
    initiator: PostPurchaseActorRole
    responder: PostPurchaseActorRole
    inquirers: list[PostPurchaseActorRole]
    line_items: list[
        "SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesItemNotReceivedInquiryLineItems"
    ] = Field(alias="lineItems")
    seller_available_actions: Optional[
        "SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesItemNotReceivedInquirySellerAvailableActions"
    ] = Field(alias="sellerAvailableActions")


class SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesItemNotReceivedInquiryProvidedInformation(
    BaseModel
):
    submitted_at: str = Field(alias="submittedAt")
    submitted_information: list[
        Annotated[
            Union[
                "SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTracking",
                "SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmation",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="submittedInformation")
    submitter: PostPurchaseActorRole


class SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTracking(
    BaseModel
):
    typename__: Literal["OrderInquiryShipmentTracking"] = Field(alias="__typename")
    tracking_number: str = Field(alias="trackingNumber")
    shipping_carrier: "SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTrackingShippingCarrier" = Field(
        alias="shippingCarrier"
    )


class SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTrackingShippingCarrier(
    BaseModel
):
    carrier_code: str = Field(alias="carrierCode")
    unsupported_carrier_name: Optional[str] = Field(alias="unsupportedCarrierName")


class SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmation(
    BaseModel
):
    typename__: Literal["OrderInquirySignatureConfirmation"] = Field(alias="__typename")
    signature_confirmation_proof: "SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmationSignatureConfirmationProof" = Field(
        alias="signatureConfirmationProof"
    )
    tracking_number: str = Field(alias="trackingNumber")


class SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmationSignatureConfirmationProof(
    BaseModel
):
    document_id: str = Field(alias="documentId")
    document_name: str = Field(alias="documentName")
    filename_extension: FilenameExtension = Field(alias="filenameExtension")
    uploaded_at: str = Field(alias="uploadedAt")


class SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesItemNotReceivedInquiryRequestedInformation(
    BaseModel
):
    typename__: Literal[
        "OrderInquiryInformationRequested",
        "ShipmentTrackingInformationRequested",
        "SignatureConfirmationRequested",
    ] = Field(alias="__typename")
    requested_at: str = Field(alias="requestedAt")
    requester: PostPurchaseActorRole


class SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesItemNotReceivedInquiryStatus(
    BaseModel
):
    typename__: Literal[
        "OrderInquiryClosed", "OrderInquiryOpen", "OrderInquiryStatus"
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesItemNotReceivedInquiryStatusOrderInquiryStatus(
    BaseModel
):
    typename__: Literal["OrderInquiryStatus"] = Field(alias="__typename")


class SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesItemNotReceivedInquiryStatusOrderInquiryClosed(
    BaseModel
):
    typename__: Literal["OrderInquiryClosed"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesItemNotReceivedInquiryStatusOrderInquiryOpen(
    BaseModel
):
    typename__: Literal["OrderInquiryOpen"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesItemNotReceivedInquiryLineItems(
    BaseModel
):
    inquiry_line_item_id: str = Field(alias="inquiryLineItemId")
    quantity: Optional[int]
    order_line_item: "SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesItemNotReceivedInquiryLineItemsOrderLineItem" = Field(
        alias="orderLineItem"
    )


class SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesItemNotReceivedInquiryLineItemsOrderLineItem(
    BaseModel
):
    order_line_item_id: str = Field(alias="orderLineItemId")


class SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesItemNotReceivedInquirySellerAvailableActions(
    BaseModel
):
    respond_by_action: Optional[
        "SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesItemNotReceivedInquirySellerAvailableActionsRespondByAction"
    ] = Field(alias="respondByAction")
    secondary_actions: Optional[
        list[
            "SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesItemNotReceivedInquirySellerAvailableActionsSecondaryActions"
        ]
    ] = Field(alias="secondaryActions")


class SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesItemNotReceivedInquirySellerAvailableActionsRespondByAction(
    BaseModel
):
    respond_action: "SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesItemNotReceivedInquirySellerAvailableActionsRespondByActionRespondAction" = Field(
        alias="respondAction"
    )
    response_due_at: str = Field(alias="responseDueAt")


class SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesItemNotReceivedInquirySellerAvailableActionsRespondByActionRespondAction(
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


class SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesItemNotReceivedInquirySellerAvailableActionsSecondaryActions(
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


class SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesPagination(BaseModel):
    next_cursor: Optional[str] = Field(alias="nextCursor")
    previous_cursor: Optional[str] = Field(alias="previousCursor")


SellerOrderInquiries.model_rebuild()
SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiries.model_rebuild()
SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesOrderInquiry.model_rebuild()
SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesOrderInquiryProvidedInformation.model_rebuild()
SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesOrderInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTracking.model_rebuild()
SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesOrderInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmation.model_rebuild()
SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesItemNotReceivedInquiry.model_rebuild()
SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesItemNotReceivedInquiryProvidedInformation.model_rebuild()
SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTracking.model_rebuild()
SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmation.model_rebuild()
SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesItemNotReceivedInquiryLineItems.model_rebuild()
SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesItemNotReceivedInquirySellerAvailableActions.model_rebuild()
SellerOrderInquiriesSellerOrderInquiriesSellerOrderInquiriesOrderInquiriesItemNotReceivedInquirySellerAvailableActionsRespondByAction.model_rebuild()
