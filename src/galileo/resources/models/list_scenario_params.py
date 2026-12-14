from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.scenario_agent_name_filter import ScenarioAgentNameFilter
    from ..models.scenario_created_at_sort import ScenarioCreatedAtSort
    from ..models.scenario_name_filter import ScenarioNameFilter
    from ..models.scenario_name_sort import ScenarioNameSort
    from ..models.scenario_origin_filter import ScenarioOriginFilter
    from ..models.scenario_updated_at_sort import ScenarioUpdatedAtSort


T = TypeVar("T", bound="ListScenarioParams")


@_attrs_define
class ListScenarioParams:
    """List body. All filters must match. Pagination comes from the query string.

    Attributes
    ----------
        filters (Union[Unset, list[Union['ScenarioAgentNameFilter', 'ScenarioNameFilter', 'ScenarioOriginFilter']]]):
        sort (Union['ScenarioCreatedAtSort', 'ScenarioNameSort', 'ScenarioUpdatedAtSort', None, Unset]):
    """

    filters: Unset | list[Union["ScenarioAgentNameFilter", "ScenarioNameFilter", "ScenarioOriginFilter"]] = UNSET
    sort: Union["ScenarioCreatedAtSort", "ScenarioNameSort", "ScenarioUpdatedAtSort", None, Unset] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.scenario_agent_name_filter import ScenarioAgentNameFilter
        from ..models.scenario_created_at_sort import ScenarioCreatedAtSort
        from ..models.scenario_name_filter import ScenarioNameFilter
        from ..models.scenario_name_sort import ScenarioNameSort
        from ..models.scenario_updated_at_sort import ScenarioUpdatedAtSort

        filters: Unset | list[dict[str, Any]] = UNSET
        if not isinstance(self.filters, Unset):
            filters = []
            for filters_item_data in self.filters:
                filters_item: dict[str, Any]
                if isinstance(filters_item_data, ScenarioNameFilter | ScenarioAgentNameFilter):
                    filters_item = filters_item_data.to_dict()
                else:
                    filters_item = filters_item_data.to_dict()

                filters.append(filters_item)

        sort: None | Unset | dict[str, Any]
        if isinstance(self.sort, Unset):
            sort = UNSET
        elif isinstance(self.sort, ScenarioNameSort | ScenarioCreatedAtSort | ScenarioUpdatedAtSort):
            sort = self.sort.to_dict()
        else:
            sort = self.sort

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if filters is not UNSET:
            field_dict["filters"] = filters
        if sort is not UNSET:
            field_dict["sort"] = sort

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.scenario_agent_name_filter import ScenarioAgentNameFilter
        from ..models.scenario_created_at_sort import ScenarioCreatedAtSort
        from ..models.scenario_name_filter import ScenarioNameFilter
        from ..models.scenario_name_sort import ScenarioNameSort
        from ..models.scenario_origin_filter import ScenarioOriginFilter
        from ..models.scenario_updated_at_sort import ScenarioUpdatedAtSort

        d = dict(src_dict)
        filters = []
        _filters = d.pop("filters", UNSET)
        for filters_item_data in _filters or []:

            def _parse_filters_item(
                data: object,
            ) -> Union["ScenarioAgentNameFilter", "ScenarioNameFilter", "ScenarioOriginFilter"]:
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    return ScenarioNameFilter.from_dict(data)

                except:  # noqa: E722
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    return ScenarioAgentNameFilter.from_dict(data)

                except:  # noqa: E722
                    pass
                if not isinstance(data, dict):
                    raise TypeError()
                return ScenarioOriginFilter.from_dict(data)

            filters_item = _parse_filters_item(filters_item_data)

            filters.append(filters_item)

        def _parse_sort(
            data: object,
        ) -> Union["ScenarioCreatedAtSort", "ScenarioNameSort", "ScenarioUpdatedAtSort", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return ScenarioNameSort.from_dict(data)

            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return ScenarioCreatedAtSort.from_dict(data)

            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return ScenarioUpdatedAtSort.from_dict(data)

            except:  # noqa: E722
                pass
            return cast(Union["ScenarioCreatedAtSort", "ScenarioNameSort", "ScenarioUpdatedAtSort", None, Unset], data)

        sort = _parse_sort(d.pop("sort", UNSET))

        list_scenario_params = cls(filters=filters, sort=sort)

        list_scenario_params.additional_properties = d
        return list_scenario_params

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
