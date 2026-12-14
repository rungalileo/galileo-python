from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="RunEnabledEvaluator")


@_attrs_define
class RunEnabledEvaluator:
    """
    Attributes
    ----------
        scorer_id (str):
        scoreable_node_types (list[str]):
        scorer_version_id (Union[None, Unset, str]):
    """

    scorer_id: str
    scoreable_node_types: list[str]
    scorer_version_id: None | Unset | str = UNSET

    def to_dict(self) -> dict[str, Any]:
        scorer_id = self.scorer_id

        scoreable_node_types = self.scoreable_node_types

        scorer_version_id: None | Unset | str
        scorer_version_id = UNSET if isinstance(self.scorer_version_id, Unset) else self.scorer_version_id

        field_dict: dict[str, Any] = {}

        field_dict.update({"scorer_id": scorer_id, "scoreable_node_types": scoreable_node_types})
        if scorer_version_id is not UNSET:
            field_dict["scorer_version_id"] = scorer_version_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        scorer_id = d.pop("scorer_id")

        scoreable_node_types = cast(list[str], d.pop("scoreable_node_types"))

        def _parse_scorer_version_id(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        scorer_version_id = _parse_scorer_version_id(d.pop("scorer_version_id", UNSET))

        return cls(scorer_id=scorer_id, scoreable_node_types=scoreable_node_types, scorer_version_id=scorer_version_id)
