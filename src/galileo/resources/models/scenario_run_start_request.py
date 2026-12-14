from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.scenario_run_started_via import ScenarioRunStartedVia
from ..types import UNSET, Unset

T = TypeVar("T", bound="ScenarioRunStartRequest")


@_attrs_define
class ScenarioRunStartRequest:
    """Start body. Every field is optional.

    Attributes
    ----------
        agent_version (Union[None, Unset, str]):
        started_via (Union[Unset, ScenarioRunStartedVia]):
    """

    agent_version: None | Unset | str = UNSET
    started_via: Unset | ScenarioRunStartedVia = UNSET

    def to_dict(self) -> dict[str, Any]:
        agent_version: None | Unset | str
        agent_version = UNSET if isinstance(self.agent_version, Unset) else self.agent_version

        started_via: Unset | str = UNSET
        if not isinstance(self.started_via, Unset):
            started_via = self.started_via.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if agent_version is not UNSET:
            field_dict["agent_version"] = agent_version
        if started_via is not UNSET:
            field_dict["started_via"] = started_via

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_agent_version(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        agent_version = _parse_agent_version(d.pop("agent_version", UNSET))

        _started_via = d.pop("started_via", UNSET)
        started_via: Unset | ScenarioRunStartedVia
        started_via = UNSET if isinstance(_started_via, Unset) else ScenarioRunStartedVia(_started_via)

        return cls(agent_version=agent_version, started_via=started_via)
