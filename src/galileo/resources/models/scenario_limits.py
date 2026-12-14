from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="ScenarioLimits")


@_attrs_define
class ScenarioLimits:
    """Bounds on each simulated session.

    Attributes
    ----------
        max_turns (int):
    """

    max_turns: int

    def to_dict(self) -> dict[str, Any]:
        max_turns = self.max_turns

        field_dict: dict[str, Any] = {}

        field_dict.update({"max_turns": max_turns})

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        max_turns = d.pop("max_turns")

        return cls(max_turns=max_turns)
