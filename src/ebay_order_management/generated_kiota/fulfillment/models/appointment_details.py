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

from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .appointment_status_enum import AppointmentStatusEnum
    from .appointment_type_enum import AppointmentTypeEnum
    from .appointment_window_enum import AppointmentWindowEnum

@dataclass
class AppointmentDetails(AdditionalDataHolder, Parsable):
    """
    This type contains information used by the installation provider concerning appointment details selected by the buyer.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The date and time the appointment ends, formatted as an <a href="https://www.iso.org/iso-8601-date-and-time-format.html " title="https://www.iso.org " target="_blank">ISO&nbsp;8601</a> string, which is based on the 24-hour Coordinated Universal Time (UTC) clock. Required for tire installation. <br><br><strong>Format:</strong> <code>[YYYY]-[MM]-[DD]T[hh]:[mm]:[ss].[sss]Z</code> <br><strong>Example:</strong> <code>2022-10-28T00:00:00.000Z</code>
    appointment_end_time: Optional[datetime.datetime] = None
    # The date and time the appointment begins, formatted as an <a href="https://www.iso.org/iso-8601-date-and-time-format.html " title="https://www.iso.org " target="_blank">ISO&nbsp;8601</a> string, which is based on the 24-hour Coordinated Universal Time (UTC) clock.  <br><br><strong>Format:</strong> <code>[YYYY]-[MM]-[DD]T[hh]:[mm]:[ss].[sss]Z</code> <br><strong>Example:</strong> <code>2022-10-28T00:10:00.000Z</code>
    appointment_start_time: Optional[datetime.datetime] = None
    # The status of the appointment.
    appointment_status: Optional[AppointmentStatusEnum] = None
    # The type of appointment. <code>MACRO</code> appointments only have a start time (not bounded with end time). <code>TIME_SLOT</code> appointments have a period (both start time and end time). Required for tire installation.
    appointment_type: Optional[AppointmentTypeEnum] = None
    # Appointment window for <code>MACRO</code> appointments.
    appointment_window: Optional[AppointmentWindowEnum] = None
    # Service provider date of the appointment (no time stamp). Returned only for <code>MACRO</code> appointment types.
    service_provider_appointment_date: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> AppointmentDetails:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: AppointmentDetails
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return AppointmentDetails()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .appointment_status_enum import AppointmentStatusEnum
        from .appointment_type_enum import AppointmentTypeEnum
        from .appointment_window_enum import AppointmentWindowEnum

        from .appointment_status_enum import AppointmentStatusEnum
        from .appointment_type_enum import AppointmentTypeEnum
        from .appointment_window_enum import AppointmentWindowEnum

        fields: dict[str, Callable[[Any], None]] = {
            "appointmentEndTime": lambda n : setattr(self, 'appointment_end_time', n.get_datetime_value()),
            "appointmentStartTime": lambda n : setattr(self, 'appointment_start_time', n.get_datetime_value()),
            "appointmentStatus": lambda n : setattr(self, 'appointment_status', n.get_enum_value(AppointmentStatusEnum)),
            "appointmentType": lambda n : setattr(self, 'appointment_type', n.get_enum_value(AppointmentTypeEnum)),
            "appointmentWindow": lambda n : setattr(self, 'appointment_window', n.get_enum_value(AppointmentWindowEnum)),
            "serviceProviderAppointmentDate": lambda n : setattr(self, 'service_provider_appointment_date', n.get_str_value()),
        }
        return fields
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        writer.write_datetime_value("appointmentEndTime", self.appointment_end_time)
        writer.write_datetime_value("appointmentStartTime", self.appointment_start_time)
        writer.write_enum_value("appointmentStatus", self.appointment_status)
        writer.write_enum_value("appointmentType", self.appointment_type)
        writer.write_enum_value("appointmentWindow", self.appointment_window)
        writer.write_str_value("serviceProviderAppointmentDate", self.service_provider_appointment_date)
        writer.write_additional_data_value(self.additional_data)
    

