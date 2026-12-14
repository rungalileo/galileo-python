from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="ScenarioModelConfig")


@_attrs_define
class ScenarioModelConfig:
    """The model that plays the actors and the simulated tools.

    Attributes
    ----------
        integration_id (str):
        model (str):
    """

    integration_id: str
    model: str

    def to_dict(self) -> dict[str, Any]:
        integration_id = self.integration_id

        model = self.model

        field_dict: dict[str, Any] = {}

        field_dict.update({"integration_id": integration_id, "model": model})

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        integration_id = d.pop("integration_id")

        model = d.pop("model")

        return cls(integration_id=integration_id, model=model)
