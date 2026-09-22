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


class SubmitOrderInquiryReferral(BaseModel):
    submit_order_inquiry_referral: Union[
        "SubmitOrderInquiryReferralSubmitOrderInquiryReferralOrderInquiryActionNotPermittedError",
        "SubmitOrderInquiryReferralSubmitOrderInquiryReferralOrderInquiryNotFoundError",
        "SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralInputValidationError",
        "SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccess",
    ] = Field(alias="submitOrderInquiryReferral", discriminator="typename__")


class SubmitOrderInquiryReferralSubmitOrderInquiryReferralOrderInquiryActionNotPermittedError(
    BaseModel
):
    typename__: Literal["OrderInquiryActionNotPermittedError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    available_actions: Optional[
        list[
            "SubmitOrderInquiryReferralSubmitOrderInquiryReferralOrderInquiryActionNotPermittedErrorAvailableActions"
        ]
    ] = Field(alias="availableActions")


class SubmitOrderInquiryReferralSubmitOrderInquiryReferralOrderInquiryActionNotPermittedErrorAvailableActions(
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


class SubmitOrderInquiryReferralSubmitOrderInquiryReferralOrderInquiryNotFoundError(
    BaseModel
):
    typename__: Literal["OrderInquiryNotFoundError"] = Field(alias="__typename")
    inquiry_id: str = Field(alias="inquiryId")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


class SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralInputValidationError(
    BaseModel
):
    typename__: Literal["SubmitOrderInquiryReferralInputValidationError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    violations: list[
        "SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralInputValidationErrorViolations"
    ]


class SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralInputValidationErrorViolations(
    BaseModel
):
    typename__: Literal[
        "OrderInquiryMessageFieldViolation",
        "OrderInquiryReferralViolation",
        "SubmitOrderInquiryReferralInputViolation",
    ] = Field(alias="__typename")
    code: str
    display_message: str = Field(alias="displayMessage")


class SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccess(
    BaseModel
):
    typename__: Literal["SubmitOrderInquiryReferralSuccess"] = Field(alias="__typename")
    order_inquiry: Union[
        "SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryOrderInquiry",
        "SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiry",
    ] = Field(alias="orderInquiry", discriminator="typename__")


class SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryOrderInquiry(
    BaseModel
):
    typename__: Literal["OrderInquiry"] = Field(alias="__typename")
    closed_at: Optional[str] = Field(alias="closedAt")
    created_at: str = Field(alias="createdAt")
    initiator: PostPurchaseActorRole
    inquirers: list[PostPurchaseActorRole]
    inquiry_id: str = Field(alias="inquiryId")
    provided_information: list[
        "SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryOrderInquiryProvidedInformation"
    ] = Field(alias="providedInformation")
    requested_information: Optional[
        list[
            "SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryOrderInquiryRequestedInformation"
        ]
    ] = Field(alias="requestedInformation")
    responder: PostPurchaseActorRole
    status: "SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryOrderInquiryStatus"


class SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryOrderInquiryProvidedInformation(
    BaseModel
):
    submitted_information: list[
        Annotated[
            Union[
                "SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryOrderInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTracking",
                "SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryOrderInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmation",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="submittedInformation")
    submitted_at: str = Field(alias="submittedAt")
    submitter: PostPurchaseActorRole


class SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryOrderInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTracking(
    BaseModel
):
    typename__: Literal["OrderInquiryShipmentTracking"] = Field(alias="__typename")
    shipping_carrier: "SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryOrderInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTrackingShippingCarrier" = Field(
        alias="shippingCarrier"
    )
    tracking_number: str = Field(alias="trackingNumber")


class SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryOrderInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTrackingShippingCarrier(
    BaseModel
):
    carrier_code: str = Field(alias="carrierCode")
    unsupported_carrier_name: Optional[str] = Field(alias="unsupportedCarrierName")


class SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryOrderInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmation(
    BaseModel
):
    typename__: Literal["OrderInquirySignatureConfirmation"] = Field(alias="__typename")
    signature_confirmation_proof: "SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryOrderInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmationSignatureConfirmationProof" = Field(
        alias="signatureConfirmationProof"
    )
    tracking_number: str = Field(alias="trackingNumber")


class SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryOrderInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmationSignatureConfirmationProof(
    BaseModel
):
    document_id: str = Field(alias="documentId")
    document_name: str = Field(alias="documentName")
    filename_extension: FilenameExtension = Field(alias="filenameExtension")
    uploaded_at: str = Field(alias="uploadedAt")


class SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryOrderInquiryRequestedInformation(
    BaseModel
):
    typename__: Literal[
        "OrderInquiryInformationRequested",
        "ShipmentTrackingInformationRequested",
        "SignatureConfirmationRequested",
    ] = Field(alias="__typename")
    requested_at: str = Field(alias="requestedAt")
    requester: PostPurchaseActorRole


class SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryOrderInquiryStatus(
    BaseModel
):
    typename__: Literal[
        "OrderInquiryClosed", "OrderInquiryOpen", "OrderInquiryStatus"
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiry(
    BaseModel
):
    typename__: Literal["ItemNotReceivedInquiry"] = Field(alias="__typename")
    closed_at: Optional[str] = Field(alias="closedAt")
    created_at: str = Field(alias="createdAt")
    initiator: PostPurchaseActorRole
    inquirers: list[PostPurchaseActorRole]
    inquiry_id: str = Field(alias="inquiryId")
    provided_information: list[
        "SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiryProvidedInformation"
    ] = Field(alias="providedInformation")
    requested_information: Optional[
        list[
            "SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiryRequestedInformation"
        ]
    ] = Field(alias="requestedInformation")
    responder: PostPurchaseActorRole
    status: "SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiryStatus"
    inquiry_id: str = Field(alias="inquiryId")
    status: Union[
        "SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiryStatusOrderInquiryStatus",
        "SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiryStatusOrderInquiryClosed",
        "SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiryStatusOrderInquiryOpen",
    ] = Field(discriminator="typename__")
    created_at: str = Field(alias="createdAt")
    closed_at: Optional[str] = Field(alias="closedAt")
    initiator: PostPurchaseActorRole
    responder: PostPurchaseActorRole
    inquirers: list[PostPurchaseActorRole]
    line_items: list[
        "SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiryLineItems"
    ] = Field(alias="lineItems")
    seller_available_actions: Optional[
        "SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquirySellerAvailableActions"
    ] = Field(alias="sellerAvailableActions")
    cases: Optional[
        list[
            "SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiryCases"
        ]
    ]
    refunds: Optional[
        list[
            "SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiryRefunds"
        ]
    ]


class SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiryProvidedInformation(
    BaseModel
):
    submitted_information: list[
        Annotated[
            Union[
                "SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTracking",
                "SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmation",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="submittedInformation")
    submitted_at: str = Field(alias="submittedAt")
    submitter: PostPurchaseActorRole


class SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTracking(
    BaseModel
):
    typename__: Literal["OrderInquiryShipmentTracking"] = Field(alias="__typename")
    shipping_carrier: "SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTrackingShippingCarrier" = Field(
        alias="shippingCarrier"
    )
    tracking_number: str = Field(alias="trackingNumber")


class SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTrackingShippingCarrier(
    BaseModel
):
    carrier_code: str = Field(alias="carrierCode")
    unsupported_carrier_name: Optional[str] = Field(alias="unsupportedCarrierName")


class SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmation(
    BaseModel
):
    typename__: Literal["OrderInquirySignatureConfirmation"] = Field(alias="__typename")
    signature_confirmation_proof: "SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmationSignatureConfirmationProof" = Field(
        alias="signatureConfirmationProof"
    )
    tracking_number: str = Field(alias="trackingNumber")


class SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmationSignatureConfirmationProof(
    BaseModel
):
    document_id: str = Field(alias="documentId")
    document_name: str = Field(alias="documentName")
    filename_extension: FilenameExtension = Field(alias="filenameExtension")
    uploaded_at: str = Field(alias="uploadedAt")


class SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiryRequestedInformation(
    BaseModel
):
    typename__: Literal[
        "OrderInquiryInformationRequested",
        "ShipmentTrackingInformationRequested",
        "SignatureConfirmationRequested",
    ] = Field(alias="__typename")
    requested_at: str = Field(alias="requestedAt")
    requester: PostPurchaseActorRole


class SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiryStatus(
    BaseModel
):
    typename__: Literal[
        "OrderInquiryClosed", "OrderInquiryOpen", "OrderInquiryStatus"
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiryStatusOrderInquiryStatus(
    BaseModel
):
    typename__: Literal["OrderInquiryStatus"] = Field(alias="__typename")


class SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiryStatusOrderInquiryClosed(
    BaseModel
):
    typename__: Literal["OrderInquiryClosed"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiryStatusOrderInquiryOpen(
    BaseModel
):
    typename__: Literal["OrderInquiryOpen"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiryLineItems(
    BaseModel
):
    inquiry_line_item_id: str = Field(alias="inquiryLineItemId")
    quantity: Optional[int]
    order_line_item: "SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiryLineItemsOrderLineItem" = Field(
        alias="orderLineItem"
    )


class SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiryLineItemsOrderLineItem(
    BaseModel
):
    order_line_item_id: str = Field(alias="orderLineItemId")


class SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquirySellerAvailableActions(
    BaseModel
):
    respond_by_action: Optional[
        "SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsRespondByAction"
    ] = Field(alias="respondByAction")
    secondary_actions: Optional[
        list[
            "SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsSecondaryActions"
        ]
    ] = Field(alias="secondaryActions")


class SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsRespondByAction(
    BaseModel
):
    respond_action: "SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsRespondByActionRespondAction" = Field(
        alias="respondAction"
    )
    response_due_at: str = Field(alias="responseDueAt")


class SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsRespondByActionRespondAction(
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


class SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsSecondaryActions(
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


class SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiryCases(
    BaseModel
):
    case_id: str = Field(alias="caseId")
    status: Union[
        "SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiryCasesStatusPostPurchaseCaseStatus",
        "SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiryCasesStatusPostPurchaseCaseClosed",
        "SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiryCasesStatusPostPurchaseCaseOpen",
    ] = Field(discriminator="typename__")
    initiator: PostPurchaseActorRole
    reason: "SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiryCasesReason"


class SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiryCasesStatusPostPurchaseCaseStatus(
    BaseModel
):
    typename__: Literal["PostPurchaseCaseOnHold", "PostPurchaseCaseStatus"] = Field(
        alias="__typename"
    )


class SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiryCasesStatusPostPurchaseCaseClosed(
    BaseModel
):
    typename__: Literal["PostPurchaseCaseClosed"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiryCasesStatusPostPurchaseCaseOpen(
    BaseModel
):
    typename__: Literal["PostPurchaseCaseOpen"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiryCasesReason(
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


class SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiryRefunds(
    BaseModel
):
    refund_id: str = Field(alias="refundId")


SubmitOrderInquiryReferral.model_rebuild()
SubmitOrderInquiryReferralSubmitOrderInquiryReferralOrderInquiryActionNotPermittedError.model_rebuild()
SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralInputValidationError.model_rebuild()
SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccess.model_rebuild()
SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryOrderInquiry.model_rebuild()
SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryOrderInquiryProvidedInformation.model_rebuild()
SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryOrderInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTracking.model_rebuild()
SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryOrderInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmation.model_rebuild()
SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiry.model_rebuild()
SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiryProvidedInformation.model_rebuild()
SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTracking.model_rebuild()
SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmation.model_rebuild()
SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiryLineItems.model_rebuild()
SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquirySellerAvailableActions.model_rebuild()
SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsRespondByAction.model_rebuild()
SubmitOrderInquiryReferralSubmitOrderInquiryReferralSubmitOrderInquiryReferralSuccessOrderInquiryItemNotReceivedInquiryCases.model_rebuild()
