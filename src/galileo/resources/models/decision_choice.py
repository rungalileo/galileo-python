from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="DecisionChoice")


@_attrs_define
class DecisionChoice:
    """Extra fields are forbidden so a score level never validates as a choice.

    Attributes
    ----------
        label (str):
        description (Union[None, Unset, str]):
    """

    label: str
    description: None | Unset | str = UNSET

    def to_dict(self) -> dict[str, Any]:
        label = self.label

        description: None | Unset | str
        description = UNSET if isinstance(self.description, Unset) else self.description

        field_dict: dict[str, Any] = {}

        field_dict.update({"label": label})
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        label = d.pop("label")

        def _parse_description(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        description = _parse_description(d.pop("description", UNSET))

        return cls(label=label, description=description)
