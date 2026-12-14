from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AnnotationTemplateUpdate")


@_attrs_define
class AnnotationTemplateUpdate:
    """
    Attributes
    ----------
        name (str):
        criteria (Union[None, str]):
        required (Union[None, Unset, bool]):
    """

    name: str
    criteria: None | str
    required: None | Unset | bool = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        criteria: None | str
        criteria = self.criteria

        required: None | Unset | bool
        required = UNSET if isinstance(self.required, Unset) else self.required

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({"name": name, "criteria": criteria})
        if required is not UNSET:
            field_dict["required"] = required

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        def _parse_criteria(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        criteria = _parse_criteria(d.pop("criteria"))

        def _parse_required(data: object) -> None | Unset | bool:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | bool, data)

        required = _parse_required(d.pop("required", UNSET))

        annotation_template_update = cls(name=name, criteria=criteria, required=required)

        annotation_template_update.additional_properties = d
        return annotation_template_update

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
