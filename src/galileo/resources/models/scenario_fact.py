from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.scenario_fact_type import ScenarioFactType
from ..types import UNSET, Unset

T = TypeVar("T", bound="ScenarioFact")


@_attrs_define
class ScenarioFact:
    """A template for one fact that the briefs hold. A fact has a fixed value, or optional restrictions.

    Attributes
    ----------
        id (str):
        key (str):
        type_ (ScenarioFactType):
        value (Union[None, Unset, bool, float, int, str]):
        min_ (Union[None, Unset, float]):
        max_ (Union[None, Unset, float]):
        allowed_values (Union[None, Unset, list[str]]):
    """

    id: str
    key: str
    type_: ScenarioFactType
    value: None | Unset | bool | float | int | str = UNSET
    min_: None | Unset | float = UNSET
    max_: None | Unset | float = UNSET
    allowed_values: None | Unset | list[str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        key = self.key

        type_ = self.type_.value

        value: None | Unset | bool | float | int | str
        value = UNSET if isinstance(self.value, Unset) else self.value

        min_: None | Unset | float
        min_ = UNSET if isinstance(self.min_, Unset) else self.min_

        max_: None | Unset | float
        max_ = UNSET if isinstance(self.max_, Unset) else self.max_

        allowed_values: None | Unset | list[str]
        if isinstance(self.allowed_values, Unset):
            allowed_values = UNSET
        elif isinstance(self.allowed_values, list):
            allowed_values = self.allowed_values

        else:
            allowed_values = self.allowed_values

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({"id": id, "key": key, "type": type_})
        if value is not UNSET:
            field_dict["value"] = value
        if min_ is not UNSET:
            field_dict["min"] = min_
        if max_ is not UNSET:
            field_dict["max"] = max_
        if allowed_values is not UNSET:
            field_dict["allowed_values"] = allowed_values

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        key = d.pop("key")

        type_ = ScenarioFactType(d.pop("type"))

        def _parse_value(data: object) -> None | Unset | bool | float | int | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | bool | float | int | str, data)

        value = _parse_value(d.pop("value", UNSET))

        def _parse_min_(data: object) -> None | Unset | float:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | float, data)

        min_ = _parse_min_(d.pop("min", UNSET))

        def _parse_max_(data: object) -> None | Unset | float:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | float, data)

        max_ = _parse_max_(d.pop("max", UNSET))

        def _parse_allowed_values(data: object) -> None | Unset | list[str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                return cast(list[str], data)

            except:  # noqa: E722
                pass
            return cast(None | Unset | list[str], data)

        allowed_values = _parse_allowed_values(d.pop("allowed_values", UNSET))

        scenario_fact = cls(
            id=id, key=key, type_=type_, value=value, min_=min_, max_=max_, allowed_values=allowed_values
        )

        scenario_fact.additional_properties = d
        return scenario_fact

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
