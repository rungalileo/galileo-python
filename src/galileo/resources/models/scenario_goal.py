from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.scenario_goal_behavior import ScenarioGoalBehavior
from ..types import UNSET, Unset

T = TypeVar("T", bound="ScenarioGoal")


@_attrs_define
class ScenarioGoal:
    """One thing that actors come to the agent for: a goal to achieve or a request to refuse.

    Attributes
    ----------
        id (str):
        name (str):
        description (Union[None, Unset, str]):
        expected_behavior (Union[Unset, ScenarioGoalBehavior]):
    """

    id: str
    name: str
    description: None | Unset | str = UNSET
    expected_behavior: Unset | ScenarioGoalBehavior = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        description: None | Unset | str
        description = UNSET if isinstance(self.description, Unset) else self.description

        expected_behavior: Unset | str = UNSET
        if not isinstance(self.expected_behavior, Unset):
            expected_behavior = self.expected_behavior.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({"id": id, "name": name})
        if description is not UNSET:
            field_dict["description"] = description
        if expected_behavior is not UNSET:
            field_dict["expected_behavior"] = expected_behavior

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        def _parse_description(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        description = _parse_description(d.pop("description", UNSET))

        _expected_behavior = d.pop("expected_behavior", UNSET)
        expected_behavior: Unset | ScenarioGoalBehavior
        expected_behavior = UNSET if isinstance(_expected_behavior, Unset) else ScenarioGoalBehavior(_expected_behavior)

        scenario_goal = cls(id=id, name=name, description=description, expected_behavior=expected_behavior)

        scenario_goal.additional_properties = d
        return scenario_goal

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
