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


class OrderInquiry(BaseModel):
    order_inquiry: Optional[
        Annotated[
            Union[
                "OrderInquiryOrderInquiryOrderInquiryNotFoundError",
                "OrderInquiryOrderInquiryOrderInquirySuccess",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="orderInquiry")


class OrderInquiryOrderInquiryOrderInquiryNotFoundError(BaseModel):
    typename__: Literal["OrderInquiryNotFoundError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    inquiry_id: str = Field(alias="inquiryId")


class OrderInquiryOrderInquiryOrderInquirySuccess(BaseModel):
    typename__: Literal["OrderInquirySuccess"] = Field(alias="__typename")
    order_inquiry: Optional[
        Annotated[
            Union[
                "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryOrderInquiry",
                "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiry",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="orderInquiry")


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryOrderInquiry(BaseModel):
    typename__: Literal["OrderInquiry"] = Field(alias="__typename")
    closed_at: Optional[str] = Field(alias="closedAt")
    created_at: str = Field(alias="createdAt")
    initiator: PostPurchaseActorRole
    inquiry_id: str = Field(alias="inquiryId")
    responder: PostPurchaseActorRole
    status: "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryOrderInquiryStatus"
    provided_information: list[
        "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryOrderInquiryProvidedInformation"
    ] = Field(alias="providedInformation")
    requested_information: Optional[
        list[
            "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryOrderInquiryRequestedInformation"
        ]
    ] = Field(alias="requestedInformation")


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryOrderInquiryStatus(
    BaseModel
):
    typename__: Literal[
        "OrderInquiryClosed", "OrderInquiryOpen", "OrderInquiryStatus"
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryOrderInquiryProvidedInformation(
    BaseModel
):
    submitted_at: str = Field(alias="submittedAt")
    submitted_information: list[
        Annotated[
            Union[
                "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryOrderInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTracking",
                "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryOrderInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmation",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="submittedInformation")
    submitter: PostPurchaseActorRole


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryOrderInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTracking(
    BaseModel
):
    typename__: Literal["OrderInquiryShipmentTracking"] = Field(alias="__typename")
    shipping_carrier: "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryOrderInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTrackingShippingCarrier" = Field(
        alias="shippingCarrier"
    )
    tracking_number: str = Field(alias="trackingNumber")


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryOrderInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTrackingShippingCarrier(
    BaseModel
):
    carrier_code: str = Field(alias="carrierCode")
    unsupported_carrier_name: Optional[str] = Field(alias="unsupportedCarrierName")


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryOrderInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmation(
    BaseModel
):
    typename__: Literal["OrderInquirySignatureConfirmation"] = Field(alias="__typename")
    signature_confirmation_proof: "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryOrderInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmationSignatureConfirmationProof" = Field(
        alias="signatureConfirmationProof"
    )
    tracking_number: str = Field(alias="trackingNumber")


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryOrderInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmationSignatureConfirmationProof(
    BaseModel
):
    document_id: str = Field(alias="documentId")
    document_name: str = Field(alias="documentName")
    filename_extension: FilenameExtension = Field(alias="filenameExtension")
    uploaded_at: str = Field(alias="uploadedAt")


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryOrderInquiryRequestedInformation(
    BaseModel
):
    typename__: Literal[
        "OrderInquiryInformationRequested",
        "ShipmentTrackingInformationRequested",
        "SignatureConfirmationRequested",
    ] = Field(alias="__typename")
    requested_at: str = Field(alias="requestedAt")
    requester: PostPurchaseActorRole


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiry(
    BaseModel
):
    typename__: Literal["ItemNotReceivedInquiry"] = Field(alias="__typename")
    closed_at: Optional[str] = Field(alias="closedAt")
    created_at: str = Field(alias="createdAt")
    initiator: PostPurchaseActorRole
    inquiry_id: str = Field(alias="inquiryId")
    responder: PostPurchaseActorRole
    status: "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryStatus"
    provided_information: list[
        "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryProvidedInformation"
    ] = Field(alias="providedInformation")
    requested_information: Optional[
        list[
            "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryRequestedInformation"
        ]
    ] = Field(alias="requestedInformation")
    inquiry_id: str = Field(alias="inquiryId")
    status: Union[
        "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryStatusOrderInquiryStatus",
        "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryStatusOrderInquiryClosed",
        "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryStatusOrderInquiryOpen",
    ] = Field(discriminator="typename__")
    created_at: str = Field(alias="createdAt")
    closed_at: Optional[str] = Field(alias="closedAt")
    initiator: PostPurchaseActorRole
    responder: PostPurchaseActorRole
    inquirers: list[PostPurchaseActorRole]
    line_items: list[
        "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryLineItems"
    ] = Field(alias="lineItems")
    seller_available_actions: Optional[
        "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquirySellerAvailableActions"
    ] = Field(alias="sellerAvailableActions")
    requested_information: Optional[
        list[
            Annotated[
                Union[
                    "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryRequestedInformationOrderInquiryInformationRequested",
                    "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryRequestedInformationShipmentTrackingInformationRequested",
                    "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryRequestedInformationSignatureConfirmationRequested",
                ],
                Field(discriminator="typename__"),
            ]
        ]
    ] = Field(alias="requestedInformation")
    provided_information: list[
        "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryProvidedInformation"
    ] = Field(alias="providedInformation")
    cases: Optional[
        list[
            "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryCases"
        ]
    ]


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryStatus(
    BaseModel
):
    typename__: Literal[
        "OrderInquiryClosed", "OrderInquiryOpen", "OrderInquiryStatus"
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryProvidedInformation(
    BaseModel
):
    submitted_at: str = Field(alias="submittedAt")
    submitted_information: list[
        Annotated[
            Union[
                "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTracking",
                "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmation",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="submittedInformation")
    submitter: PostPurchaseActorRole


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTracking(
    BaseModel
):
    typename__: Literal["OrderInquiryShipmentTracking"] = Field(alias="__typename")
    shipping_carrier: "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTrackingShippingCarrier" = Field(
        alias="shippingCarrier"
    )
    tracking_number: str = Field(alias="trackingNumber")


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTrackingShippingCarrier(
    BaseModel
):
    carrier_code: str = Field(alias="carrierCode")
    unsupported_carrier_name: Optional[str] = Field(alias="unsupportedCarrierName")


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmation(
    BaseModel
):
    typename__: Literal["OrderInquirySignatureConfirmation"] = Field(alias="__typename")
    signature_confirmation_proof: "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmationSignatureConfirmationProof" = Field(
        alias="signatureConfirmationProof"
    )
    tracking_number: str = Field(alias="trackingNumber")


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmationSignatureConfirmationProof(
    BaseModel
):
    document_id: str = Field(alias="documentId")
    document_name: str = Field(alias="documentName")
    filename_extension: FilenameExtension = Field(alias="filenameExtension")
    uploaded_at: str = Field(alias="uploadedAt")


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryRequestedInformation(
    BaseModel
):
    typename__: Literal[
        "OrderInquiryInformationRequested",
        "ShipmentTrackingInformationRequested",
        "SignatureConfirmationRequested",
    ] = Field(alias="__typename")
    requested_at: str = Field(alias="requestedAt")
    requester: PostPurchaseActorRole


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryStatusOrderInquiryStatus(
    BaseModel
):
    typename__: Literal["OrderInquiryStatus"] = Field(alias="__typename")


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryStatusOrderInquiryClosed(
    BaseModel
):
    typename__: Literal["OrderInquiryClosed"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryStatusOrderInquiryOpen(
    BaseModel
):
    typename__: Literal["OrderInquiryOpen"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryLineItems(
    BaseModel
):
    inquiry_line_item_id: str = Field(alias="inquiryLineItemId")
    quantity: Optional[int]
    order_line_item: "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryLineItemsOrderLineItem" = Field(
        alias="orderLineItem"
    )


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryLineItemsOrderLineItem(
    BaseModel
):
    order_line_item_id: str = Field(alias="orderLineItemId")


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquirySellerAvailableActions(
    BaseModel
):
    respond_by_action: Optional[
        "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsRespondByAction"
    ] = Field(alias="respondByAction")
    secondary_actions: Optional[
        list[
            Annotated[
                Union[
                    "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsSecondaryActionsOrderInquiryAction",
                    "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsSecondaryActionsOrderInquiryReferralAction",
                    "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsSecondaryActionsOrderInquiryRefundAction",
                ],
                Field(discriminator="typename__"),
            ]
        ]
    ] = Field(alias="secondaryActions")


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsRespondByAction(
    BaseModel
):
    respond_action: "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsRespondByActionRespondAction" = Field(
        alias="respondAction"
    )
    response_due_at: str = Field(alias="responseDueAt")


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsRespondByActionRespondAction(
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


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsSecondaryActionsOrderInquiryAction(
    BaseModel
):
    typename__: Literal[
        "OrderInquiryAction", "OrderInquiryCloseAction", "OrderInquiryProvideInfoAction"
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsSecondaryActionsOrderInquiryReferralAction(
    BaseModel
):
    typename__: Literal["OrderInquiryReferralAction"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")
    referral_reasons: list[
        Annotated[
            Union[
                "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsSecondaryActionsOrderInquiryReferralActionReferralReasonsBuyerConfirmedDelivery",
                "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsSecondaryActionsOrderInquiryReferralActionReferralReasonsConfirmedDelivery",
                "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsSecondaryActionsOrderInquiryReferralActionReferralReasonsHeldAtCustoms",
                "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsSecondaryActionsOrderInquiryReferralActionReferralReasonsOtherReferral",
                "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsSecondaryActionsOrderInquiryReferralActionReferralReasonsRefundNotReceived",
                "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsSecondaryActionsOrderInquiryReferralActionReferralReasonsRefundedBuyer",
                "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsSecondaryActionsOrderInquiryReferralActionReferralReasonsReplacementSent",
                "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsSecondaryActionsOrderInquiryReferralActionReferralReasonsSellerConfirmedShipment",
                "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsSecondaryActionsOrderInquiryReferralActionReferralReasonsUnableToReachAgreement",
                "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsSecondaryActionsOrderInquiryReferralActionReferralReasonsUnresponsiveTradingPartner",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="referralReasons")


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsSecondaryActionsOrderInquiryReferralActionReferralReasonsBuyerConfirmedDelivery(
    BaseModel
):
    typename__: Literal["BuyerConfirmedDelivery"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsSecondaryActionsOrderInquiryReferralActionReferralReasonsConfirmedDelivery(
    BaseModel
):
    typename__: Literal["ConfirmedDelivery"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsSecondaryActionsOrderInquiryReferralActionReferralReasonsHeldAtCustoms(
    BaseModel
):
    typename__: Literal["HeldAtCustoms"] = Field(alias="__typename")


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsSecondaryActionsOrderInquiryReferralActionReferralReasonsOtherReferral(
    BaseModel
):
    typename__: Literal["OtherReferral"] = Field(alias="__typename")


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsSecondaryActionsOrderInquiryReferralActionReferralReasonsRefundNotReceived(
    BaseModel
):
    typename__: Literal["RefundNotReceived"] = Field(alias="__typename")


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsSecondaryActionsOrderInquiryReferralActionReferralReasonsRefundedBuyer(
    BaseModel
):
    typename__: Literal["RefundedBuyer"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsSecondaryActionsOrderInquiryReferralActionReferralReasonsReplacementSent(
    BaseModel
):
    typename__: Literal["ReplacementSent"] = Field(alias="__typename")


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsSecondaryActionsOrderInquiryReferralActionReferralReasonsSellerConfirmedShipment(
    BaseModel
):
    typename__: Literal["SellerConfirmedShipment"] = Field(alias="__typename")


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsSecondaryActionsOrderInquiryReferralActionReferralReasonsUnableToReachAgreement(
    BaseModel
):
    typename__: Literal["UnableToReachAgreement"] = Field(alias="__typename")


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsSecondaryActionsOrderInquiryReferralActionReferralReasonsUnresponsiveTradingPartner(
    BaseModel
):
    typename__: Literal["UnresponsiveTradingPartner"] = Field(alias="__typename")


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsSecondaryActionsOrderInquiryRefundAction(
    BaseModel
):
    typename__: Literal["OrderInquiryRefundAction"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")
    code: str
    display_text: str = Field(alias="displayText")


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryRequestedInformationOrderInquiryInformationRequested(
    BaseModel
):
    typename__: Literal["OrderInquiryInformationRequested"] = Field(alias="__typename")


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryRequestedInformationShipmentTrackingInformationRequested(
    BaseModel
):
    typename__: Literal["ShipmentTrackingInformationRequested"] = Field(
        alias="__typename"
    )
    requester: PostPurchaseActorRole
    requested_at: str = Field(alias="requestedAt")


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryRequestedInformationSignatureConfirmationRequested(
    BaseModel
):
    typename__: Literal["SignatureConfirmationRequested"] = Field(alias="__typename")
    requester: PostPurchaseActorRole
    requested_at: str = Field(alias="requestedAt")


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryCases(
    BaseModel
):
    case_id: str = Field(alias="caseId")
    status: Union[
        "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryCasesStatusPostPurchaseCaseStatus",
        "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryCasesStatusPostPurchaseCaseClosed",
        "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryCasesStatusPostPurchaseCaseOpen",
    ] = Field(discriminator="typename__")
    initiator: PostPurchaseActorRole
    reason: "OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryCasesReason"


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryCasesStatusPostPurchaseCaseStatus(
    BaseModel
):
    typename__: Literal["PostPurchaseCaseOnHold", "PostPurchaseCaseStatus"] = Field(
        alias="__typename"
    )


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryCasesStatusPostPurchaseCaseClosed(
    BaseModel
):
    typename__: Literal["PostPurchaseCaseClosed"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryCasesStatusPostPurchaseCaseOpen(
    BaseModel
):
    typename__: Literal["PostPurchaseCaseOpen"] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryCasesReason(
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


OrderInquiry.model_rebuild()
OrderInquiryOrderInquiryOrderInquirySuccess.model_rebuild()
OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryOrderInquiry.model_rebuild()
OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryOrderInquiryProvidedInformation.model_rebuild()
OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryOrderInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTracking.model_rebuild()
OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryOrderInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmation.model_rebuild()
OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiry.model_rebuild()
OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryProvidedInformation.model_rebuild()
OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTracking.model_rebuild()
OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmation.model_rebuild()
OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryLineItems.model_rebuild()
OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquirySellerAvailableActions.model_rebuild()
OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsRespondByAction.model_rebuild()
OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquirySellerAvailableActionsSecondaryActionsOrderInquiryReferralAction.model_rebuild()
OrderInquiryOrderInquiryOrderInquirySuccessOrderInquiryItemNotReceivedInquiryCases.model_rebuild()
