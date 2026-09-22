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


class SendOrderInquiryMessage(BaseModel):
    send_order_inquiry_message: Union[
        "SendOrderInquiryMessageSendOrderInquiryMessageOrderInquiryActionNotPermittedError",
        "SendOrderInquiryMessageSendOrderInquiryMessageOrderInquiryNotFoundError",
        "SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageInputValidationError",
        "SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccess",
    ] = Field(alias="sendOrderInquiryMessage", discriminator="typename__")


class SendOrderInquiryMessageSendOrderInquiryMessageOrderInquiryActionNotPermittedError(
    BaseModel
):
    typename__: Literal["OrderInquiryActionNotPermittedError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    available_actions: Optional[
        list[
            "SendOrderInquiryMessageSendOrderInquiryMessageOrderInquiryActionNotPermittedErrorAvailableActions"
        ]
    ] = Field(alias="availableActions")


class SendOrderInquiryMessageSendOrderInquiryMessageOrderInquiryActionNotPermittedErrorAvailableActions(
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


class SendOrderInquiryMessageSendOrderInquiryMessageOrderInquiryNotFoundError(
    BaseModel
):
    typename__: Literal["OrderInquiryNotFoundError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    inquiry_id: str = Field(alias="inquiryId")


class SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageInputValidationError(
    BaseModel
):
    typename__: Literal["SendOrderInquiryMessageInputValidationError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    violations: list[
        "SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageInputValidationErrorViolations"
    ]


class SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageInputValidationErrorViolations(
    BaseModel
):
    typename__: Literal[
        "OrderInquiryMessageFieldViolation", "SendOrderInquiryMessageInputViolation"
    ] = Field(alias="__typename")
    code: str
    display_message: str = Field(alias="displayMessage")


class SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccess(
    BaseModel
):
    typename__: Literal["SendOrderInquiryMessageSuccess"] = Field(alias="__typename")
    order_inquiry: Union[
        "SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryOrderInquiry",
        "SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiry",
    ] = Field(alias="orderInquiry", discriminator="typename__")


class SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryOrderInquiry(
    BaseModel
):
    typename__: Literal["OrderInquiry"] = Field(alias="__typename")
    closed_at: Optional[str] = Field(alias="closedAt")
    created_at: str = Field(alias="createdAt")
    initiator: PostPurchaseActorRole
    inquirers: list[PostPurchaseActorRole]
    inquiry_id: str = Field(alias="inquiryId")
    provided_information: list[
        "SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryOrderInquiryProvidedInformation"
    ] = Field(alias="providedInformation")
    requested_information: Optional[
        list[
            "SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryOrderInquiryRequestedInformation"
        ]
    ] = Field(alias="requestedInformation")
    responder: PostPurchaseActorRole
    status: "SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryOrderInquiryStatus"


class SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryOrderInquiryProvidedInformation(
    BaseModel
):
    submitted_at: str = Field(alias="submittedAt")
    submitted_information: list[
        Annotated[
            Union[
                "SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryOrderInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTracking",
                "SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryOrderInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmation",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="submittedInformation")
    submitter: PostPurchaseActorRole


class SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryOrderInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTracking(
    BaseModel
):
    typename__: Literal["OrderInquiryShipmentTracking"] = Field(alias="__typename")
    shipping_carrier: "SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryOrderInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTrackingShippingCarrier" = Field(
        alias="shippingCarrier"
    )
    tracking_number: str = Field(alias="trackingNumber")


class SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryOrderInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTrackingShippingCarrier(
    BaseModel
):
    carrier_code: str = Field(alias="carrierCode")
    unsupported_carrier_name: Optional[str] = Field(alias="unsupportedCarrierName")


class SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryOrderInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmation(
    BaseModel
):
    typename__: Literal["OrderInquirySignatureConfirmation"] = Field(alias="__typename")
    signature_confirmation_proof: "SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryOrderInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmationSignatureConfirmationProof" = Field(
        alias="signatureConfirmationProof"
    )
    tracking_number: str = Field(alias="trackingNumber")


class SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryOrderInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmationSignatureConfirmationProof(
    BaseModel
):
    document_id: str = Field(alias="documentId")
    document_name: str = Field(alias="documentName")
    filename_extension: FilenameExtension = Field(alias="filenameExtension")
    uploaded_at: str = Field(alias="uploadedAt")


class SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryOrderInquiryRequestedInformation(
    BaseModel
):
    typename__: Literal[
        "OrderInquiryInformationRequested",
        "ShipmentTrackingInformationRequested",
        "SignatureConfirmationRequested",
    ] = Field(alias="__typename")
    requested_at: str = Field(alias="requestedAt")
    requester: PostPurchaseActorRole


class SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryOrderInquiryStatus(
    BaseModel
):
    typename__: Literal[
        "OrderInquiryClosed", "OrderInquiryOpen", "OrderInquiryStatus"
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiry(
    BaseModel
):
    typename__: Literal["ItemNotReceivedInquiry"] = Field(alias="__typename")
    closed_at: Optional[str] = Field(alias="closedAt")
    created_at: str = Field(alias="createdAt")
    initiator: PostPurchaseActorRole
    inquirers: list[PostPurchaseActorRole]
    inquiry_id: str = Field(alias="inquiryId")
    provided_information: list[
        "SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryProvidedInformation"
    ] = Field(alias="providedInformation")
    requested_information: Optional[
        list[
            "SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryRequestedInformation"
        ]
    ] = Field(alias="requestedInformation")
    responder: PostPurchaseActorRole
    status: "SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryStatus"
    inquiry_id: str = Field(alias="inquiryId")
    status: Union[
        "SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryStatusOrderInquiryStatus",
        "SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryStatusOrderInquiryClosed",
        "SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryStatusOrderInquiryOpen",
    ] = Field(discriminator="typename__")
    created_at: str = Field(alias="createdAt")
    closed_at: Optional[str] = Field(alias="closedAt")
    initiator: PostPurchaseActorRole
    responder: PostPurchaseActorRole
    inquirers: list[PostPurchaseActorRole]
    line_items: list[
        "SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryLineItems"
    ] = Field(alias="lineItems")
    seller_available_actions: Optional[
        "SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquirySellerAvailableActions"
    ] = Field(alias="sellerAvailableActions")
    requested_information: Optional[
        list[
            Annotated[
                Union[
                    "SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryRequestedInformationOrderInquiryInformationRequested",
                    "SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryRequestedInformationShipmentTrackingInformationRequested",
                    "SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryRequestedInformationSignatureConfirmationRequested",
                ],
                Field(discriminator="typename__"),
            ]
        ]
    ] = Field(alias="requestedInformation")
    provided_information: list[
        "SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryProvidedInformation"
    ] = Field(alias="providedInformation")
    cases: Optional[
        list[
            "SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryCases"
        ]
    ]
    refunds: Optional[
        list[
            "SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryRefunds"
        ]
    ]


class SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryProvidedInformation(
    BaseModel
):
    submitted_at: str = Field(alias="submittedAt")
    submitted_information: list[
        Annotated[
            Union[
                "SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTracking",
                "SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmation",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="submittedInformation")
    submitter: PostPurchaseActorRole


class SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTracking(
    BaseModel
):
    typename__: Literal["OrderInquiryShipmentTracking"] = Field(alias="__typename")
    shipping_carrier: "SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTrackingShippingCarrier" = Field(
        alias="shippingCarrier"
    )
    tracking_number: str = Field(alias="trackingNumber")


class SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTrackingShippingCarrier(
    BaseModel
):
    carrier_code: str = Field(alias="carrierCode")
    unsupported_carrier_name: Optional[str] = Field(alias="unsupportedCarrierName")


class SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmation(
    BaseModel
):
    typename__: Literal["OrderInquirySignatureConfirmation"] = Field(alias="__typename")
    signature_confirmation_proof: "SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmationSignatureConfirmationProof" = Field(
        alias="signatureConfirmationProof"
    )
    tracking_number: str = Field(alias="trackingNumber")


class SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmationSignatureConfirmationProof(
    BaseModel
):
    document_id: str = Field(alias="documentId")
    document_name: str = Field(alias="documentName")
    filename_extension: FilenameExtension = Field(alias="filenameExtension")
    uploaded_at: str = Field(alias="uploadedAt")


class SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryRequestedInformation(
    BaseModel
):
    typename__: Literal[
        "OrderInquiryInformationRequested",
        "ShipmentTrackingInformationRequested",
        "SignatureConfirmationRequested",
    ] = Field(alias="__typename")
    requested_at: str = Field(alias="requestedAt")
    requester: PostPurchaseActorRole


class SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryStatus(
    BaseModel
):
    typename__: Literal[
        "OrderInquiryClosed", "OrderInquiryOpen", "OrderInquiryStatus"
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryStatusOrderInquiryStatus(
    BaseModel
):
    typename__: Literal["OrderInquiryStatus"] = Field(alias="__typename")


class SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryStatusOrderInquiryClosed(
    BaseModel
):
    typename__: Literal["OrderInquiryClosed"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryStatusOrderInquiryOpen(
    BaseModel
):
    typename__: Literal["OrderInquiryOpen"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryLineItems(
    BaseModel
):
    inquiry_line_item_id: str = Field(alias="inquiryLineItemId")
    quantity: Optional[int]
    order_line_item: "SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryLineItemsOrderLineItem" = Field(
        alias="orderLineItem"
    )


class SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryLineItemsOrderLineItem(
    BaseModel
):
    order_line_item_id: str = Field(alias="orderLineItemId")


class SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquirySellerAvailableActions(
    BaseModel
):
    respond_by_action: Optional[
        "SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsRespondByAction"
    ] = Field(alias="respondByAction")
    secondary_actions: Optional[
        list[
            "SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsSecondaryActions"
        ]
    ] = Field(alias="secondaryActions")


class SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsRespondByAction(
    BaseModel
):
    respond_action: "SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsRespondByActionRespondAction" = Field(
        alias="respondAction"
    )
    response_due_at: str = Field(alias="responseDueAt")


class SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsRespondByActionRespondAction(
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


class SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsSecondaryActions(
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


class SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryRequestedInformationOrderInquiryInformationRequested(
    BaseModel
):
    typename__: Literal["OrderInquiryInformationRequested"] = Field(alias="__typename")


class SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryRequestedInformationShipmentTrackingInformationRequested(
    BaseModel
):
    typename__: Literal["ShipmentTrackingInformationRequested"] = Field(
        alias="__typename"
    )
    requester: PostPurchaseActorRole
    requested_at: str = Field(alias="requestedAt")


class SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryRequestedInformationSignatureConfirmationRequested(
    BaseModel
):
    typename__: Literal["SignatureConfirmationRequested"] = Field(alias="__typename")
    requester: PostPurchaseActorRole
    requested_at: str = Field(alias="requestedAt")


class SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryCases(
    BaseModel
):
    case_id: str = Field(alias="caseId")
    status: Union[
        "SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryCasesStatusPostPurchaseCaseStatus",
        "SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryCasesStatusPostPurchaseCaseClosed",
        "SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryCasesStatusPostPurchaseCaseOpen",
    ] = Field(discriminator="typename__")
    reason: "SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryCasesReason"


class SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryCasesStatusPostPurchaseCaseStatus(
    BaseModel
):
    typename__: Literal["PostPurchaseCaseOnHold", "PostPurchaseCaseStatus"] = Field(
        alias="__typename"
    )


class SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryCasesStatusPostPurchaseCaseClosed(
    BaseModel
):
    typename__: Literal["PostPurchaseCaseClosed"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryCasesStatusPostPurchaseCaseOpen(
    BaseModel
):
    typename__: Literal["PostPurchaseCaseOpen"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryCasesReason(
    BaseModel
):
    typename__: Literal[
        "BuyerConfirmedDelivery",
        "ConfirmedDelivery",
        "DamagedItemReturned",
        "HeldAtCustoms",
        "NoRefundForReturnShipping",
        "OtherReferral",
        "OtherReferralReason",
        "PostPurchaseCaseReferralReason",
        "ReceivedEmptyBox",
        "RefundNotReceived",
        "RefundedBuyer",
        "ReplacementSent",
        "ReturnNotReceived",
        "ReturnedWrongItem",
        "SellerConfirmedShipment",
        "UnableToReachAgreement",
        "UnresponsiveTradingPartner",
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryRefunds(
    BaseModel
):
    refund_id: str = Field(alias="refundId")


SendOrderInquiryMessage.model_rebuild()
SendOrderInquiryMessageSendOrderInquiryMessageOrderInquiryActionNotPermittedError.model_rebuild()
SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageInputValidationError.model_rebuild()
SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccess.model_rebuild()
SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryOrderInquiry.model_rebuild()
SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryOrderInquiryProvidedInformation.model_rebuild()
SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryOrderInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTracking.model_rebuild()
SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryOrderInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmation.model_rebuild()
SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiry.model_rebuild()
SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryProvidedInformation.model_rebuild()
SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTracking.model_rebuild()
SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmation.model_rebuild()
SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryLineItems.model_rebuild()
SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquirySellerAvailableActions.model_rebuild()
SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsRespondByAction.model_rebuild()
SendOrderInquiryMessageSendOrderInquiryMessageSendOrderInquiryMessageSuccessOrderInquiryItemNotReceivedInquiryCases.model_rebuild()
