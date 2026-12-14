from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.input_type_enum import InputTypeEnum
from ..models.luna_input_type_enum import LunaInputTypeEnum
from ..models.luna_output_type_enum import LunaOutputTypeEnum
from ..models.model_type import ModelType
from ..models.multimodal_capability import MultimodalCapability
from ..models.output_type_enum import OutputTypeEnum
from ..models.roll_up_method_display_options import RollUpMethodDisplayOptions
from ..models.roll_up_strategy import RollUpStrategy
from ..models.scorer_types import ScorerTypes
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.base_metric_roll_up_config_db import BaseMetricRollUpConfigDB
    from ..models.base_scorer_version_db import BaseScorerVersionDB
    from ..models.chain_poll_template import ChainPollTemplate
    from ..models.decision_boolean_criteria import DecisionBooleanCriteria
    from ..models.decision_choice import DecisionChoice
    from ..models.decision_level import DecisionLevel
    from ..models.metadata_filter import MetadataFilter
    from ..models.modality_filter import ModalityFilter
    from ..models.node_name_filter import NodeNameFilter
    from ..models.runtime_scorer_config_class_name_to_vocab_ix_type_0 import RuntimeScorerConfigClassNameToVocabIxType0
    from ..models.runtime_scorer_config_class_name_to_vocab_ix_type_1 import RuntimeScorerConfigClassNameToVocabIxType1
    from ..models.scorer_invocation_config import ScorerInvocationConfig
    from ..models.scorer_metadata_selection import ScorerMetadataSelection
    from ..models.span_input_selection import SpanInputSelection


T = TypeVar("T", bound="RuntimeScorerConfig")


@_attrs_define
class RuntimeScorerConfig:
    """Hydrated scorer config used at runtime. Never persisted directly.

    Produced by hydrate_scorer_config from a StoredScorerConfig + live DB rows.

    Attributes
    ----------
            id (str):
            scorer_version_id (Union[None, Unset, str]):
            filters (Union[None, Unset, list[Union['MetadataFilter', 'ModalityFilter', 'NodeNameFilter']]]): List of filters
                to apply to the scorer.
            roll_up_method (Union[None, RollUpMethodDisplayOptions, Unset]):
            name (Union[None, Unset, str]):
            scorer_type (Union[None, ScorerTypes, Unset]):
            model_name (Union[None, Unset, str]):
            num_judges (Union[None, Unset, int]):
            scorer_version (Union['BaseScorerVersionDB', None, Unset]): ScorerVersion to use for this scorer. If not
                provided, the latest version will be used.
            scoreable_node_types (Union[None, Unset, list[str]]): List of node types that can be scored by this scorer.
                Defaults to llm/chat.
            cot_enabled (Union[None, Unset, bool]): Whether to enable chain of thought for this scorer. Defaults to False
                for llm scorers.
            output_type (Union[None, OutputTypeEnum, Unset]): What type of output to use for model-based scorers (boolean,
                categorical, etc.).
            input_type (Union[InputTypeEnum, None, Unset]): What type of input to use for model-based scorers
                (sessions_normalized, trace_io_only, etc..).
            metadata_selection (Union['ScorerMetadataSelection', None, Unset]):
            span_input_selections (Union[None, Unset, list['SpanInputSelection']]):
            require_matching_span (Union[Unset, bool]):  Default: False.
            child_span_filters (Union[None, Unset, list[Union['MetadataFilter', 'ModalityFilter', 'NodeNameFilter']]]):
            multimodal_capabilities (Union[None, Unset, list[MultimodalCapability]]): Multimodal capabilities which this
                scorer can utilize in its evaluation.
            roll_up_config (Union['BaseMetricRollUpConfigDB', None, Unset]):
            score_type (Union[None, Unset, str]): Return type of code scorers (e.g., 'bool', 'int', 'float', 'str').
            model_type (Union[ModelType, None, Unset]):
            invocation (Union['ScorerInvocationConfig', None, Unset]): Trusted intrinsic input requirements for synchronous
                direct invocation.
            chainpoll_template (Union['ChainPollTemplate', None, Unset]):
            metric_name (Union[None, Unset, str]):
            scorer_path_name (Union[None, Unset, str]):
            user_code (Union[None, Unset, str]):
            registered_scorer_id (Union[None, Unset, str]):
            model_alias (Union[None, Unset, str]):
            ground_truth (Union[Unset, bool]):  Default: False.
            requires_tools_in_llm_span (Union[Unset, bool]):  Default: False.
            default_model_alias (Union[None, Unset, str]):
            roll_up_strategy (Union[None, RollUpStrategy, Unset]):
            required_scorers (Union[None, Unset, list[str]]):
            required_metric_ids (Union[None, Unset, list[str]]):
            instruction (Union[None, Unset, str]):
            adapter (Union[None, Unset, str]):
            threshold (Union[Unset, float]):  Default: 0.5.
            prompt (Union[None, Unset, str]):
            lora_task_id (Union[None, Unset, int]):
            lora_weights_path (Union[None, Unset, str]):
            luna_input_type (Union[LunaInputTypeEnum, None, Unset]):
            luna_output_type (Union[LunaOutputTypeEnum, None, Unset]):
            class_name_to_vocab_ix (Union['RuntimeScorerConfigClassNameToVocabIxType0',
                'RuntimeScorerConfigClassNameToVocabIxType1', None, Unset]):
            decision_question (Union[None, Unset, str]):
            decision_answer_options (Union['DecisionBooleanCriteria', None, Unset, list['DecisionChoice'],
                list['DecisionLevel'], list[str]]):
    """

    id: str
    scorer_version_id: None | Unset | str = UNSET
    filters: None | Unset | list[Union["MetadataFilter", "ModalityFilter", "NodeNameFilter"]] = UNSET
    roll_up_method: None | RollUpMethodDisplayOptions | Unset = UNSET
    name: None | Unset | str = UNSET
    scorer_type: None | ScorerTypes | Unset = UNSET
    model_name: None | Unset | str = UNSET
    num_judges: None | Unset | int = UNSET
    scorer_version: Union["BaseScorerVersionDB", None, Unset] = UNSET
    scoreable_node_types: None | Unset | list[str] = UNSET
    cot_enabled: None | Unset | bool = UNSET
    output_type: None | OutputTypeEnum | Unset = UNSET
    input_type: InputTypeEnum | None | Unset = UNSET
    metadata_selection: Union["ScorerMetadataSelection", None, Unset] = UNSET
    span_input_selections: None | Unset | list["SpanInputSelection"] = UNSET
    require_matching_span: Unset | bool = False
    child_span_filters: None | Unset | list[Union["MetadataFilter", "ModalityFilter", "NodeNameFilter"]] = UNSET
    multimodal_capabilities: None | Unset | list[MultimodalCapability] = UNSET
    roll_up_config: Union["BaseMetricRollUpConfigDB", None, Unset] = UNSET
    score_type: None | Unset | str = UNSET
    model_type: ModelType | None | Unset = UNSET
    invocation: Union["ScorerInvocationConfig", None, Unset] = UNSET
    chainpoll_template: Union["ChainPollTemplate", None, Unset] = UNSET
    metric_name: None | Unset | str = UNSET
    scorer_path_name: None | Unset | str = UNSET
    user_code: None | Unset | str = UNSET
    registered_scorer_id: None | Unset | str = UNSET
    model_alias: None | Unset | str = UNSET
    ground_truth: Unset | bool = False
    requires_tools_in_llm_span: Unset | bool = False
    default_model_alias: None | Unset | str = UNSET
    roll_up_strategy: None | RollUpStrategy | Unset = UNSET
    required_scorers: None | Unset | list[str] = UNSET
    required_metric_ids: None | Unset | list[str] = UNSET
    instruction: None | Unset | str = UNSET
    adapter: None | Unset | str = UNSET
    threshold: Unset | float = 0.5
    prompt: None | Unset | str = UNSET
    lora_task_id: None | Unset | int = UNSET
    lora_weights_path: None | Unset | str = UNSET
    luna_input_type: LunaInputTypeEnum | None | Unset = UNSET
    luna_output_type: LunaOutputTypeEnum | None | Unset = UNSET
    class_name_to_vocab_ix: Union[
        "RuntimeScorerConfigClassNameToVocabIxType0", "RuntimeScorerConfigClassNameToVocabIxType1", None, Unset
    ] = UNSET
    decision_question: None | Unset | str = UNSET
    decision_answer_options: Union[
        "DecisionBooleanCriteria", None, Unset, list["DecisionChoice"], list["DecisionLevel"], list[str]
    ] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.base_metric_roll_up_config_db import BaseMetricRollUpConfigDB
        from ..models.base_scorer_version_db import BaseScorerVersionDB
        from ..models.chain_poll_template import ChainPollTemplate
        from ..models.decision_boolean_criteria import DecisionBooleanCriteria
        from ..models.metadata_filter import MetadataFilter
        from ..models.node_name_filter import NodeNameFilter
        from ..models.runtime_scorer_config_class_name_to_vocab_ix_type_0 import (
            RuntimeScorerConfigClassNameToVocabIxType0,
        )
        from ..models.runtime_scorer_config_class_name_to_vocab_ix_type_1 import (
            RuntimeScorerConfigClassNameToVocabIxType1,
        )
        from ..models.scorer_invocation_config import ScorerInvocationConfig
        from ..models.scorer_metadata_selection import ScorerMetadataSelection

        id = self.id

        scorer_version_id: None | Unset | str
        scorer_version_id = UNSET if isinstance(self.scorer_version_id, Unset) else self.scorer_version_id

        filters: None | Unset | list[dict[str, Any]]
        if isinstance(self.filters, Unset):
            filters = UNSET
        elif isinstance(self.filters, list):
            filters = []
            for filters_type_0_item_data in self.filters:
                filters_type_0_item: dict[str, Any]
                if isinstance(filters_type_0_item_data, NodeNameFilter | MetadataFilter):
                    filters_type_0_item = filters_type_0_item_data.to_dict()
                else:
                    filters_type_0_item = filters_type_0_item_data.to_dict()

                filters.append(filters_type_0_item)

        else:
            filters = self.filters

        roll_up_method: None | Unset | str
        if isinstance(self.roll_up_method, Unset):
            roll_up_method = UNSET
        elif isinstance(self.roll_up_method, RollUpMethodDisplayOptions):
            roll_up_method = self.roll_up_method.value
        else:
            roll_up_method = self.roll_up_method

        name: None | Unset | str
        name = UNSET if isinstance(self.name, Unset) else self.name

        scorer_type: None | Unset | str
        if isinstance(self.scorer_type, Unset):
            scorer_type = UNSET
        elif isinstance(self.scorer_type, ScorerTypes):
            scorer_type = self.scorer_type.value
        else:
            scorer_type = self.scorer_type

        model_name: None | Unset | str
        model_name = UNSET if isinstance(self.model_name, Unset) else self.model_name

        num_judges: None | Unset | int
        num_judges = UNSET if isinstance(self.num_judges, Unset) else self.num_judges

        scorer_version: None | Unset | dict[str, Any]
        if isinstance(self.scorer_version, Unset):
            scorer_version = UNSET
        elif isinstance(self.scorer_version, BaseScorerVersionDB):
            scorer_version = self.scorer_version.to_dict()
        else:
            scorer_version = self.scorer_version

        scoreable_node_types: None | Unset | list[str]
        if isinstance(self.scoreable_node_types, Unset):
            scoreable_node_types = UNSET
        elif isinstance(self.scoreable_node_types, list):
            scoreable_node_types = self.scoreable_node_types

        else:
            scoreable_node_types = self.scoreable_node_types

        cot_enabled: None | Unset | bool
        cot_enabled = UNSET if isinstance(self.cot_enabled, Unset) else self.cot_enabled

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

        metadata_selection: None | Unset | dict[str, Any]
        if isinstance(self.metadata_selection, Unset):
            metadata_selection = UNSET
        elif isinstance(self.metadata_selection, ScorerMetadataSelection):
            metadata_selection = self.metadata_selection.to_dict()
        else:
            metadata_selection = self.metadata_selection

        span_input_selections: None | Unset | list[dict[str, Any]]
        if isinstance(self.span_input_selections, Unset):
            span_input_selections = UNSET
        elif isinstance(self.span_input_selections, list):
            span_input_selections = []
            for span_input_selections_type_0_item_data in self.span_input_selections:
                span_input_selections_type_0_item = span_input_selections_type_0_item_data.to_dict()
                span_input_selections.append(span_input_selections_type_0_item)

        else:
            span_input_selections = self.span_input_selections

        require_matching_span = self.require_matching_span

        child_span_filters: None | Unset | list[dict[str, Any]]
        if isinstance(self.child_span_filters, Unset):
            child_span_filters = UNSET
        elif isinstance(self.child_span_filters, list):
            child_span_filters = []
            for child_span_filters_type_0_item_data in self.child_span_filters:
                child_span_filters_type_0_item: dict[str, Any]
                if isinstance(child_span_filters_type_0_item_data, NodeNameFilter | MetadataFilter):
                    child_span_filters_type_0_item = child_span_filters_type_0_item_data.to_dict()
                else:
                    child_span_filters_type_0_item = child_span_filters_type_0_item_data.to_dict()

                child_span_filters.append(child_span_filters_type_0_item)

        else:
            child_span_filters = self.child_span_filters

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

        roll_up_config: None | Unset | dict[str, Any]
        if isinstance(self.roll_up_config, Unset):
            roll_up_config = UNSET
        elif isinstance(self.roll_up_config, BaseMetricRollUpConfigDB):
            roll_up_config = self.roll_up_config.to_dict()
        else:
            roll_up_config = self.roll_up_config

        score_type: None | Unset | str
        score_type = UNSET if isinstance(self.score_type, Unset) else self.score_type

        model_type: None | Unset | str
        if isinstance(self.model_type, Unset):
            model_type = UNSET
        elif isinstance(self.model_type, ModelType):
            model_type = self.model_type.value
        else:
            model_type = self.model_type

        invocation: None | Unset | dict[str, Any]
        if isinstance(self.invocation, Unset):
            invocation = UNSET
        elif isinstance(self.invocation, ScorerInvocationConfig):
            invocation = self.invocation.to_dict()
        else:
            invocation = self.invocation

        chainpoll_template: None | Unset | dict[str, Any]
        if isinstance(self.chainpoll_template, Unset):
            chainpoll_template = UNSET
        elif isinstance(self.chainpoll_template, ChainPollTemplate):
            chainpoll_template = self.chainpoll_template.to_dict()
        else:
            chainpoll_template = self.chainpoll_template

        metric_name: None | Unset | str
        metric_name = UNSET if isinstance(self.metric_name, Unset) else self.metric_name

        scorer_path_name: None | Unset | str
        scorer_path_name = UNSET if isinstance(self.scorer_path_name, Unset) else self.scorer_path_name

        user_code: None | Unset | str
        user_code = UNSET if isinstance(self.user_code, Unset) else self.user_code

        registered_scorer_id: None | Unset | str
        registered_scorer_id = UNSET if isinstance(self.registered_scorer_id, Unset) else self.registered_scorer_id

        model_alias: None | Unset | str
        model_alias = UNSET if isinstance(self.model_alias, Unset) else self.model_alias

        ground_truth = self.ground_truth

        requires_tools_in_llm_span = self.requires_tools_in_llm_span

        default_model_alias: None | Unset | str
        default_model_alias = UNSET if isinstance(self.default_model_alias, Unset) else self.default_model_alias

        roll_up_strategy: None | Unset | str
        if isinstance(self.roll_up_strategy, Unset):
            roll_up_strategy = UNSET
        elif isinstance(self.roll_up_strategy, RollUpStrategy):
            roll_up_strategy = self.roll_up_strategy.value
        else:
            roll_up_strategy = self.roll_up_strategy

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

        instruction: None | Unset | str
        instruction = UNSET if isinstance(self.instruction, Unset) else self.instruction

        adapter: None | Unset | str
        adapter = UNSET if isinstance(self.adapter, Unset) else self.adapter

        threshold = self.threshold

        prompt: None | Unset | str
        prompt = UNSET if isinstance(self.prompt, Unset) else self.prompt

        lora_task_id: None | Unset | int
        lora_task_id = UNSET if isinstance(self.lora_task_id, Unset) else self.lora_task_id

        lora_weights_path: None | Unset | str
        lora_weights_path = UNSET if isinstance(self.lora_weights_path, Unset) else self.lora_weights_path

        luna_input_type: None | Unset | str
        if isinstance(self.luna_input_type, Unset):
            luna_input_type = UNSET
        elif isinstance(self.luna_input_type, LunaInputTypeEnum):
            luna_input_type = self.luna_input_type.value
        else:
            luna_input_type = self.luna_input_type

        luna_output_type: None | Unset | str
        if isinstance(self.luna_output_type, Unset):
            luna_output_type = UNSET
        elif isinstance(self.luna_output_type, LunaOutputTypeEnum):
            luna_output_type = self.luna_output_type.value
        else:
            luna_output_type = self.luna_output_type

        class_name_to_vocab_ix: None | Unset | dict[str, Any]
        if isinstance(self.class_name_to_vocab_ix, Unset):
            class_name_to_vocab_ix = UNSET
        elif isinstance(
            self.class_name_to_vocab_ix,
            RuntimeScorerConfigClassNameToVocabIxType0 | RuntimeScorerConfigClassNameToVocabIxType1,
        ):
            class_name_to_vocab_ix = self.class_name_to_vocab_ix.to_dict()
        else:
            class_name_to_vocab_ix = self.class_name_to_vocab_ix

        decision_question: None | Unset | str
        decision_question = UNSET if isinstance(self.decision_question, Unset) else self.decision_question

        decision_answer_options: None | Unset | dict[str, Any] | list[dict[str, Any]] | list[str]
        if isinstance(self.decision_answer_options, Unset):
            decision_answer_options = UNSET
        elif isinstance(self.decision_answer_options, list):
            decision_answer_options = self.decision_answer_options

        elif isinstance(self.decision_answer_options, list):
            decision_answer_options = []
            for decision_answer_options_type_1_item_data in self.decision_answer_options:
                decision_answer_options_type_1_item = decision_answer_options_type_1_item_data.to_dict()
                decision_answer_options.append(decision_answer_options_type_1_item)

        elif isinstance(self.decision_answer_options, list):
            decision_answer_options = []
            for decision_answer_options_type_2_item_data in self.decision_answer_options:
                decision_answer_options_type_2_item = decision_answer_options_type_2_item_data.to_dict()
                decision_answer_options.append(decision_answer_options_type_2_item)

        elif isinstance(self.decision_answer_options, DecisionBooleanCriteria):
            decision_answer_options = self.decision_answer_options.to_dict()
        else:
            decision_answer_options = self.decision_answer_options

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({"id": id})
        if scorer_version_id is not UNSET:
            field_dict["scorer_version_id"] = scorer_version_id
        if filters is not UNSET:
            field_dict["filters"] = filters
        if roll_up_method is not UNSET:
            field_dict["roll_up_method"] = roll_up_method
        if name is not UNSET:
            field_dict["name"] = name
        if scorer_type is not UNSET:
            field_dict["scorer_type"] = scorer_type
        if model_name is not UNSET:
            field_dict["model_name"] = model_name
        if num_judges is not UNSET:
            field_dict["num_judges"] = num_judges
        if scorer_version is not UNSET:
            field_dict["scorer_version"] = scorer_version
        if scoreable_node_types is not UNSET:
            field_dict["scoreable_node_types"] = scoreable_node_types
        if cot_enabled is not UNSET:
            field_dict["cot_enabled"] = cot_enabled
        if output_type is not UNSET:
            field_dict["output_type"] = output_type
        if input_type is not UNSET:
            field_dict["input_type"] = input_type
        if metadata_selection is not UNSET:
            field_dict["metadata_selection"] = metadata_selection
        if span_input_selections is not UNSET:
            field_dict["span_input_selections"] = span_input_selections
        if require_matching_span is not UNSET:
            field_dict["require_matching_span"] = require_matching_span
        if child_span_filters is not UNSET:
            field_dict["child_span_filters"] = child_span_filters
        if multimodal_capabilities is not UNSET:
            field_dict["multimodal_capabilities"] = multimodal_capabilities
        if roll_up_config is not UNSET:
            field_dict["roll_up_config"] = roll_up_config
        if score_type is not UNSET:
            field_dict["score_type"] = score_type
        if model_type is not UNSET:
            field_dict["model_type"] = model_type
        if invocation is not UNSET:
            field_dict["invocation"] = invocation
        if chainpoll_template is not UNSET:
            field_dict["chainpoll_template"] = chainpoll_template
        if metric_name is not UNSET:
            field_dict["metric_name"] = metric_name
        if scorer_path_name is not UNSET:
            field_dict["scorer_path_name"] = scorer_path_name
        if user_code is not UNSET:
            field_dict["user_code"] = user_code
        if registered_scorer_id is not UNSET:
            field_dict["registered_scorer_id"] = registered_scorer_id
        if model_alias is not UNSET:
            field_dict["model_alias"] = model_alias
        if ground_truth is not UNSET:
            field_dict["ground_truth"] = ground_truth
        if requires_tools_in_llm_span is not UNSET:
            field_dict["requires_tools_in_llm_span"] = requires_tools_in_llm_span
        if default_model_alias is not UNSET:
            field_dict["default_model_alias"] = default_model_alias
        if roll_up_strategy is not UNSET:
            field_dict["roll_up_strategy"] = roll_up_strategy
        if required_scorers is not UNSET:
            field_dict["required_scorers"] = required_scorers
        if required_metric_ids is not UNSET:
            field_dict["required_metric_ids"] = required_metric_ids
        if instruction is not UNSET:
            field_dict["instruction"] = instruction
        if adapter is not UNSET:
            field_dict["adapter"] = adapter
        if threshold is not UNSET:
            field_dict["threshold"] = threshold
        if prompt is not UNSET:
            field_dict["prompt"] = prompt
        if lora_task_id is not UNSET:
            field_dict["lora_task_id"] = lora_task_id
        if lora_weights_path is not UNSET:
            field_dict["lora_weights_path"] = lora_weights_path
        if luna_input_type is not UNSET:
            field_dict["luna_input_type"] = luna_input_type
        if luna_output_type is not UNSET:
            field_dict["luna_output_type"] = luna_output_type
        if class_name_to_vocab_ix is not UNSET:
            field_dict["class_name_to_vocab_ix"] = class_name_to_vocab_ix
        if decision_question is not UNSET:
            field_dict["decision_question"] = decision_question
        if decision_answer_options is not UNSET:
            field_dict["decision_answer_options"] = decision_answer_options

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.base_metric_roll_up_config_db import BaseMetricRollUpConfigDB
        from ..models.base_scorer_version_db import BaseScorerVersionDB
        from ..models.chain_poll_template import ChainPollTemplate
        from ..models.decision_boolean_criteria import DecisionBooleanCriteria
        from ..models.decision_choice import DecisionChoice
        from ..models.decision_level import DecisionLevel
        from ..models.metadata_filter import MetadataFilter
        from ..models.modality_filter import ModalityFilter
        from ..models.node_name_filter import NodeNameFilter
        from ..models.runtime_scorer_config_class_name_to_vocab_ix_type_0 import (
            RuntimeScorerConfigClassNameToVocabIxType0,
        )
        from ..models.runtime_scorer_config_class_name_to_vocab_ix_type_1 import (
            RuntimeScorerConfigClassNameToVocabIxType1,
        )
        from ..models.scorer_invocation_config import ScorerInvocationConfig
        from ..models.scorer_metadata_selection import ScorerMetadataSelection
        from ..models.span_input_selection import SpanInputSelection

        d = dict(src_dict)
        id = d.pop("id")

        def _parse_scorer_version_id(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        scorer_version_id = _parse_scorer_version_id(d.pop("scorer_version_id", UNSET))

        def _parse_filters(
            data: object,
        ) -> None | Unset | list[Union["MetadataFilter", "ModalityFilter", "NodeNameFilter"]]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                filters_type_0 = []
                _filters_type_0 = data
                for filters_type_0_item_data in _filters_type_0:

                    def _parse_filters_type_0_item(
                        data: object,
                    ) -> Union["MetadataFilter", "ModalityFilter", "NodeNameFilter"]:
                        try:
                            if not isinstance(data, dict):
                                raise TypeError()
                            return NodeNameFilter.from_dict(data)

                        except:  # noqa: E722
                            pass
                        try:
                            if not isinstance(data, dict):
                                raise TypeError()
                            return MetadataFilter.from_dict(data)

                        except:  # noqa: E722
                            pass
                        if not isinstance(data, dict):
                            raise TypeError()
                        return ModalityFilter.from_dict(data)

                    filters_type_0_item = _parse_filters_type_0_item(filters_type_0_item_data)

                    filters_type_0.append(filters_type_0_item)

                return filters_type_0
            except:  # noqa: E722
                pass
            return cast(None | Unset | list[Union["MetadataFilter", "ModalityFilter", "NodeNameFilter"]], data)

        filters = _parse_filters(d.pop("filters", UNSET))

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

        def _parse_name(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_scorer_type(data: object) -> None | ScorerTypes | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                return ScorerTypes(data)

            except:  # noqa: E722
                pass
            return cast(None | ScorerTypes | Unset, data)

        scorer_type = _parse_scorer_type(d.pop("scorer_type", UNSET))

        def _parse_model_name(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        model_name = _parse_model_name(d.pop("model_name", UNSET))

        def _parse_num_judges(data: object) -> None | Unset | int:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | int, data)

        num_judges = _parse_num_judges(d.pop("num_judges", UNSET))

        def _parse_scorer_version(data: object) -> Union["BaseScorerVersionDB", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return BaseScorerVersionDB.from_dict(data)

            except:  # noqa: E722
                pass
            return cast(Union["BaseScorerVersionDB", None, Unset], data)

        scorer_version = _parse_scorer_version(d.pop("scorer_version", UNSET))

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

        def _parse_cot_enabled(data: object) -> None | Unset | bool:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | bool, data)

        cot_enabled = _parse_cot_enabled(d.pop("cot_enabled", UNSET))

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

        def _parse_metadata_selection(data: object) -> Union["ScorerMetadataSelection", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return ScorerMetadataSelection.from_dict(data)

            except:  # noqa: E722
                pass
            return cast(Union["ScorerMetadataSelection", None, Unset], data)

        metadata_selection = _parse_metadata_selection(d.pop("metadata_selection", UNSET))

        def _parse_span_input_selections(data: object) -> None | Unset | list["SpanInputSelection"]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                span_input_selections_type_0 = []
                _span_input_selections_type_0 = data
                for span_input_selections_type_0_item_data in _span_input_selections_type_0:
                    span_input_selections_type_0_item = SpanInputSelection.from_dict(
                        span_input_selections_type_0_item_data
                    )

                    span_input_selections_type_0.append(span_input_selections_type_0_item)

                return span_input_selections_type_0
            except:  # noqa: E722
                pass
            return cast(None | Unset | list["SpanInputSelection"], data)

        span_input_selections = _parse_span_input_selections(d.pop("span_input_selections", UNSET))

        require_matching_span = d.pop("require_matching_span", UNSET)

        def _parse_child_span_filters(
            data: object,
        ) -> None | Unset | list[Union["MetadataFilter", "ModalityFilter", "NodeNameFilter"]]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                child_span_filters_type_0 = []
                _child_span_filters_type_0 = data
                for child_span_filters_type_0_item_data in _child_span_filters_type_0:

                    def _parse_child_span_filters_type_0_item(
                        data: object,
                    ) -> Union["MetadataFilter", "ModalityFilter", "NodeNameFilter"]:
                        try:
                            if not isinstance(data, dict):
                                raise TypeError()
                            return NodeNameFilter.from_dict(data)

                        except:  # noqa: E722
                            pass
                        try:
                            if not isinstance(data, dict):
                                raise TypeError()
                            return MetadataFilter.from_dict(data)

                        except:  # noqa: E722
                            pass
                        if not isinstance(data, dict):
                            raise TypeError()
                        return ModalityFilter.from_dict(data)

                    child_span_filters_type_0_item = _parse_child_span_filters_type_0_item(
                        child_span_filters_type_0_item_data
                    )

                    child_span_filters_type_0.append(child_span_filters_type_0_item)

                return child_span_filters_type_0
            except:  # noqa: E722
                pass
            return cast(None | Unset | list[Union["MetadataFilter", "ModalityFilter", "NodeNameFilter"]], data)

        child_span_filters = _parse_child_span_filters(d.pop("child_span_filters", UNSET))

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

        def _parse_score_type(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        score_type = _parse_score_type(d.pop("score_type", UNSET))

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

        def _parse_chainpoll_template(data: object) -> Union["ChainPollTemplate", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return ChainPollTemplate.from_dict(data)

            except:  # noqa: E722
                pass
            return cast(Union["ChainPollTemplate", None, Unset], data)

        chainpoll_template = _parse_chainpoll_template(d.pop("chainpoll_template", UNSET))

        def _parse_metric_name(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        metric_name = _parse_metric_name(d.pop("metric_name", UNSET))

        def _parse_scorer_path_name(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        scorer_path_name = _parse_scorer_path_name(d.pop("scorer_path_name", UNSET))

        def _parse_user_code(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        user_code = _parse_user_code(d.pop("user_code", UNSET))

        def _parse_registered_scorer_id(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        registered_scorer_id = _parse_registered_scorer_id(d.pop("registered_scorer_id", UNSET))

        def _parse_model_alias(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        model_alias = _parse_model_alias(d.pop("model_alias", UNSET))

        ground_truth = d.pop("ground_truth", UNSET)

        requires_tools_in_llm_span = d.pop("requires_tools_in_llm_span", UNSET)

        def _parse_default_model_alias(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        default_model_alias = _parse_default_model_alias(d.pop("default_model_alias", UNSET))

        def _parse_roll_up_strategy(data: object) -> None | RollUpStrategy | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                return RollUpStrategy(data)

            except:  # noqa: E722
                pass
            return cast(None | RollUpStrategy | Unset, data)

        roll_up_strategy = _parse_roll_up_strategy(d.pop("roll_up_strategy", UNSET))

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

        def _parse_instruction(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        instruction = _parse_instruction(d.pop("instruction", UNSET))

        def _parse_adapter(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        adapter = _parse_adapter(d.pop("adapter", UNSET))

        threshold = d.pop("threshold", UNSET)

        def _parse_prompt(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        prompt = _parse_prompt(d.pop("prompt", UNSET))

        def _parse_lora_task_id(data: object) -> None | Unset | int:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | int, data)

        lora_task_id = _parse_lora_task_id(d.pop("lora_task_id", UNSET))

        def _parse_lora_weights_path(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        lora_weights_path = _parse_lora_weights_path(d.pop("lora_weights_path", UNSET))

        def _parse_luna_input_type(data: object) -> LunaInputTypeEnum | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                return LunaInputTypeEnum(data)

            except:  # noqa: E722
                pass
            return cast(LunaInputTypeEnum | None | Unset, data)

        luna_input_type = _parse_luna_input_type(d.pop("luna_input_type", UNSET))

        def _parse_luna_output_type(data: object) -> LunaOutputTypeEnum | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                return LunaOutputTypeEnum(data)

            except:  # noqa: E722
                pass
            return cast(LunaOutputTypeEnum | None | Unset, data)

        luna_output_type = _parse_luna_output_type(d.pop("luna_output_type", UNSET))

        def _parse_class_name_to_vocab_ix(
            data: object,
        ) -> Union[
            "RuntimeScorerConfigClassNameToVocabIxType0", "RuntimeScorerConfigClassNameToVocabIxType1", None, Unset
        ]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return RuntimeScorerConfigClassNameToVocabIxType0.from_dict(data)

            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return RuntimeScorerConfigClassNameToVocabIxType1.from_dict(data)

            except:  # noqa: E722
                pass
            return cast(
                Union[
                    "RuntimeScorerConfigClassNameToVocabIxType0",
                    "RuntimeScorerConfigClassNameToVocabIxType1",
                    None,
                    Unset,
                ],
                data,
            )

        class_name_to_vocab_ix = _parse_class_name_to_vocab_ix(d.pop("class_name_to_vocab_ix", UNSET))

        def _parse_decision_question(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        decision_question = _parse_decision_question(d.pop("decision_question", UNSET))

        def _parse_decision_answer_options(
            data: object,
        ) -> Union["DecisionBooleanCriteria", None, Unset, list["DecisionChoice"], list["DecisionLevel"], list[str]]:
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
            try:
                if not isinstance(data, list):
                    raise TypeError()
                decision_answer_options_type_1 = []
                _decision_answer_options_type_1 = data
                for decision_answer_options_type_1_item_data in _decision_answer_options_type_1:
                    decision_answer_options_type_1_item = DecisionChoice.from_dict(
                        decision_answer_options_type_1_item_data
                    )

                    decision_answer_options_type_1.append(decision_answer_options_type_1_item)

                return decision_answer_options_type_1
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, list):
                    raise TypeError()
                decision_answer_options_type_2 = []
                _decision_answer_options_type_2 = data
                for decision_answer_options_type_2_item_data in _decision_answer_options_type_2:
                    decision_answer_options_type_2_item = DecisionLevel.from_dict(
                        decision_answer_options_type_2_item_data
                    )

                    decision_answer_options_type_2.append(decision_answer_options_type_2_item)

                return decision_answer_options_type_2
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return DecisionBooleanCriteria.from_dict(data)

            except:  # noqa: E722
                pass
            return cast(
                Union["DecisionBooleanCriteria", None, Unset, list["DecisionChoice"], list["DecisionLevel"], list[str]],
                data,
            )

        decision_answer_options = _parse_decision_answer_options(d.pop("decision_answer_options", UNSET))

        runtime_scorer_config = cls(
            id=id,
            scorer_version_id=scorer_version_id,
            filters=filters,
            roll_up_method=roll_up_method,
            name=name,
            scorer_type=scorer_type,
            model_name=model_name,
            num_judges=num_judges,
            scorer_version=scorer_version,
            scoreable_node_types=scoreable_node_types,
            cot_enabled=cot_enabled,
            output_type=output_type,
            input_type=input_type,
            metadata_selection=metadata_selection,
            span_input_selections=span_input_selections,
            require_matching_span=require_matching_span,
            child_span_filters=child_span_filters,
            multimodal_capabilities=multimodal_capabilities,
            roll_up_config=roll_up_config,
            score_type=score_type,
            model_type=model_type,
            invocation=invocation,
            chainpoll_template=chainpoll_template,
            metric_name=metric_name,
            scorer_path_name=scorer_path_name,
            user_code=user_code,
            registered_scorer_id=registered_scorer_id,
            model_alias=model_alias,
            ground_truth=ground_truth,
            requires_tools_in_llm_span=requires_tools_in_llm_span,
            default_model_alias=default_model_alias,
            roll_up_strategy=roll_up_strategy,
            required_scorers=required_scorers,
            required_metric_ids=required_metric_ids,
            instruction=instruction,
            adapter=adapter,
            threshold=threshold,
            prompt=prompt,
            lora_task_id=lora_task_id,
            lora_weights_path=lora_weights_path,
            luna_input_type=luna_input_type,
            luna_output_type=luna_output_type,
            class_name_to_vocab_ix=class_name_to_vocab_ix,
            decision_question=decision_question,
            decision_answer_options=decision_answer_options,
        )

        runtime_scorer_config.additional_properties = d
        return runtime_scorer_config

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
