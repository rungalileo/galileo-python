from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.input_type_enum import InputTypeEnum
from ..models.model_type import ModelType
from ..models.multimodal_capability import MultimodalCapability
from ..models.output_type_enum import OutputTypeEnum
from ..models.roll_up_method_display_options import RollUpMethodDisplayOptions
from ..models.scorer_types import ScorerTypes
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.metric_color_picker_boolean import MetricColorPickerBoolean
    from ..models.metric_color_picker_categorical import MetricColorPickerCategorical
    from ..models.metric_color_picker_multi_label import MetricColorPickerMultiLabel
    from ..models.metric_color_picker_numeric import MetricColorPickerNumeric
    from ..models.scorer_defaults_request import ScorerDefaultsRequest
    from ..models.scorer_invocation_config import ScorerInvocationConfig


T = TypeVar("T", bound="CreateScorerRequest")


@_attrs_define
class CreateScorerRequest:
    """
    Attributes
    ----------
        name (str):
        scorer_type (ScorerTypes):
        id (Union[None, Unset, str]):
        label (Union[None, Unset, str]):
        description (Union[None, Unset, str]):  Default: ''.
        tags (Union[Unset, list[str]]):
        defaults (Union['ScorerDefaultsRequest', None, Unset]):
        invocation (Union['ScorerInvocationConfig', None, Unset]):
        deprecated (Union[None, Unset, bool]):
        model_type (Union[ModelType, None, Unset]):
        ground_truth (Union[None, Unset, bool]):
        default_version_id (Union[None, Unset, str]):
        user_prompt (Union[None, Unset, str]):
        scoreable_node_types (Union[None, Unset, list[str]]):
        output_type (Union[None, OutputTypeEnum, Unset]):
        input_type (Union[InputTypeEnum, None, Unset]):
        multimodal_capabilities (Union[None, Unset, list[MultimodalCapability]]):
        required_scorers (Union[None, Unset, list[str]]):
        required_metric_ids (Union[None, Unset, list[str]]):
        roll_up_method (Union[None, RollUpMethodDisplayOptions, Unset]):
        metric_color_picker_config (Union['MetricColorPickerBoolean', 'MetricColorPickerCategorical',
            'MetricColorPickerMultiLabel', 'MetricColorPickerNumeric', None, Unset]):
        is_global (Union[None, Unset, bool]):
        project_ids (Union[Unset, list[str]]):
    """

    name: str
    scorer_type: ScorerTypes
    id: None | Unset | str = UNSET
    label: None | Unset | str = UNSET
    description: None | Unset | str = ""
    tags: Unset | list[str] = UNSET
    defaults: Union["ScorerDefaultsRequest", None, Unset] = UNSET
    invocation: Union["ScorerInvocationConfig", None, Unset] = UNSET
    deprecated: None | Unset | bool = UNSET
    model_type: ModelType | None | Unset = UNSET
    ground_truth: None | Unset | bool = UNSET
    default_version_id: None | Unset | str = UNSET
    user_prompt: None | Unset | str = UNSET
    scoreable_node_types: None | Unset | list[str] = UNSET
    output_type: None | OutputTypeEnum | Unset = UNSET
    input_type: InputTypeEnum | None | Unset = UNSET
    multimodal_capabilities: None | Unset | list[MultimodalCapability] = UNSET
    required_scorers: None | Unset | list[str] = UNSET
    required_metric_ids: None | Unset | list[str] = UNSET
    roll_up_method: None | RollUpMethodDisplayOptions | Unset = UNSET
    metric_color_picker_config: Union[
        "MetricColorPickerBoolean",
        "MetricColorPickerCategorical",
        "MetricColorPickerMultiLabel",
        "MetricColorPickerNumeric",
        None,
        Unset,
    ] = UNSET
    is_global: None | Unset | bool = UNSET
    project_ids: Unset | list[str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.metric_color_picker_boolean import MetricColorPickerBoolean
        from ..models.metric_color_picker_categorical import MetricColorPickerCategorical
        from ..models.metric_color_picker_multi_label import MetricColorPickerMultiLabel
        from ..models.metric_color_picker_numeric import MetricColorPickerNumeric
        from ..models.scorer_defaults_request import ScorerDefaultsRequest
        from ..models.scorer_invocation_config import ScorerInvocationConfig

        name = self.name

        scorer_type = self.scorer_type.value

        id: None | Unset | str
        id = UNSET if isinstance(self.id, Unset) else self.id

        label: None | Unset | str
        label = UNSET if isinstance(self.label, Unset) else self.label

        description: None | Unset | str
        description = UNSET if isinstance(self.description, Unset) else self.description

        tags: Unset | list[str] = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags

        defaults: None | Unset | dict[str, Any]
        if isinstance(self.defaults, Unset):
            defaults = UNSET
        elif isinstance(self.defaults, ScorerDefaultsRequest):
            defaults = self.defaults.to_dict()
        else:
            defaults = self.defaults

        invocation: None | Unset | dict[str, Any]
        if isinstance(self.invocation, Unset):
            invocation = UNSET
        elif isinstance(self.invocation, ScorerInvocationConfig):
            invocation = self.invocation.to_dict()
        else:
            invocation = self.invocation

        deprecated: None | Unset | bool
        deprecated = UNSET if isinstance(self.deprecated, Unset) else self.deprecated

        model_type: None | Unset | str
        if isinstance(self.model_type, Unset):
            model_type = UNSET
        elif isinstance(self.model_type, ModelType):
            model_type = self.model_type.value
        else:
            model_type = self.model_type

        ground_truth: None | Unset | bool
        ground_truth = UNSET if isinstance(self.ground_truth, Unset) else self.ground_truth

        default_version_id: None | Unset | str
        default_version_id = UNSET if isinstance(self.default_version_id, Unset) else self.default_version_id

        user_prompt: None | Unset | str
        user_prompt = UNSET if isinstance(self.user_prompt, Unset) else self.user_prompt

        scoreable_node_types: None | Unset | list[str]
        if isinstance(self.scoreable_node_types, Unset):
            scoreable_node_types = UNSET
        elif isinstance(self.scoreable_node_types, list):
            scoreable_node_types = self.scoreable_node_types

        else:
            scoreable_node_types = self.scoreable_node_types

        output_type: None | Unset | str
        if isinstance(self.output_type, Unset):
            output_type = UNSET
        elif isinstance(self.output_type, OutputTypeEnum):
            output_type = self.output_type.value
        else:
            output_type = self.output_type

        input_type: None | Unset | str
        if isinstance(self.input_type, Unset):
            input_type = UNSET
        elif isinstance(self.input_type, InputTypeEnum):
            input_type = self.input_type.value
        else:
            input_type = self.input_type

        multimodal_capabilities: None | Unset | list[str]
        if isinstance(self.multimodal_capabilities, Unset):
            multimodal_capabilities = UNSET
        elif isinstance(self.multimodal_capabilities, list):
            multimodal_capabilities = []
            for multimodal_capabilities_type_0_item_data in self.multimodal_capabilities:
                multimodal_capabilities_type_0_item = multimodal_capabilities_type_0_item_data.value
                multimodal_capabilities.append(multimodal_capabilities_type_0_item)

        else:
            multimodal_capabilities = self.multimodal_capabilities

        required_scorers: None | Unset | list[str]
        if isinstance(self.required_scorers, Unset):
            required_scorers = UNSET
        elif isinstance(self.required_scorers, list):
            required_scorers = self.required_scorers

        else:
            required_scorers = self.required_scorers

        required_metric_ids: None | Unset | list[str]
        if isinstance(self.required_metric_ids, Unset):
            required_metric_ids = UNSET
        elif isinstance(self.required_metric_ids, list):
            required_metric_ids = self.required_metric_ids

        else:
            required_metric_ids = self.required_metric_ids

        roll_up_method: None | Unset | str
        if isinstance(self.roll_up_method, Unset):
            roll_up_method = UNSET
        elif isinstance(self.roll_up_method, RollUpMethodDisplayOptions):
            roll_up_method = self.roll_up_method.value
        else:
            roll_up_method = self.roll_up_method

        metric_color_picker_config: None | Unset | dict[str, Any]
        if isinstance(self.metric_color_picker_config, Unset):
            metric_color_picker_config = UNSET
        elif isinstance(
            self.metric_color_picker_config,
            MetricColorPickerNumeric
            | MetricColorPickerBoolean
            | MetricColorPickerCategorical
            | MetricColorPickerMultiLabel,
        ):
            metric_color_picker_config = self.metric_color_picker_config.to_dict()
        else:
            metric_color_picker_config = self.metric_color_picker_config

        is_global: None | Unset | bool
        is_global = UNSET if isinstance(self.is_global, Unset) else self.is_global

        project_ids: Unset | list[str] = UNSET
        if not isinstance(self.project_ids, Unset):
            project_ids = self.project_ids

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({"name": name, "scorer_type": scorer_type})
        if id is not UNSET:
            field_dict["id"] = id
        if label is not UNSET:
            field_dict["label"] = label
        if description is not UNSET:
            field_dict["description"] = description
        if tags is not UNSET:
            field_dict["tags"] = tags
        if defaults is not UNSET:
            field_dict["defaults"] = defaults
        if invocation is not UNSET:
            field_dict["invocation"] = invocation
        if deprecated is not UNSET:
            field_dict["deprecated"] = deprecated
        if model_type is not UNSET:
            field_dict["model_type"] = model_type
        if ground_truth is not UNSET:
            field_dict["ground_truth"] = ground_truth
        if default_version_id is not UNSET:
            field_dict["default_version_id"] = default_version_id
        if user_prompt is not UNSET:
            field_dict["user_prompt"] = user_prompt
        if scoreable_node_types is not UNSET:
            field_dict["scoreable_node_types"] = scoreable_node_types
        if output_type is not UNSET:
            field_dict["output_type"] = output_type
        if input_type is not UNSET:
            field_dict["input_type"] = input_type
        if multimodal_capabilities is not UNSET:
            field_dict["multimodal_capabilities"] = multimodal_capabilities
        if required_scorers is not UNSET:
            field_dict["required_scorers"] = required_scorers
        if required_metric_ids is not UNSET:
            field_dict["required_metric_ids"] = required_metric_ids
        if roll_up_method is not UNSET:
            field_dict["roll_up_method"] = roll_up_method
        if metric_color_picker_config is not UNSET:
            field_dict["metric_color_picker_config"] = metric_color_picker_config
        if is_global is not UNSET:
            field_dict["is_global"] = is_global
        if project_ids is not UNSET:
            field_dict["project_ids"] = project_ids

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metric_color_picker_boolean import MetricColorPickerBoolean
        from ..models.metric_color_picker_categorical import MetricColorPickerCategorical
        from ..models.metric_color_picker_multi_label import MetricColorPickerMultiLabel
        from ..models.metric_color_picker_numeric import MetricColorPickerNumeric
        from ..models.scorer_defaults_request import ScorerDefaultsRequest
        from ..models.scorer_invocation_config import ScorerInvocationConfig

        d = dict(src_dict)
        name = d.pop("name")

        scorer_type = ScorerTypes(d.pop("scorer_type"))

        def _parse_id(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        id = _parse_id(d.pop("id", UNSET))

        def _parse_label(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        label = _parse_label(d.pop("label", UNSET))

        def _parse_description(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        description = _parse_description(d.pop("description", UNSET))

        tags = cast(list[str], d.pop("tags", UNSET))

        def _parse_defaults(data: object) -> Union["ScorerDefaultsRequest", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return ScorerDefaultsRequest.from_dict(data)

            except:  # noqa: E722
                pass
            return cast(Union["ScorerDefaultsRequest", None, Unset], data)

        defaults = _parse_defaults(d.pop("defaults", UNSET))

        def _parse_invocation(data: object) -> Union["ScorerInvocationConfig", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return ScorerInvocationConfig.from_dict(data)

            except:  # noqa: E722
                pass
            return cast(Union["ScorerInvocationConfig", None, Unset], data)

        invocation = _parse_invocation(d.pop("invocation", UNSET))

        def _parse_deprecated(data: object) -> None | Unset | bool:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | bool, data)

        deprecated = _parse_deprecated(d.pop("deprecated", UNSET))

        def _parse_model_type(data: object) -> ModelType | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                return ModelType(data)

            except:  # noqa: E722
                pass
            return cast(ModelType | None | Unset, data)

        model_type = _parse_model_type(d.pop("model_type", UNSET))

        def _parse_ground_truth(data: object) -> None | Unset | bool:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | bool, data)

        ground_truth = _parse_ground_truth(d.pop("ground_truth", UNSET))

        def _parse_default_version_id(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        default_version_id = _parse_default_version_id(d.pop("default_version_id", UNSET))

        def _parse_user_prompt(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        user_prompt = _parse_user_prompt(d.pop("user_prompt", UNSET))

        def _parse_scoreable_node_types(data: object) -> None | Unset | list[str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                return cast(list[str], data)

            except:  # noqa: E722
                pass
            return cast(None | Unset | list[str], data)

        scoreable_node_types = _parse_scoreable_node_types(d.pop("scoreable_node_types", UNSET))

        def _parse_output_type(data: object) -> None | OutputTypeEnum | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                return OutputTypeEnum(data)

            except:  # noqa: E722
                pass
            return cast(None | OutputTypeEnum | Unset, data)

        output_type = _parse_output_type(d.pop("output_type", UNSET))

        def _parse_input_type(data: object) -> InputTypeEnum | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                return InputTypeEnum(data)

            except:  # noqa: E722
                pass
            return cast(InputTypeEnum | None | Unset, data)

        input_type = _parse_input_type(d.pop("input_type", UNSET))

        def _parse_multimodal_capabilities(data: object) -> None | Unset | list[MultimodalCapability]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                multimodal_capabilities_type_0 = []
                _multimodal_capabilities_type_0 = data
                for multimodal_capabilities_type_0_item_data in _multimodal_capabilities_type_0:
                    multimodal_capabilities_type_0_item = MultimodalCapability(multimodal_capabilities_type_0_item_data)

                    multimodal_capabilities_type_0.append(multimodal_capabilities_type_0_item)

                return multimodal_capabilities_type_0
            except:  # noqa: E722
                pass
            return cast(None | Unset | list[MultimodalCapability], data)

        multimodal_capabilities = _parse_multimodal_capabilities(d.pop("multimodal_capabilities", UNSET))

        def _parse_required_scorers(data: object) -> None | Unset | list[str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                return cast(list[str], data)

            except:  # noqa: E722
                pass
            return cast(None | Unset | list[str], data)

        required_scorers = _parse_required_scorers(d.pop("required_scorers", UNSET))

        def _parse_required_metric_ids(data: object) -> None | Unset | list[str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                return cast(list[str], data)

            except:  # noqa: E722
                pass
            return cast(None | Unset | list[str], data)

        required_metric_ids = _parse_required_metric_ids(d.pop("required_metric_ids", UNSET))

        def _parse_roll_up_method(data: object) -> None | RollUpMethodDisplayOptions | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                return RollUpMethodDisplayOptions(data)

            except:  # noqa: E722
                pass
            return cast(None | RollUpMethodDisplayOptions | Unset, data)

        roll_up_method = _parse_roll_up_method(d.pop("roll_up_method", UNSET))

        def _parse_metric_color_picker_config(
            data: object,
        ) -> Union[
            "MetricColorPickerBoolean",
            "MetricColorPickerCategorical",
            "MetricColorPickerMultiLabel",
            "MetricColorPickerNumeric",
            None,
            Unset,
        ]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return MetricColorPickerNumeric.from_dict(data)

            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return MetricColorPickerBoolean.from_dict(data)

            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return MetricColorPickerCategorical.from_dict(data)

            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return MetricColorPickerMultiLabel.from_dict(data)

            except:  # noqa: E722
                pass
            return cast(
                Union[
                    "MetricColorPickerBoolean",
                    "MetricColorPickerCategorical",
                    "MetricColorPickerMultiLabel",
                    "MetricColorPickerNumeric",
                    None,
                    Unset,
                ],
                data,
            )

        metric_color_picker_config = _parse_metric_color_picker_config(d.pop("metric_color_picker_config", UNSET))

        def _parse_is_global(data: object) -> None | Unset | bool:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | bool, data)

        is_global = _parse_is_global(d.pop("is_global", UNSET))

        project_ids = cast(list[str], d.pop("project_ids", UNSET))

        create_scorer_request = cls(
            name=name,
            scorer_type=scorer_type,
            id=id,
            label=label,
            description=description,
            tags=tags,
            defaults=defaults,
            invocation=invocation,
            deprecated=deprecated,
            model_type=model_type,
            ground_truth=ground_truth,
            default_version_id=default_version_id,
            user_prompt=user_prompt,
            scoreable_node_types=scoreable_node_types,
            output_type=output_type,
            input_type=input_type,
            multimodal_capabilities=multimodal_capabilities,
            required_scorers=required_scorers,
            required_metric_ids=required_metric_ids,
            roll_up_method=roll_up_method,
            metric_color_picker_config=metric_color_picker_config,
            is_global=is_global,
            project_ids=project_ids,
        )

        create_scorer_request.additional_properties = d
        return create_scorer_request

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
