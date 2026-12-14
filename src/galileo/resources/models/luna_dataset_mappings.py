from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.luna_dataset_mappings_mgt import LunaDatasetMappingsMgt
    from ..models.luna_mapping_config import LunaMappingConfig


T = TypeVar("T", bound="LunaDatasetMappings")


@_attrs_define
class LunaDatasetMappings:
    """Semantic mappings shared by preview, validation, and dataset finalization.

    Attributes
    ----------
        input_ (Union['LunaMappingConfig', None, Unset]):
        output (Union['LunaMappingConfig', None, Unset]):
        label (Union['LunaMappingConfig', None, Unset]):
        evaluator_ground_truth (Union['LunaMappingConfig', None, Unset]):
        metadata (Union['LunaMappingConfig', None, Unset]):
        tools (Union['LunaMappingConfig', None, Unset]):
        documents (Union['LunaMappingConfig', None, Unset]):
        mgt (Union[Unset, LunaDatasetMappingsMgt]):
    """

    input_: Union["LunaMappingConfig", None, Unset] = UNSET
    output: Union["LunaMappingConfig", None, Unset] = UNSET
    label: Union["LunaMappingConfig", None, Unset] = UNSET
    evaluator_ground_truth: Union["LunaMappingConfig", None, Unset] = UNSET
    metadata: Union["LunaMappingConfig", None, Unset] = UNSET
    tools: Union["LunaMappingConfig", None, Unset] = UNSET
    documents: Union["LunaMappingConfig", None, Unset] = UNSET
    mgt: Union[Unset, "LunaDatasetMappingsMgt"] = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.luna_mapping_config import LunaMappingConfig

        input_: None | Unset | dict[str, Any]
        if isinstance(self.input_, Unset):
            input_ = UNSET
        elif isinstance(self.input_, LunaMappingConfig):
            input_ = self.input_.to_dict()
        else:
            input_ = self.input_

        output: None | Unset | dict[str, Any]
        if isinstance(self.output, Unset):
            output = UNSET
        elif isinstance(self.output, LunaMappingConfig):
            output = self.output.to_dict()
        else:
            output = self.output

        label: None | Unset | dict[str, Any]
        if isinstance(self.label, Unset):
            label = UNSET
        elif isinstance(self.label, LunaMappingConfig):
            label = self.label.to_dict()
        else:
            label = self.label

        evaluator_ground_truth: None | Unset | dict[str, Any]
        if isinstance(self.evaluator_ground_truth, Unset):
            evaluator_ground_truth = UNSET
        elif isinstance(self.evaluator_ground_truth, LunaMappingConfig):
            evaluator_ground_truth = self.evaluator_ground_truth.to_dict()
        else:
            evaluator_ground_truth = self.evaluator_ground_truth

        metadata: None | Unset | dict[str, Any]
        if isinstance(self.metadata, Unset):
            metadata = UNSET
        elif isinstance(self.metadata, LunaMappingConfig):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata

        tools: None | Unset | dict[str, Any]
        if isinstance(self.tools, Unset):
            tools = UNSET
        elif isinstance(self.tools, LunaMappingConfig):
            tools = self.tools.to_dict()
        else:
            tools = self.tools

        documents: None | Unset | dict[str, Any]
        if isinstance(self.documents, Unset):
            documents = UNSET
        elif isinstance(self.documents, LunaMappingConfig):
            documents = self.documents.to_dict()
        else:
            documents = self.documents

        mgt: Unset | dict[str, Any] = UNSET
        if not isinstance(self.mgt, Unset):
            mgt = self.mgt.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if input_ is not UNSET:
            field_dict["input"] = input_
        if output is not UNSET:
            field_dict["output"] = output
        if label is not UNSET:
            field_dict["label"] = label
        if evaluator_ground_truth is not UNSET:
            field_dict["evaluator_ground_truth"] = evaluator_ground_truth
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if tools is not UNSET:
            field_dict["tools"] = tools
        if documents is not UNSET:
            field_dict["documents"] = documents
        if mgt is not UNSET:
            field_dict["mgt"] = mgt

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.luna_dataset_mappings_mgt import LunaDatasetMappingsMgt
        from ..models.luna_mapping_config import LunaMappingConfig

        d = dict(src_dict)

        def _parse_input_(data: object) -> Union["LunaMappingConfig", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return LunaMappingConfig.from_dict(data)

            except:  # noqa: E722
                pass
            return cast(Union["LunaMappingConfig", None, Unset], data)

        input_ = _parse_input_(d.pop("input", UNSET))

        def _parse_output(data: object) -> Union["LunaMappingConfig", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return LunaMappingConfig.from_dict(data)

            except:  # noqa: E722
                pass
            return cast(Union["LunaMappingConfig", None, Unset], data)

        output = _parse_output(d.pop("output", UNSET))

        def _parse_label(data: object) -> Union["LunaMappingConfig", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return LunaMappingConfig.from_dict(data)

            except:  # noqa: E722
                pass
            return cast(Union["LunaMappingConfig", None, Unset], data)

        label = _parse_label(d.pop("label", UNSET))

        def _parse_evaluator_ground_truth(data: object) -> Union["LunaMappingConfig", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return LunaMappingConfig.from_dict(data)

            except:  # noqa: E722
                pass
            return cast(Union["LunaMappingConfig", None, Unset], data)

        evaluator_ground_truth = _parse_evaluator_ground_truth(d.pop("evaluator_ground_truth", UNSET))

        def _parse_metadata(data: object) -> Union["LunaMappingConfig", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return LunaMappingConfig.from_dict(data)

            except:  # noqa: E722
                pass
            return cast(Union["LunaMappingConfig", None, Unset], data)

        metadata = _parse_metadata(d.pop("metadata", UNSET))

        def _parse_tools(data: object) -> Union["LunaMappingConfig", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return LunaMappingConfig.from_dict(data)

            except:  # noqa: E722
                pass
            return cast(Union["LunaMappingConfig", None, Unset], data)

        tools = _parse_tools(d.pop("tools", UNSET))

        def _parse_documents(data: object) -> Union["LunaMappingConfig", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return LunaMappingConfig.from_dict(data)

            except:  # noqa: E722
                pass
            return cast(Union["LunaMappingConfig", None, Unset], data)

        documents = _parse_documents(d.pop("documents", UNSET))

        _mgt = d.pop("mgt", UNSET)
        mgt: Unset | LunaDatasetMappingsMgt
        mgt = UNSET if isinstance(_mgt, Unset) else LunaDatasetMappingsMgt.from_dict(_mgt)

        return cls(
            input_=input_,
            output=output,
            label=label,
            evaluator_ground_truth=evaluator_ground_truth,
            metadata=metadata,
            tools=tools,
            documents=documents,
            mgt=mgt,
        )
