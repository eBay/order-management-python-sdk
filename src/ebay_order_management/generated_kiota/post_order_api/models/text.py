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
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class Text(AdditionalDataHolder, Parsable):
    """
    This type is used by all containers that consist of text that is input by the buyer or seller.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This field displays the actual textual content in the language specified in the <b>language</b> field. This field is always used for containers using the <b>Text</b> type.
    content: Optional[str] = None
    # This two-letter code indicates the language used to display the content in the <b>content</b> field. The language will default to the language used on the eBay site if a specific language is not specified through the <b>Accept-Language</b> HTTP header. This field is always used for containers using the <b>Text</b> type.<br/><br/>The full list of language enumeration values are defined in the <a href="/devzone/post-order/types/LanguageEnum.html">LanguageEnum</a> type definition.
    language: Optional[str] = None
    # If language translation/localization is required, this field displays the actual textual content in the language specified in the <b>translatedFromLanguage</b> field. If language translation was not required, this field is not applicable. 
    translated_from_content: Optional[str] = None
    # If language translation/localization is required, this two-letter code indicates the language used to display the content in the <b>translatedFromContent</b> field. If language translation was not required, this field is not applicable. <br/><br/>The full list of language enumeration values are defined in the <a href="/devzone/post-order/types/LanguageEnum.html">LanguageEnum</a> type definition.
    translated_from_language: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Text:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Text
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Text()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "content": lambda n : setattr(self, 'content', n.get_str_value()),
            "language": lambda n : setattr(self, 'language', n.get_str_value()),
            "translatedFromContent": lambda n : setattr(self, 'translated_from_content', n.get_str_value()),
            "translatedFromLanguage": lambda n : setattr(self, 'translated_from_language', n.get_str_value()),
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
        writer.write_str_value("content", self.content)
        writer.write_str_value("language", self.language)
        writer.write_str_value("translatedFromContent", self.translated_from_content)
        writer.write_str_value("translatedFromLanguage", self.translated_from_language)
        writer.write_additional_data_value(self.additional_data)
    

