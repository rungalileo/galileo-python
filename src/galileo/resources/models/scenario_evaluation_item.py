from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.scenario_pass_threshold import ScenarioPassThreshold
from ..types import UNSET, Unset

T = TypeVar("T", bound="ScenarioEvaluationItem")


@_attrs_define
class ScenarioEvaluationItem:
    """One evaluator that grades each session, and the share of sessions it must pass for the run to pass.

    A session passes when it passes every item. A run passes when every item reaches its `bar_percent`.

    Attributes
    ----------
            id (str):
            evaluator_id (str):
            pass_threshold (Union[Unset, ScenarioPassThreshold]):
            bar_percent (Union[Unset, float]):  Default: 95.0.
    """

    id: str
    evaluator_id: str
    pass_threshold: Unset | ScenarioPassThreshold = UNSET
    bar_percent: Unset | float = 95.0
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        evaluator_id = self.evaluator_id

        pass_threshold: Unset | str = UNSET
        if not isinstance(self.pass_threshold, Unset):
            pass_threshold = self.pass_threshold.value

        bar_percent = self.bar_percent

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({"id": id, "evaluator_id": evaluator_id})
        if pass_threshold is not UNSET:
            field_dict["pass_threshold"] = pass_threshold
        if bar_percent is not UNSET:
            field_dict["bar_percent"] = bar_percent

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        evaluator_id = d.pop("evaluator_id")

        _pass_threshold = d.pop("pass_threshold", UNSET)
        pass_threshold: Unset | ScenarioPassThreshold
        pass_threshold = UNSET if isinstance(_pass_threshold, Unset) else ScenarioPassThreshold(_pass_threshold)

        bar_percent = d.pop("bar_percent", UNSET)

        scenario_evaluation_item = cls(
            id=id, evaluator_id=evaluator_id, pass_threshold=pass_threshold, bar_percent=bar_percent
        )

        scenario_evaluation_item.additional_properties = d
        return scenario_evaluation_item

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
