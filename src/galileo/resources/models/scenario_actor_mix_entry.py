from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ScenarioActorMixEntry")


@_attrs_define
class ScenarioActorMixEntry:
    """One actor template and its weight. Its share of the briefs is its weight over the sum of all weights.

    Attributes
    ----------
        id (str):
        actor_template_id (str):
        weight (int):
    """

    id: str
    actor_template_id: str
    weight: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        actor_template_id = self.actor_template_id

        weight = self.weight

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({"id": id, "actor_template_id": actor_template_id, "weight": weight})

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        actor_template_id = d.pop("actor_template_id")

        weight = d.pop("weight")

        scenario_actor_mix_entry = cls(id=id, actor_template_id=actor_template_id, weight=weight)

        scenario_actor_mix_entry.additional_properties = d
        return scenario_actor_mix_entry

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
