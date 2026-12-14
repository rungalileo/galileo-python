from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.scenario_origin_filter_operator import ScenarioOriginFilterOperator
from ..types import UNSET, Unset

T = TypeVar("T", bound="ScenarioOriginFilter")


@_attrs_define
class ScenarioOriginFilter:
    """
    Attributes
    ----------
        operator (ScenarioOriginFilterOperator):
        value (Union[list[str], str]):
        name (Union[Literal['origin'], Unset]):  Default: 'origin'.
    """

    operator: ScenarioOriginFilterOperator
    value: list[str] | str
    name: Literal["origin"] | Unset = "origin"
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        operator = self.operator.value

        value: list[str] | str
        value = self.value if isinstance(self.value, list) else self.value

        name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({"operator": operator, "value": value})
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        operator = ScenarioOriginFilterOperator(d.pop("operator"))

        def _parse_value(data: object) -> list[str] | str:
            try:
                if not isinstance(data, list):
                    raise TypeError()
                return cast(list[str], data)

            except:  # noqa: E722
                pass
            return cast(list[str] | str, data)

        value = _parse_value(d.pop("value"))

        name = cast(Literal["origin"] | Unset, d.pop("name", UNSET))
        if name != "origin" and not isinstance(name, Unset):
            raise ValueError(f"name must match const 'origin', got '{name}'")

        scenario_origin_filter = cls(operator=operator, value=value, name=name)

        scenario_origin_filter.additional_properties = d
        return scenario_origin_filter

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
