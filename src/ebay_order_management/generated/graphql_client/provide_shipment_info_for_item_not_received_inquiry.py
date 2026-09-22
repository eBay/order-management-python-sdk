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


class ProvideShipmentInfoForItemNotReceivedInquiry(BaseModel):
    provide_shipment_info_for_item_not_received_inquiry: Union[
        "ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryOrderInquiryActionNotPermittedError",
        "ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryOrderInquiryNotFoundError",
        "ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForInquiryInputValidationError",
        "ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccess",
    ] = Field(
        alias="provideShipmentInfoForItemNotReceivedInquiry", discriminator="typename__"
    )


class ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryOrderInquiryActionNotPermittedError(
    BaseModel
):
    typename__: Literal["OrderInquiryActionNotPermittedError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    available_actions: Optional[
        list[
            "ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryOrderInquiryActionNotPermittedErrorAvailableActions"
        ]
    ] = Field(alias="availableActions")


class ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryOrderInquiryActionNotPermittedErrorAvailableActions(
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


class ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryOrderInquiryNotFoundError(
    BaseModel
):
    typename__: Literal["OrderInquiryNotFoundError"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    inquiry_id: str = Field(alias="inquiryId")


class ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForInquiryInputValidationError(
    BaseModel
):
    typename__: Literal["ProvideShipmentInfoForInquiryInputValidationError"] = Field(
        alias="__typename"
    )
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    violations: list[
        "ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForInquiryInputValidationErrorViolations"
    ]


class ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForInquiryInputValidationErrorViolations(
    BaseModel
):
    typename__: Literal[
        "OrderInquiryShippingCarrierNameViolation",
        "OrderInquiryTrackingNumberFieldViolation",
        "ProvideShipmentInfoForInquiryInputViolation",
    ] = Field(alias="__typename")
    code: str
    display_message: str = Field(alias="displayMessage")


class ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccess(
    BaseModel
):
    typename__: Literal["ProvideShipmentInfoForItemNotReceivedInquirySuccess"] = Field(
        alias="__typename"
    )
    order_inquiry: Union[
        "ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccessOrderInquiryOrderInquiry",
        "ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccessOrderInquiryItemNotReceivedInquiry",
    ] = Field(alias="orderInquiry", discriminator="typename__")


class ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccessOrderInquiryOrderInquiry(
    BaseModel
):
    typename__: Literal["OrderInquiry"] = Field(alias="__typename")
    closed_at: Optional[str] = Field(alias="closedAt")
    created_at: str = Field(alias="createdAt")
    initiator: PostPurchaseActorRole
    inquirers: list[PostPurchaseActorRole]
    inquiry_id: str = Field(alias="inquiryId")
    provided_information: list[
        "ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccessOrderInquiryOrderInquiryProvidedInformation"
    ] = Field(alias="providedInformation")
    requested_information: Optional[
        list[
            "ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccessOrderInquiryOrderInquiryRequestedInformation"
        ]
    ] = Field(alias="requestedInformation")
    responder: PostPurchaseActorRole
    status: "ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccessOrderInquiryOrderInquiryStatus"


class ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccessOrderInquiryOrderInquiryProvidedInformation(
    BaseModel
):
    submitted_at: str = Field(alias="submittedAt")
    submitted_information: list[
        Annotated[
            Union[
                "ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccessOrderInquiryOrderInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTracking",
                "ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccessOrderInquiryOrderInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmation",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="submittedInformation")
    submitter: PostPurchaseActorRole


class ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccessOrderInquiryOrderInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTracking(
    BaseModel
):
    typename__: Literal["OrderInquiryShipmentTracking"] = Field(alias="__typename")
    shipping_carrier: "ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccessOrderInquiryOrderInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTrackingShippingCarrier" = Field(
        alias="shippingCarrier"
    )
    tracking_number: str = Field(alias="trackingNumber")


class ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccessOrderInquiryOrderInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTrackingShippingCarrier(
    BaseModel
):
    carrier_code: str = Field(alias="carrierCode")
    unsupported_carrier_name: Optional[str] = Field(alias="unsupportedCarrierName")


class ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccessOrderInquiryOrderInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmation(
    BaseModel
):
    typename__: Literal["OrderInquirySignatureConfirmation"] = Field(alias="__typename")
    signature_confirmation_proof: "ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccessOrderInquiryOrderInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmationSignatureConfirmationProof" = Field(
        alias="signatureConfirmationProof"
    )
    tracking_number: str = Field(alias="trackingNumber")


class ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccessOrderInquiryOrderInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmationSignatureConfirmationProof(
    BaseModel
):
    document_id: str = Field(alias="documentId")
    document_name: str = Field(alias="documentName")
    filename_extension: FilenameExtension = Field(alias="filenameExtension")
    uploaded_at: str = Field(alias="uploadedAt")


class ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccessOrderInquiryOrderInquiryRequestedInformation(
    BaseModel
):
    typename__: Literal[
        "OrderInquiryInformationRequested",
        "ShipmentTrackingInformationRequested",
        "SignatureConfirmationRequested",
    ] = Field(alias="__typename")
    requested_at: str = Field(alias="requestedAt")
    requester: PostPurchaseActorRole


class ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccessOrderInquiryOrderInquiryStatus(
    BaseModel
):
    typename__: Literal[
        "OrderInquiryClosed", "OrderInquiryOpen", "OrderInquiryStatus"
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


class ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccessOrderInquiryItemNotReceivedInquiry(
    BaseModel
):
    typename__: Literal["ItemNotReceivedInquiry"] = Field(alias="__typename")
    closed_at: Optional[str] = Field(alias="closedAt")
    created_at: str = Field(alias="createdAt")
    initiator: PostPurchaseActorRole
    inquirers: list[PostPurchaseActorRole]
    inquiry_id: str = Field(alias="inquiryId")
    provided_information: list[
        "ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccessOrderInquiryItemNotReceivedInquiryProvidedInformation"
    ] = Field(alias="providedInformation")
    requested_information: Optional[
        list[
            "ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccessOrderInquiryItemNotReceivedInquiryRequestedInformation"
        ]
    ] = Field(alias="requestedInformation")
    responder: PostPurchaseActorRole
    status: "ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccessOrderInquiryItemNotReceivedInquiryStatus"
    inquiry_id: str = Field(alias="inquiryId")
    provided_information: list[
        "ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccessOrderInquiryItemNotReceivedInquiryProvidedInformation"
    ] = Field(alias="providedInformation")


class ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccessOrderInquiryItemNotReceivedInquiryProvidedInformation(
    BaseModel
):
    submitted_at: str = Field(alias="submittedAt")
    submitted_information: list[
        Annotated[
            Union[
                "ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccessOrderInquiryItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTracking",
                "ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccessOrderInquiryItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmation",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="submittedInformation")
    submitter: PostPurchaseActorRole


class ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccessOrderInquiryItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTracking(
    BaseModel
):
    typename__: Literal["OrderInquiryShipmentTracking"] = Field(alias="__typename")
    shipping_carrier: "ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccessOrderInquiryItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTrackingShippingCarrier" = Field(
        alias="shippingCarrier"
    )
    tracking_number: str = Field(alias="trackingNumber")


class ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccessOrderInquiryItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTrackingShippingCarrier(
    BaseModel
):
    carrier_code: str = Field(alias="carrierCode")
    unsupported_carrier_name: Optional[str] = Field(alias="unsupportedCarrierName")


class ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccessOrderInquiryItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmation(
    BaseModel
):
    typename__: Literal["OrderInquirySignatureConfirmation"] = Field(alias="__typename")
    signature_confirmation_proof: "ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccessOrderInquiryItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmationSignatureConfirmationProof" = Field(
        alias="signatureConfirmationProof"
    )
    tracking_number: str = Field(alias="trackingNumber")


class ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccessOrderInquiryItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmationSignatureConfirmationProof(
    BaseModel
):
    document_id: str = Field(alias="documentId")
    document_name: str = Field(alias="documentName")
    filename_extension: FilenameExtension = Field(alias="filenameExtension")
    uploaded_at: str = Field(alias="uploadedAt")


class ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccessOrderInquiryItemNotReceivedInquiryRequestedInformation(
    BaseModel
):
    typename__: Literal[
        "OrderInquiryInformationRequested",
        "ShipmentTrackingInformationRequested",
        "SignatureConfirmationRequested",
    ] = Field(alias="__typename")
    requested_at: str = Field(alias="requestedAt")
    requester: PostPurchaseActorRole


class ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccessOrderInquiryItemNotReceivedInquiryStatus(
    BaseModel
):
    typename__: Literal[
        "OrderInquiryClosed", "OrderInquiryOpen", "OrderInquiryStatus"
    ] = Field(alias="__typename")
    code: str
    display_text: str = Field(alias="displayText")


ProvideShipmentInfoForItemNotReceivedInquiry.model_rebuild()
ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryOrderInquiryActionNotPermittedError.model_rebuild()
ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForInquiryInputValidationError.model_rebuild()
ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccess.model_rebuild()
ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccessOrderInquiryOrderInquiry.model_rebuild()
ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccessOrderInquiryOrderInquiryProvidedInformation.model_rebuild()
ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccessOrderInquiryOrderInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTracking.model_rebuild()
ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccessOrderInquiryOrderInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmation.model_rebuild()
ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccessOrderInquiryItemNotReceivedInquiry.model_rebuild()
ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccessOrderInquiryItemNotReceivedInquiryProvidedInformation.model_rebuild()
ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccessOrderInquiryItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquiryShipmentTracking.model_rebuild()
ProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquiryProvideShipmentInfoForItemNotReceivedInquirySuccessOrderInquiryItemNotReceivedInquiryProvidedInformationSubmittedInformationOrderInquirySignatureConfirmation.model_rebuild()
