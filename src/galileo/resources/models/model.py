import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.content_modality import ContentModality
from ..models.llm_integration import LLMIntegration
from ..models.model_cost_by import ModelCostBy
from ..models.model_lifecycle_state import ModelLifecycleState
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.input_map import InputMap
    from ..models.output_map import OutputMap
    from ..models.run_params_map import RunParamsMap


T = TypeVar("T", bound="Model")


@_attrs_define
class Model:
    """
    Attributes
    ----------
        name (str): Provider model identifier used to match the model to its configured provider deployment or profile.
        alias (str): Galileo model identifier used in settings and API requests to select this model.
        lifecycle_state (Union[Unset, ModelLifecycleState]):
        replacement_alias (Union[None, Unset, str]):
        deprecation_date (Union[None, Unset, datetime.date]):
        retirement_date (Union[None, Unset, datetime.date]):
        display_name (Union[Unset, str]): Human-readable model name shown in the UI. Defaults to the alias for legacy
            registrations. Default: ''.
        integration (Union[Unset, LLMIntegration]):
        user_role (Union[None, Unset, str]):
        assistant_role (Union[None, Unset, str]):
        system_supported (Union[Unset, bool]):  Default: False.
        input_modalities (Union[Unset, list[ContentModality]]): Input modalities that the model can accept.
        alternative_names (Union[Unset, list[str]]): Alternative names for the model, used for matching with various
            current, versioned or legacy names.
        input_token_limit (Union[None, Unset, int]):
        output_token_limit (Union[None, Unset, int]):
        token_limit (Union[None, Unset, int]):
        cost_by (Union[Unset, ModelCostBy]):
        is_chat (Union[Unset, bool]):  Default: False.
        provides_log_probs (Union[Unset, bool]):  Default: False.
        formatting_tokens (Union[Unset, int]):  Default: 0.
        response_prefix_tokens (Union[Unset, int]):  Default: 0.
        api_version (Union[None, Unset, str]):
        legacy_mistral_prompt_format (Union[Unset, bool]):  Default: False.
        requires_max_tokens (Union[Unset, bool]):  Default: False.
        supports_structured_output (Union[Unset, bool]):  Default: False.
        max_top_p (Union[None, Unset, float]):
        params_map (Union[Unset, RunParamsMap]): Maps the internal settings parameters (left) to the serialized
            parameters (right) we want to send in the API
            requests.
        output_map (Union['OutputMap', None, Unset]):
        input_map (Union['InputMap', None, Unset]):
    """

    name: str
    alias: str
    lifecycle_state: Unset | ModelLifecycleState = UNSET
    replacement_alias: None | Unset | str = UNSET
    deprecation_date: None | Unset | datetime.date = UNSET
    retirement_date: None | Unset | datetime.date = UNSET
    display_name: Unset | str = ""
    integration: Unset | LLMIntegration = UNSET
    user_role: None | Unset | str = UNSET
    assistant_role: None | Unset | str = UNSET
    system_supported: Unset | bool = False
    input_modalities: Unset | list[ContentModality] = UNSET
    alternative_names: Unset | list[str] = UNSET
    input_token_limit: None | Unset | int = UNSET
    output_token_limit: None | Unset | int = UNSET
    token_limit: None | Unset | int = UNSET
    cost_by: Unset | ModelCostBy = UNSET
    is_chat: Unset | bool = False
    provides_log_probs: Unset | bool = False
    formatting_tokens: Unset | int = 0
    response_prefix_tokens: Unset | int = 0
    api_version: None | Unset | str = UNSET
    legacy_mistral_prompt_format: Unset | bool = False
    requires_max_tokens: Unset | bool = False
    supports_structured_output: Unset | bool = False
    max_top_p: None | Unset | float = UNSET
    params_map: Union[Unset, "RunParamsMap"] = UNSET
    output_map: Union["OutputMap", None, Unset] = UNSET
    input_map: Union["InputMap", None, Unset] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.input_map import InputMap
        from ..models.output_map import OutputMap

        name = self.name

        alias = self.alias

        lifecycle_state: Unset | str = UNSET
        if not isinstance(self.lifecycle_state, Unset):
            lifecycle_state = self.lifecycle_state.value

        replacement_alias: None | Unset | str
        replacement_alias = UNSET if isinstance(self.replacement_alias, Unset) else self.replacement_alias

        deprecation_date: None | Unset | str
        if isinstance(self.deprecation_date, Unset):
            deprecation_date = UNSET
        elif isinstance(self.deprecation_date, datetime.date):
            deprecation_date = self.deprecation_date.isoformat()
        else:
            deprecation_date = self.deprecation_date

        retirement_date: None | Unset | str
        if isinstance(self.retirement_date, Unset):
            retirement_date = UNSET
        elif isinstance(self.retirement_date, datetime.date):
            retirement_date = self.retirement_date.isoformat()
        else:
            retirement_date = self.retirement_date

        display_name = self.display_name

        integration: Unset | str = UNSET
        if not isinstance(self.integration, Unset):
            integration = self.integration.value

        user_role: None | Unset | str
        user_role = UNSET if isinstance(self.user_role, Unset) else self.user_role

        assistant_role: None | Unset | str
        assistant_role = UNSET if isinstance(self.assistant_role, Unset) else self.assistant_role

        system_supported = self.system_supported

        input_modalities: Unset | list[str] = UNSET
        if not isinstance(self.input_modalities, Unset):
            input_modalities = []
            for input_modalities_item_data in self.input_modalities:
                input_modalities_item = input_modalities_item_data.value
                input_modalities.append(input_modalities_item)

        alternative_names: Unset | list[str] = UNSET
        if not isinstance(self.alternative_names, Unset):
            alternative_names = self.alternative_names

        input_token_limit: None | Unset | int
        input_token_limit = UNSET if isinstance(self.input_token_limit, Unset) else self.input_token_limit

        output_token_limit: None | Unset | int
        output_token_limit = UNSET if isinstance(self.output_token_limit, Unset) else self.output_token_limit

        token_limit: None | Unset | int
        token_limit = UNSET if isinstance(self.token_limit, Unset) else self.token_limit

        cost_by: Unset | str = UNSET
        if not isinstance(self.cost_by, Unset):
            cost_by = self.cost_by.value

        is_chat = self.is_chat

        provides_log_probs = self.provides_log_probs

        formatting_tokens = self.formatting_tokens

        response_prefix_tokens = self.response_prefix_tokens

        api_version: None | Unset | str
        api_version = UNSET if isinstance(self.api_version, Unset) else self.api_version

        legacy_mistral_prompt_format = self.legacy_mistral_prompt_format

        requires_max_tokens = self.requires_max_tokens

        supports_structured_output = self.supports_structured_output

        max_top_p: None | Unset | float
        max_top_p = UNSET if isinstance(self.max_top_p, Unset) else self.max_top_p

        params_map: Unset | dict[str, Any] = UNSET
        if not isinstance(self.params_map, Unset):
            params_map = self.params_map.to_dict()

        output_map: None | Unset | dict[str, Any]
        if isinstance(self.output_map, Unset):
            output_map = UNSET
        elif isinstance(self.output_map, OutputMap):
            output_map = self.output_map.to_dict()
        else:
            output_map = self.output_map

        input_map: None | Unset | dict[str, Any]
        if isinstance(self.input_map, Unset):
            input_map = UNSET
        elif isinstance(self.input_map, InputMap):
            input_map = self.input_map.to_dict()
        else:
            input_map = self.input_map

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({"name": name, "alias": alias})
        if lifecycle_state is not UNSET:
            field_dict["lifecycle_state"] = lifecycle_state
        if replacement_alias is not UNSET:
            field_dict["replacement_alias"] = replacement_alias
        if deprecation_date is not UNSET:
            field_dict["deprecation_date"] = deprecation_date
        if retirement_date is not UNSET:
            field_dict["retirement_date"] = retirement_date
        if display_name is not UNSET:
            field_dict["display_name"] = display_name
        if integration is not UNSET:
            field_dict["integration"] = integration
        if user_role is not UNSET:
            field_dict["user_role"] = user_role
        if assistant_role is not UNSET:
            field_dict["assistant_role"] = assistant_role
        if system_supported is not UNSET:
            field_dict["system_supported"] = system_supported
        if input_modalities is not UNSET:
            field_dict["input_modalities"] = input_modalities
        if alternative_names is not UNSET:
            field_dict["alternative_names"] = alternative_names
        if input_token_limit is not UNSET:
            field_dict["input_token_limit"] = input_token_limit
        if output_token_limit is not UNSET:
            field_dict["output_token_limit"] = output_token_limit
        if token_limit is not UNSET:
            field_dict["token_limit"] = token_limit
        if cost_by is not UNSET:
            field_dict["cost_by"] = cost_by
        if is_chat is not UNSET:
            field_dict["is_chat"] = is_chat
        if provides_log_probs is not UNSET:
            field_dict["provides_log_probs"] = provides_log_probs
        if formatting_tokens is not UNSET:
            field_dict["formatting_tokens"] = formatting_tokens
        if response_prefix_tokens is not UNSET:
            field_dict["response_prefix_tokens"] = response_prefix_tokens
        if api_version is not UNSET:
            field_dict["api_version"] = api_version
        if legacy_mistral_prompt_format is not UNSET:
            field_dict["legacy_mistral_prompt_format"] = legacy_mistral_prompt_format
        if requires_max_tokens is not UNSET:
            field_dict["requires_max_tokens"] = requires_max_tokens
        if supports_structured_output is not UNSET:
            field_dict["supports_structured_output"] = supports_structured_output
        if max_top_p is not UNSET:
            field_dict["max_top_p"] = max_top_p
        if params_map is not UNSET:
            field_dict["params_map"] = params_map
        if output_map is not UNSET:
            field_dict["output_map"] = output_map
        if input_map is not UNSET:
            field_dict["input_map"] = input_map

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.input_map import InputMap
        from ..models.output_map import OutputMap
        from ..models.run_params_map import RunParamsMap

        d = dict(src_dict)
        name = d.pop("name")

        alias = d.pop("alias")

        _lifecycle_state = d.pop("lifecycle_state", UNSET)
        lifecycle_state: Unset | ModelLifecycleState
        lifecycle_state = UNSET if isinstance(_lifecycle_state, Unset) else ModelLifecycleState(_lifecycle_state)

        def _parse_replacement_alias(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        replacement_alias = _parse_replacement_alias(d.pop("replacement_alias", UNSET))

        def _parse_deprecation_date(data: object) -> None | Unset | datetime.date:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                return isoparse(data).date()

            except:  # noqa: E722
                pass
            return cast(None | Unset | datetime.date, data)

        deprecation_date = _parse_deprecation_date(d.pop("deprecation_date", UNSET))

        def _parse_retirement_date(data: object) -> None | Unset | datetime.date:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                return isoparse(data).date()

            except:  # noqa: E722
                pass
            return cast(None | Unset | datetime.date, data)

        retirement_date = _parse_retirement_date(d.pop("retirement_date", UNSET))

        display_name = d.pop("display_name", UNSET)

        _integration = d.pop("integration", UNSET)
        integration: Unset | LLMIntegration
        integration = UNSET if isinstance(_integration, Unset) else LLMIntegration(_integration)

        def _parse_user_role(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        user_role = _parse_user_role(d.pop("user_role", UNSET))

        def _parse_assistant_role(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        assistant_role = _parse_assistant_role(d.pop("assistant_role", UNSET))

        system_supported = d.pop("system_supported", UNSET)

        input_modalities = []
        _input_modalities = d.pop("input_modalities", UNSET)
        for input_modalities_item_data in _input_modalities or []:
            input_modalities_item = ContentModality(input_modalities_item_data)

            input_modalities.append(input_modalities_item)

        alternative_names = cast(list[str], d.pop("alternative_names", UNSET))

        def _parse_input_token_limit(data: object) -> None | Unset | int:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | int, data)

        input_token_limit = _parse_input_token_limit(d.pop("input_token_limit", UNSET))

        def _parse_output_token_limit(data: object) -> None | Unset | int:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | int, data)

        output_token_limit = _parse_output_token_limit(d.pop("output_token_limit", UNSET))

        def _parse_token_limit(data: object) -> None | Unset | int:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | int, data)

        token_limit = _parse_token_limit(d.pop("token_limit", UNSET))

        _cost_by = d.pop("cost_by", UNSET)
        cost_by: Unset | ModelCostBy
        cost_by = UNSET if isinstance(_cost_by, Unset) else ModelCostBy(_cost_by)

        is_chat = d.pop("is_chat", UNSET)

        provides_log_probs = d.pop("provides_log_probs", UNSET)

        formatting_tokens = d.pop("formatting_tokens", UNSET)

        response_prefix_tokens = d.pop("response_prefix_tokens", UNSET)

        def _parse_api_version(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        api_version = _parse_api_version(d.pop("api_version", UNSET))

        legacy_mistral_prompt_format = d.pop("legacy_mistral_prompt_format", UNSET)

        requires_max_tokens = d.pop("requires_max_tokens", UNSET)

        supports_structured_output = d.pop("supports_structured_output", UNSET)

        def _parse_max_top_p(data: object) -> None | Unset | float:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | float, data)

        max_top_p = _parse_max_top_p(d.pop("max_top_p", UNSET))

        _params_map = d.pop("params_map", UNSET)
        params_map: Unset | RunParamsMap
        params_map = UNSET if isinstance(_params_map, Unset) else RunParamsMap.from_dict(_params_map)

        def _parse_output_map(data: object) -> Union["OutputMap", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return OutputMap.from_dict(data)

            except:  # noqa: E722
                pass
            return cast(Union["OutputMap", None, Unset], data)

        output_map = _parse_output_map(d.pop("output_map", UNSET))

        def _parse_input_map(data: object) -> Union["InputMap", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return InputMap.from_dict(data)

            except:  # noqa: E722
                pass
            return cast(Union["InputMap", None, Unset], data)

        input_map = _parse_input_map(d.pop("input_map", UNSET))

        model = cls(
            name=name,
            alias=alias,
            lifecycle_state=lifecycle_state,
            replacement_alias=replacement_alias,
            deprecation_date=deprecation_date,
            retirement_date=retirement_date,
            display_name=display_name,
            integration=integration,
            user_role=user_role,
            assistant_role=assistant_role,
            system_supported=system_supported,
            input_modalities=input_modalities,
            alternative_names=alternative_names,
            input_token_limit=input_token_limit,
            output_token_limit=output_token_limit,
            token_limit=token_limit,
            cost_by=cost_by,
            is_chat=is_chat,
            provides_log_probs=provides_log_probs,
            formatting_tokens=formatting_tokens,
            response_prefix_tokens=response_prefix_tokens,
            api_version=api_version,
            legacy_mistral_prompt_format=legacy_mistral_prompt_format,
            requires_max_tokens=requires_max_tokens,
            supports_structured_output=supports_structured_output,
            max_top_p=max_top_p,
            params_map=params_map,
            output_map=output_map,
            input_map=input_map,
        )

        model.additional_properties = d
        return model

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
