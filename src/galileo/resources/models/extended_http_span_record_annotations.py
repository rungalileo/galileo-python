from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.extended_http_span_record_annotations_additional_property import (
        ExtendedHttpSpanRecordAnnotationsAdditionalProperty,
    )


T = TypeVar("T", bound="ExtendedHttpSpanRecordAnnotations")


@_attrs_define
class ExtendedHttpSpanRecordAnnotations:
    """Annotations keyed by template ID and annotator ID."""

    additional_properties: dict[str, "ExtendedHttpSpanRecordAnnotationsAdditionalProperty"] = _attrs_field(
        init=False, factory=dict
    )

    def to_dict(self) -> dict[str, Any]:
        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.extended_http_span_record_annotations_additional_property import (
            ExtendedHttpSpanRecordAnnotationsAdditionalProperty,
        )

        d = dict(src_dict)
        extended_http_span_record_annotations = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = ExtendedHttpSpanRecordAnnotationsAdditionalProperty.from_dict(prop_dict)

            additional_properties[prop_name] = additional_property

        extended_http_span_record_annotations.additional_properties = additional_properties
        return extended_http_span_record_annotations

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> "ExtendedHttpSpanRecordAnnotationsAdditionalProperty":
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: "ExtendedHttpSpanRecordAnnotationsAdditionalProperty") -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
