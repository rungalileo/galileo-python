import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.input_type_enum import InputTypeEnum
from ..models.model_type import ModelType
from ..models.multimodal_capability import MultimodalCapability
from ..models.output_type_enum import OutputTypeEnum
from ..models.roll_up_method_display_options import RollUpMethodDisplayOptions
from ..models.scorer_types import ScorerTypes
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.base_metric_roll_up_config_db import BaseMetricRollUpConfigDB
    from ..models.metric_color_picker_boolean import MetricColorPickerBoolean
    from ..models.metric_color_picker_categorical import MetricColorPickerCategorical
    from ..models.metric_color_picker_multi_label import MetricColorPickerMultiLabel
    from ..models.metric_color_picker_numeric import MetricColorPickerNumeric
    from ..models.permission import Permission
    from ..models.scorer_catalog_version_response import ScorerCatalogVersionResponse
    from ..models.scorer_defaults import ScorerDefaults
    from ..models.scorer_invocation_config import ScorerInvocationConfig
    from ..models.scorer_scope_project_ref import ScorerScopeProjectRef


T = TypeVar("T", bound="ScorerResponse")


@_attrs_define
class ScorerResponse:
    """
    Attributes
    ----------
        id (str):
        name (str):
        scorer_type (ScorerTypes):
        tags (list[str]):
        permissions (Union[Unset, list['Permission']]):
        label (Union[None, Unset, str]):  Default: ''.
        defaults (Union['ScorerDefaults', None, Unset]):
        invocation (Union['ScorerInvocationConfig', None, Unset]): Intrinsic metadata for invoking this scorer directly
            with query and response inputs.
        latest_version (Union['ScorerCatalogVersionResponse', None, Unset]):
        model_type (Union[ModelType, None, Unset]):
        ground_truth (Union[None, Unset, bool]):
        default_version_id (Union[None, Unset, str]):
        default_version (Union['ScorerCatalogVersionResponse', None, Unset]):
        user_prompt (Union[None, Unset, str]):
        scoreable_node_types (Union[None, Unset, list[str]]):
        output_type (Union[None, OutputTypeEnum, Unset]):
        input_type (Union[InputTypeEnum, None, Unset]):
        multimodal_capabilities (Union[None, Unset, list[MultimodalCapability]]):
        required_scorers (Union[None, Unset, list[str]]):
        required_metric_ids (Union[None, Unset, list[str]]):
        deprecated (Union[None, Unset, bool]):
        roll_up_method (Union[None, RollUpMethodDisplayOptions, Unset]):
        roll_up_config (Union['BaseMetricRollUpConfigDB', None, Unset]):
        registration_origin (Union[Literal['luna_studio'], None, Unset]):
        included_fields (Union[Unset, list[str]]): Fields that can be used in the scorer to configure it. i.e. model,
            num_judges, etc. This enables the ui to know which fields a user can configure when they're setting a scorer
        description (Union[None, Unset, str]):
        created_by (Union[None, Unset, str]):
        created_at (Union[None, Unset, datetime.datetime]):
        updated_at (Union[None, Unset, datetime.datetime]):
        metric_color_picker_config (Union['MetricColorPickerBoolean', 'MetricColorPickerCategorical',
            'MetricColorPickerMultiLabel', 'MetricColorPickerNumeric', None, Unset]):
        color_threshold_config (Union['MetricColorPickerNumeric', None, Unset]):
        metric_name (Union[None, Unset, str]):
        is_global (Union[Unset, bool]):  Default: False.
        scope_projects (Union[Unset, list['ScorerScopeProjectRef']]):
        projects_used (Union[Unset, list['ScorerScopeProjectRef']]):
    """

    id: str
    name: str
    scorer_type: ScorerTypes
    tags: list[str]
    permissions: Unset | list["Permission"] = UNSET
    label: None | Unset | str = ""
    defaults: Union["ScorerDefaults", None, Unset] = UNSET
    invocation: Union["ScorerInvocationConfig", None, Unset] = UNSET
    latest_version: Union["ScorerCatalogVersionResponse", None, Unset] = UNSET
    model_type: ModelType | None | Unset = UNSET
    ground_truth: None | Unset | bool = UNSET
    default_version_id: None | Unset | str = UNSET
    default_version: Union["ScorerCatalogVersionResponse", None, Unset] = UNSET
    user_prompt: None | Unset | str = UNSET
    scoreable_node_types: None | Unset | list[str] = UNSET
    output_type: None | OutputTypeEnum | Unset = UNSET
    input_type: InputTypeEnum | None | Unset = UNSET
    multimodal_capabilities: None | Unset | list[MultimodalCapability] = UNSET
    required_scorers: None | Unset | list[str] = UNSET
    required_metric_ids: None | Unset | list[str] = UNSET
    deprecated: None | Unset | bool = UNSET
    roll_up_method: None | RollUpMethodDisplayOptions | Unset = UNSET
    roll_up_config: Union["BaseMetricRollUpConfigDB", None, Unset] = UNSET
    registration_origin: Literal["luna_studio"] | None | Unset = UNSET
    included_fields: Unset | list[str] = UNSET
    description: None | Unset | str = UNSET
    created_by: None | Unset | str = UNSET
    created_at: None | Unset | datetime.datetime = UNSET
    updated_at: None | Unset | datetime.datetime = UNSET
    metric_color_picker_config: Union[
        "MetricColorPickerBoolean",
        "MetricColorPickerCategorical",
        "MetricColorPickerMultiLabel",
        "MetricColorPickerNumeric",
        None,
        Unset,
    ] = UNSET
    color_threshold_config: Union["MetricColorPickerNumeric", None, Unset] = UNSET
    metric_name: None | Unset | str = UNSET
    is_global: Unset | bool = False
    scope_projects: Unset | list["ScorerScopeProjectRef"] = UNSET
    projects_used: Unset | list["ScorerScopeProjectRef"] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.base_metric_roll_up_config_db import BaseMetricRollUpConfigDB
        from ..models.metric_color_picker_boolean import MetricColorPickerBoolean
        from ..models.metric_color_picker_categorical import MetricColorPickerCategorical
        from ..models.metric_color_picker_multi_label import MetricColorPickerMultiLabel
        from ..models.metric_color_picker_numeric import MetricColorPickerNumeric
        from ..models.scorer_catalog_version_response import ScorerCatalogVersionResponse
        from ..models.scorer_defaults import ScorerDefaults
        from ..models.scorer_invocation_config import ScorerInvocationConfig

        id = self.id

        name = self.name

        scorer_type = self.scorer_type.value

        tags = self.tags

        permissions: Unset | list[dict[str, Any]] = UNSET
        if not isinstance(self.permissions, Unset):
            permissions = []
            for permissions_item_data in self.permissions:
                permissions_item = permissions_item_data.to_dict()
                permissions.append(permissions_item)

        label: None | Unset | str
        label = UNSET if isinstance(self.label, Unset) else self.label

        defaults: None | Unset | dict[str, Any]
        if isinstance(self.defaults, Unset):
            defaults = UNSET
        elif isinstance(self.defaults, ScorerDefaults):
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

        latest_version: None | Unset | dict[str, Any]
        if isinstance(self.latest_version, Unset):
            latest_version = UNSET
        elif isinstance(self.latest_version, ScorerCatalogVersionResponse):
            latest_version = self.latest_version.to_dict()
        else:
            latest_version = self.latest_version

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

        default_version: None | Unset | dict[str, Any]
        if isinstance(self.default_version, Unset):
            default_version = UNSET
        elif isinstance(self.default_version, ScorerCatalogVersionResponse):
            default_version = self.default_version.to_dict()
        else:
            default_version = self.default_version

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

        deprecated: None | Unset | bool
        deprecated = UNSET if isinstance(self.deprecated, Unset) else self.deprecated

        roll_up_method: None | Unset | str
        if isinstance(self.roll_up_method, Unset):
            roll_up_method = UNSET
        elif isinstance(self.roll_up_method, RollUpMethodDisplayOptions):
            roll_up_method = self.roll_up_method.value
        else:
            roll_up_method = self.roll_up_method

        roll_up_config: None | Unset | dict[str, Any]
        if isinstance(self.roll_up_config, Unset):
            roll_up_config = UNSET
        elif isinstance(self.roll_up_config, BaseMetricRollUpConfigDB):
            roll_up_config = self.roll_up_config.to_dict()
        else:
            roll_up_config = self.roll_up_config

        registration_origin: Literal["luna_studio"] | None | Unset
        registration_origin = UNSET if isinstance(self.registration_origin, Unset) else self.registration_origin

        included_fields: Unset | list[str] = UNSET
        if not isinstance(self.included_fields, Unset):
            included_fields = self.included_fields

        description: None | Unset | str
        description = UNSET if isinstance(self.description, Unset) else self.description

        created_by: None | Unset | str
        created_by = UNSET if isinstance(self.created_by, Unset) else self.created_by

        created_at: None | Unset | str
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        elif isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        updated_at: None | Unset | str
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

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

        color_threshold_config: None | Unset | dict[str, Any]
        if isinstance(self.color_threshold_config, Unset):
            color_threshold_config = UNSET
        elif isinstance(self.color_threshold_config, MetricColorPickerNumeric):
            color_threshold_config = self.color_threshold_config.to_dict()
        else:
            color_threshold_config = self.color_threshold_config

        metric_name: None | Unset | str
        metric_name = UNSET if isinstance(self.metric_name, Unset) else self.metric_name

        is_global = self.is_global

        scope_projects: Unset | list[dict[str, Any]] = UNSET
        if not isinstance(self.scope_projects, Unset):
            scope_projects = []
            for scope_projects_item_data in self.scope_projects:
                scope_projects_item = scope_projects_item_data.to_dict()
                scope_projects.append(scope_projects_item)

        projects_used: Unset | list[dict[str, Any]] = UNSET
        if not isinstance(self.projects_used, Unset):
            projects_used = []
            for projects_used_item_data in self.projects_used:
                projects_used_item = projects_used_item_data.to_dict()
                projects_used.append(projects_used_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({"id": id, "name": name, "scorer_type": scorer_type, "tags": tags})
        if permissions is not UNSET:
            field_dict["permissions"] = permissions
        if label is not UNSET:
            field_dict["label"] = label
        if defaults is not UNSET:
            field_dict["defaults"] = defaults
        if invocation is not UNSET:
            field_dict["invocation"] = invocation
        if latest_version is not UNSET:
            field_dict["latest_version"] = latest_version
        if model_type is not UNSET:
            field_dict["model_type"] = model_type
        if ground_truth is not UNSET:
            field_dict["ground_truth"] = ground_truth
        if default_version_id is not UNSET:
            field_dict["default_version_id"] = default_version_id
        if default_version is not UNSET:
            field_dict["default_version"] = default_version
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
        if deprecated is not UNSET:
            field_dict["deprecated"] = deprecated
        if roll_up_method is not UNSET:
            field_dict["roll_up_method"] = roll_up_method
        if roll_up_config is not UNSET:
            field_dict["roll_up_config"] = roll_up_config
        if registration_origin is not UNSET:
            field_dict["registration_origin"] = registration_origin
        if included_fields is not UNSET:
            field_dict["included_fields"] = included_fields
        if description is not UNSET:
            field_dict["description"] = description
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if metric_color_picker_config is not UNSET:
            field_dict["metric_color_picker_config"] = metric_color_picker_config
        if color_threshold_config is not UNSET:
            field_dict["color_threshold_config"] = color_threshold_config
        if metric_name is not UNSET:
            field_dict["metric_name"] = metric_name
        if is_global is not UNSET:
            field_dict["is_global"] = is_global
        if scope_projects is not UNSET:
            field_dict["scope_projects"] = scope_projects
        if projects_used is not UNSET:
            field_dict["projects_used"] = projects_used

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.base_metric_roll_up_config_db import BaseMetricRollUpConfigDB
        from ..models.metric_color_picker_boolean import MetricColorPickerBoolean
        from ..models.metric_color_picker_categorical import MetricColorPickerCategorical
        from ..models.metric_color_picker_multi_label import MetricColorPickerMultiLabel
        from ..models.metric_color_picker_numeric import MetricColorPickerNumeric
        from ..models.permission import Permission
        from ..models.scorer_catalog_version_response import ScorerCatalogVersionResponse
        from ..models.scorer_defaults import ScorerDefaults
        from ..models.scorer_invocation_config import ScorerInvocationConfig
        from ..models.scorer_scope_project_ref import ScorerScopeProjectRef

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        scorer_type = ScorerTypes(d.pop("scorer_type"))

        tags = cast(list[str], d.pop("tags"))

        permissions = []
        _permissions = d.pop("permissions", UNSET)
        for permissions_item_data in _permissions or []:
            permissions_item = Permission.from_dict(permissions_item_data)

            permissions.append(permissions_item)

        def _parse_label(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        label = _parse_label(d.pop("label", UNSET))

        def _parse_defaults(data: object) -> Union["ScorerDefaults", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return ScorerDefaults.from_dict(data)

            except:  # noqa: E722
                pass
            return cast(Union["ScorerDefaults", None, Unset], data)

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

        def _parse_latest_version(data: object) -> Union["ScorerCatalogVersionResponse", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return ScorerCatalogVersionResponse.from_dict(data)

            except:  # noqa: E722
                pass
            return cast(Union["ScorerCatalogVersionResponse", None, Unset], data)

        latest_version = _parse_latest_version(d.pop("latest_version", UNSET))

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

        def _parse_default_version(data: object) -> Union["ScorerCatalogVersionResponse", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return ScorerCatalogVersionResponse.from_dict(data)

            except:  # noqa: E722
                pass
            return cast(Union["ScorerCatalogVersionResponse", None, Unset], data)

        default_version = _parse_default_version(d.pop("default_version", UNSET))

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

        def _parse_deprecated(data: object) -> None | Unset | bool:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | bool, data)

        deprecated = _parse_deprecated(d.pop("deprecated", UNSET))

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

        def _parse_roll_up_config(data: object) -> Union["BaseMetricRollUpConfigDB", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return BaseMetricRollUpConfigDB.from_dict(data)

            except:  # noqa: E722
                pass
            return cast(Union["BaseMetricRollUpConfigDB", None, Unset], data)

        roll_up_config = _parse_roll_up_config(d.pop("roll_up_config", UNSET))

        def _parse_registration_origin(data: object) -> Literal["luna_studio"] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            registration_origin_type_0 = cast(Literal["luna_studio"], data)
            if registration_origin_type_0 != "luna_studio":
                raise ValueError(
                    f"registration_origin_type_0 must match const 'luna_studio', got '{registration_origin_type_0}'"
                )
            return registration_origin_type_0
            return cast(Literal["luna_studio"] | None | Unset, data)

        registration_origin = _parse_registration_origin(d.pop("registration_origin", UNSET))

        included_fields = cast(list[str], d.pop("included_fields", UNSET))

        def _parse_description(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_created_by(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        created_by = _parse_created_by(d.pop("created_by", UNSET))

        def _parse_created_at(data: object) -> None | Unset | datetime.datetime:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                return isoparse(data)

            except:  # noqa: E722
                pass
            return cast(None | Unset | datetime.datetime, data)

        created_at = _parse_created_at(d.pop("created_at", UNSET))

        def _parse_updated_at(data: object) -> None | Unset | datetime.datetime:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                return isoparse(data)

            except:  # noqa: E722
                pass
            return cast(None | Unset | datetime.datetime, data)

        updated_at = _parse_updated_at(d.pop("updated_at", UNSET))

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

        def _parse_color_threshold_config(data: object) -> Union["MetricColorPickerNumeric", None, Unset]:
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
            return cast(Union["MetricColorPickerNumeric", None, Unset], data)

        color_threshold_config = _parse_color_threshold_config(d.pop("color_threshold_config", UNSET))

        def _parse_metric_name(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        metric_name = _parse_metric_name(d.pop("metric_name", UNSET))

        is_global = d.pop("is_global", UNSET)

        scope_projects = []
        _scope_projects = d.pop("scope_projects", UNSET)
        for scope_projects_item_data in _scope_projects or []:
            scope_projects_item = ScorerScopeProjectRef.from_dict(scope_projects_item_data)

            scope_projects.append(scope_projects_item)

        projects_used = []
        _projects_used = d.pop("projects_used", UNSET)
        for projects_used_item_data in _projects_used or []:
            projects_used_item = ScorerScopeProjectRef.from_dict(projects_used_item_data)

            projects_used.append(projects_used_item)

        scorer_response = cls(
            id=id,
            name=name,
            scorer_type=scorer_type,
            tags=tags,
            permissions=permissions,
            label=label,
            defaults=defaults,
            invocation=invocation,
            latest_version=latest_version,
            model_type=model_type,
            ground_truth=ground_truth,
            default_version_id=default_version_id,
            default_version=default_version,
            user_prompt=user_prompt,
            scoreable_node_types=scoreable_node_types,
            output_type=output_type,
            input_type=input_type,
            multimodal_capabilities=multimodal_capabilities,
            required_scorers=required_scorers,
            required_metric_ids=required_metric_ids,
            deprecated=deprecated,
            roll_up_method=roll_up_method,
            roll_up_config=roll_up_config,
            registration_origin=registration_origin,
            included_fields=included_fields,
            description=description,
            created_by=created_by,
            created_at=created_at,
            updated_at=updated_at,
            metric_color_picker_config=metric_color_picker_config,
            color_threshold_config=color_threshold_config,
            metric_name=metric_name,
            is_global=is_global,
            scope_projects=scope_projects,
            projects_used=projects_used,
        )

        scorer_response.additional_properties = d
        return scorer_response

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
