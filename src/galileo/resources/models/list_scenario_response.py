from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.scenario_response import ScenarioResponse


T = TypeVar("T", bound="ListScenarioResponse")


@_attrs_define
class ListScenarioResponse:
    """
    Attributes
    ----------
        starting_token (Union[Unset, int]):  Default: 0.
        limit (Union[Unset, int]):  Default: 100.
        paginated (Union[Unset, bool]):  Default: False.
        next_starting_token (Union[None, Unset, int]):
        scenarios (Union[Unset, list['ScenarioResponse']]):
        total_count (Union[Unset, int]):  Default: 0.
    """

    starting_token: Unset | int = 0
    limit: Unset | int = 100
    paginated: Unset | bool = False
    next_starting_token: None | Unset | int = UNSET
    scenarios: Unset | list["ScenarioResponse"] = UNSET
    total_count: Unset | int = 0
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        starting_token = self.starting_token

        limit = self.limit

        paginated = self.paginated

        next_starting_token: None | Unset | int
        next_starting_token = UNSET if isinstance(self.next_starting_token, Unset) else self.next_starting_token

        scenarios: Unset | list[dict[str, Any]] = UNSET
        if not isinstance(self.scenarios, Unset):
            scenarios = []
            for scenarios_item_data in self.scenarios:
                scenarios_item = scenarios_item_data.to_dict()
                scenarios.append(scenarios_item)

        total_count = self.total_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if starting_token is not UNSET:
            field_dict["starting_token"] = starting_token
        if limit is not UNSET:
            field_dict["limit"] = limit
        if paginated is not UNSET:
            field_dict["paginated"] = paginated
        if next_starting_token is not UNSET:
            field_dict["next_starting_token"] = next_starting_token
        if scenarios is not UNSET:
            field_dict["scenarios"] = scenarios
        if total_count is not UNSET:
            field_dict["total_count"] = total_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.scenario_response import ScenarioResponse

        d = dict(src_dict)
        starting_token = d.pop("starting_token", UNSET)

        limit = d.pop("limit", UNSET)

        paginated = d.pop("paginated", UNSET)

        def _parse_next_starting_token(data: object) -> None | Unset | int:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | int, data)

        next_starting_token = _parse_next_starting_token(d.pop("next_starting_token", UNSET))

        scenarios = []
        _scenarios = d.pop("scenarios", UNSET)
        for scenarios_item_data in _scenarios or []:
            scenarios_item = ScenarioResponse.from_dict(scenarios_item_data)

            scenarios.append(scenarios_item)

        total_count = d.pop("total_count", UNSET)

        list_scenario_response = cls(
            starting_token=starting_token,
            limit=limit,
            paginated=paginated,
            next_starting_token=next_starting_token,
            scenarios=scenarios,
            total_count=total_count,
        )

        list_scenario_response.additional_properties = d
        return list_scenario_response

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
