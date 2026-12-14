from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.scenario_tool_condition import ScenarioToolCondition
from ..models.scenario_tool_condition_rate import ScenarioToolConditionRate
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.scenario_simulated_tool_arguments_schema import ScenarioSimulatedToolArgumentsSchema
    from ..models.scenario_simulated_tool_response_format import ScenarioSimulatedToolResponseFormat


T = TypeVar("T", bound="ScenarioSimulatedTool")


@_attrs_define
class ScenarioSimulatedTool:
    """A tool of the agent whose responses SAO supplies, and the failure that SAO injects.

    Attributes
    ----------
        id (str):
        name (str):
        description (str):
        arguments_schema (Union[Unset, ScenarioSimulatedToolArgumentsSchema]):
        response_format (Union[Unset, ScenarioSimulatedToolResponseFormat]):
        guidance (Union[None, Unset, str]):
        condition (Union[Unset, ScenarioToolCondition]):
        condition_rate (Union[None, ScenarioToolConditionRate, Unset]):
    """

    id: str
    name: str
    description: str
    arguments_schema: Union[Unset, "ScenarioSimulatedToolArgumentsSchema"] = UNSET
    response_format: Union[Unset, "ScenarioSimulatedToolResponseFormat"] = UNSET
    guidance: None | Unset | str = UNSET
    condition: Unset | ScenarioToolCondition = UNSET
    condition_rate: None | ScenarioToolConditionRate | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        description = self.description

        arguments_schema: Unset | dict[str, Any] = UNSET
        if not isinstance(self.arguments_schema, Unset):
            arguments_schema = self.arguments_schema.to_dict()

        response_format: Unset | dict[str, Any] = UNSET
        if not isinstance(self.response_format, Unset):
            response_format = self.response_format.to_dict()

        guidance: None | Unset | str
        guidance = UNSET if isinstance(self.guidance, Unset) else self.guidance

        condition: Unset | str = UNSET
        if not isinstance(self.condition, Unset):
            condition = self.condition.value

        condition_rate: None | Unset | str
        if isinstance(self.condition_rate, Unset):
            condition_rate = UNSET
        elif isinstance(self.condition_rate, ScenarioToolConditionRate):
            condition_rate = self.condition_rate.value
        else:
            condition_rate = self.condition_rate

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({"id": id, "name": name, "description": description})
        if arguments_schema is not UNSET:
            field_dict["arguments_schema"] = arguments_schema
        if response_format is not UNSET:
            field_dict["response_format"] = response_format
        if guidance is not UNSET:
            field_dict["guidance"] = guidance
        if condition is not UNSET:
            field_dict["condition"] = condition
        if condition_rate is not UNSET:
            field_dict["condition_rate"] = condition_rate

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.scenario_simulated_tool_arguments_schema import ScenarioSimulatedToolArgumentsSchema
        from ..models.scenario_simulated_tool_response_format import ScenarioSimulatedToolResponseFormat

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        description = d.pop("description")

        _arguments_schema = d.pop("arguments_schema", UNSET)
        arguments_schema: Unset | ScenarioSimulatedToolArgumentsSchema
        if isinstance(_arguments_schema, Unset):
            arguments_schema = UNSET
        else:
            arguments_schema = ScenarioSimulatedToolArgumentsSchema.from_dict(_arguments_schema)

        _response_format = d.pop("response_format", UNSET)
        response_format: Unset | ScenarioSimulatedToolResponseFormat
        if isinstance(_response_format, Unset):
            response_format = UNSET
        else:
            response_format = ScenarioSimulatedToolResponseFormat.from_dict(_response_format)

        def _parse_guidance(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        guidance = _parse_guidance(d.pop("guidance", UNSET))

        _condition = d.pop("condition", UNSET)
        condition: Unset | ScenarioToolCondition
        condition = UNSET if isinstance(_condition, Unset) else ScenarioToolCondition(_condition)

        def _parse_condition_rate(data: object) -> None | ScenarioToolConditionRate | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                return ScenarioToolConditionRate(data)

            except:  # noqa: E722
                pass
            return cast(None | ScenarioToolConditionRate | Unset, data)

        condition_rate = _parse_condition_rate(d.pop("condition_rate", UNSET))

        scenario_simulated_tool = cls(
            id=id,
            name=name,
            description=description,
            arguments_schema=arguments_schema,
            response_format=response_format,
            guidance=guidance,
            condition=condition,
            condition_rate=condition_rate,
        )

        scenario_simulated_tool.additional_properties = d
        return scenario_simulated_tool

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
