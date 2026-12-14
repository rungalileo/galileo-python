from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.input_type_enum import InputTypeEnum
from ..models.output_type_enum import OutputTypeEnum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.metadata_filter import MetadataFilter
    from ..models.modality_filter import ModalityFilter
    from ..models.node_name_filter import NodeNameFilter
    from ..models.scorer_invocation_config import ScorerInvocationConfig
    from ..models.scorer_metadata_selection import ScorerMetadataSelection
    from ..models.span_input_selection_request import SpanInputSelectionRequest


T = TypeVar("T", bound="ScorerDefaultsRequest")


@_attrs_define
class ScorerDefaultsRequest:
    """Apply span selection limits to new settings while allowing stored defaults to load.

    Attributes
    ----------
        model_name (Union[None, Unset, str]):
        num_judges (Union[None, Unset, int]):
        filters (Union[None, Unset, list[Union['MetadataFilter', 'ModalityFilter', 'NodeNameFilter']]]): List of filters
            to apply to the scorer.
        child_span_filters (Union[None, Unset, list[Union['MetadataFilter', 'ModalityFilter', 'NodeNameFilter']]]):
            Filters applied to descendants of the trace.
        scoreable_node_types (Union[None, Unset, list[str]]): List of node types that can be scored by this scorer.
            Defaults to llm/chat.
        cot_enabled (Union[None, Unset, bool]): Whether to enable chain of thought for this scorer. Defaults to False
            for llm scorers.
        output_type (Union[None, OutputTypeEnum, Unset]): What type of output to use for model-based scorers (boolean,
            categorical, etc.).
        input_type (Union[InputTypeEnum, None, Unset]): What type of input to use for model-based scorers
            (sessions_normalized, trace_io_only, etc..).
        metadata_selection (Union['ScorerMetadataSelection', None, Unset]):
        span_input_selections (Union[None, Unset, list['SpanInputSelectionRequest']]):
        require_matching_span (Union[Unset, bool]): For trace scorers with named span selections, require a matching
            child span. Default: False.
        invocation (Union['ScorerInvocationConfig', None, Unset]): Deprecated compatibility location for direct-
            invocation metadata. Use ScorerInfo.invocation or BaseScorerDB.invocation instead.
    """

    model_name: None | Unset | str = UNSET
    num_judges: None | Unset | int = UNSET
    filters: None | Unset | list[Union["MetadataFilter", "ModalityFilter", "NodeNameFilter"]] = UNSET
    child_span_filters: None | Unset | list[Union["MetadataFilter", "ModalityFilter", "NodeNameFilter"]] = UNSET
    scoreable_node_types: None | Unset | list[str] = UNSET
    cot_enabled: None | Unset | bool = UNSET
    output_type: None | OutputTypeEnum | Unset = UNSET
    input_type: InputTypeEnum | None | Unset = UNSET
    metadata_selection: Union["ScorerMetadataSelection", None, Unset] = UNSET
    span_input_selections: None | Unset | list["SpanInputSelectionRequest"] = UNSET
    require_matching_span: Unset | bool = False
    invocation: Union["ScorerInvocationConfig", None, Unset] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.metadata_filter import MetadataFilter
        from ..models.node_name_filter import NodeNameFilter
        from ..models.scorer_invocation_config import ScorerInvocationConfig
        from ..models.scorer_metadata_selection import ScorerMetadataSelection

        model_name: None | Unset | str
        model_name = UNSET if isinstance(self.model_name, Unset) else self.model_name

        num_judges: None | Unset | int
        num_judges = UNSET if isinstance(self.num_judges, Unset) else self.num_judges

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

        invocation: None | Unset | dict[str, Any]
        if isinstance(self.invocation, Unset):
            invocation = UNSET
        elif isinstance(self.invocation, ScorerInvocationConfig):
            invocation = self.invocation.to_dict()
        else:
            invocation = self.invocation

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if model_name is not UNSET:
            field_dict["model_name"] = model_name
        if num_judges is not UNSET:
            field_dict["num_judges"] = num_judges
        if filters is not UNSET:
            field_dict["filters"] = filters
        if child_span_filters is not UNSET:
            field_dict["child_span_filters"] = child_span_filters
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
        if invocation is not UNSET:
            field_dict["invocation"] = invocation

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata_filter import MetadataFilter
        from ..models.modality_filter import ModalityFilter
        from ..models.node_name_filter import NodeNameFilter
        from ..models.scorer_invocation_config import ScorerInvocationConfig
        from ..models.scorer_metadata_selection import ScorerMetadataSelection
        from ..models.span_input_selection_request import SpanInputSelectionRequest

        d = dict(src_dict)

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

        def _parse_span_input_selections(data: object) -> None | Unset | list["SpanInputSelectionRequest"]:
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
                    span_input_selections_type_0_item = SpanInputSelectionRequest.from_dict(
                        span_input_selections_type_0_item_data
                    )

                    span_input_selections_type_0.append(span_input_selections_type_0_item)

                return span_input_selections_type_0
            except:  # noqa: E722
                pass
            return cast(None | Unset | list["SpanInputSelectionRequest"], data)

        span_input_selections = _parse_span_input_selections(d.pop("span_input_selections", UNSET))

        require_matching_span = d.pop("require_matching_span", UNSET)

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

        scorer_defaults_request = cls(
            model_name=model_name,
            num_judges=num_judges,
            filters=filters,
            child_span_filters=child_span_filters,
            scoreable_node_types=scoreable_node_types,
            cot_enabled=cot_enabled,
            output_type=output_type,
            input_type=input_type,
            metadata_selection=metadata_selection,
            span_input_selections=span_input_selections,
            require_matching_span=require_matching_span,
            invocation=invocation,
        )

        scorer_defaults_request.additional_properties = d
        return scorer_defaults_request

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
