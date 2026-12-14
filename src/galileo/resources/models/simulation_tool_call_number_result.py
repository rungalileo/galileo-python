from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="SimulationToolCallNumberResult")


@_attrs_define
class SimulationToolCallNumberResult:
    """
    Attributes
    ----------
        return_type (Literal['number']):
        return_value (Union[float, int]):
    """

    return_type: Literal["number"]
    return_value: float | int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return_type = self.return_type

        return_value: float | int
        return_value = self.return_value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({"return_type": return_type, "return_value": return_value})

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        return_type = cast(Literal["number"], d.pop("return_type"))
        if return_type != "number":
            raise ValueError(f"return_type must match const 'number', got '{return_type}'")

        def _parse_return_value(data: object) -> float | int:
            return cast(float | int, data)

        return_value = _parse_return_value(d.pop("return_value"))

        simulation_tool_call_number_result = cls(return_type=return_type, return_value=return_value)

        simulation_tool_call_number_result.additional_properties = d
        return simulation_tool_call_number_result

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
