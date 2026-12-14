from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.column_mapping_config import ColumnMappingConfig
    from ..models.column_mapping_mgt_type_0 import ColumnMappingMgtType0


T = TypeVar("T", bound="ColumnMapping")


@_attrs_define
class ColumnMapping:
    """
    Attributes
    ----------
        input_ (Union['ColumnMappingConfig', None, Unset, list[str]]):
        output (Union['ColumnMappingConfig', None, Unset, list[str]]):
        generated_output (Union['ColumnMappingConfig', None, Unset, list[str]]):
        metadata (Union['ColumnMappingConfig', None, Unset, list[str]]):
        label (Union['ColumnMappingConfig', None, Unset, list[str]]):
        evaluator_ground_truth (Union['ColumnMappingConfig', None, Unset, list[str]]):
        tools (Union['ColumnMappingConfig', None, Unset, list[str]]):
        documents (Union['ColumnMappingConfig', None, Unset, list[str]]):
        mgt (Union['ColumnMappingMgtType0', None, Unset]):
    """

    input_: Union["ColumnMappingConfig", None, Unset, list[str]] = UNSET
    output: Union["ColumnMappingConfig", None, Unset, list[str]] = UNSET
    generated_output: Union["ColumnMappingConfig", None, Unset, list[str]] = UNSET
    metadata: Union["ColumnMappingConfig", None, Unset, list[str]] = UNSET
    label: Union["ColumnMappingConfig", None, Unset, list[str]] = UNSET
    evaluator_ground_truth: Union["ColumnMappingConfig", None, Unset, list[str]] = UNSET
    tools: Union["ColumnMappingConfig", None, Unset, list[str]] = UNSET
    documents: Union["ColumnMappingConfig", None, Unset, list[str]] = UNSET
    mgt: Union["ColumnMappingMgtType0", None, Unset] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.column_mapping_config import ColumnMappingConfig
        from ..models.column_mapping_mgt_type_0 import ColumnMappingMgtType0

        input_: None | Unset | dict[str, Any] | list[str]
        if isinstance(self.input_, Unset):
            input_ = UNSET
        elif isinstance(self.input_, ColumnMappingConfig):
            input_ = self.input_.to_dict()
        elif isinstance(self.input_, list):
            input_ = self.input_

        else:
            input_ = self.input_

        output: None | Unset | dict[str, Any] | list[str]
        if isinstance(self.output, Unset):
            output = UNSET
        elif isinstance(self.output, ColumnMappingConfig):
            output = self.output.to_dict()
        elif isinstance(self.output, list):
            output = self.output

        else:
            output = self.output

        generated_output: None | Unset | dict[str, Any] | list[str]
        if isinstance(self.generated_output, Unset):
            generated_output = UNSET
        elif isinstance(self.generated_output, ColumnMappingConfig):
            generated_output = self.generated_output.to_dict()
        elif isinstance(self.generated_output, list):
            generated_output = self.generated_output

        else:
            generated_output = self.generated_output

        metadata: None | Unset | dict[str, Any] | list[str]
        if isinstance(self.metadata, Unset):
            metadata = UNSET
        elif isinstance(self.metadata, ColumnMappingConfig):
            metadata = self.metadata.to_dict()
        elif isinstance(self.metadata, list):
            metadata = self.metadata

        else:
            metadata = self.metadata

        label: None | Unset | dict[str, Any] | list[str]
        if isinstance(self.label, Unset):
            label = UNSET
        elif isinstance(self.label, ColumnMappingConfig):
            label = self.label.to_dict()
        elif isinstance(self.label, list):
            label = self.label

        else:
            label = self.label

        evaluator_ground_truth: None | Unset | dict[str, Any] | list[str]
        if isinstance(self.evaluator_ground_truth, Unset):
            evaluator_ground_truth = UNSET
        elif isinstance(self.evaluator_ground_truth, ColumnMappingConfig):
            evaluator_ground_truth = self.evaluator_ground_truth.to_dict()
        elif isinstance(self.evaluator_ground_truth, list):
            evaluator_ground_truth = self.evaluator_ground_truth

        else:
            evaluator_ground_truth = self.evaluator_ground_truth

        tools: None | Unset | dict[str, Any] | list[str]
        if isinstance(self.tools, Unset):
            tools = UNSET
        elif isinstance(self.tools, ColumnMappingConfig):
            tools = self.tools.to_dict()
        elif isinstance(self.tools, list):
            tools = self.tools

        else:
            tools = self.tools

        documents: None | Unset | dict[str, Any] | list[str]
        if isinstance(self.documents, Unset):
            documents = UNSET
        elif isinstance(self.documents, ColumnMappingConfig):
            documents = self.documents.to_dict()
        elif isinstance(self.documents, list):
            documents = self.documents

        else:
            documents = self.documents

        mgt: None | Unset | dict[str, Any]
        if isinstance(self.mgt, Unset):
            mgt = UNSET
        elif isinstance(self.mgt, ColumnMappingMgtType0):
            mgt = self.mgt.to_dict()
        else:
            mgt = self.mgt

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if input_ is not UNSET:
            field_dict["input"] = input_
        if output is not UNSET:
            field_dict["output"] = output
        if generated_output is not UNSET:
            field_dict["generated_output"] = generated_output
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if label is not UNSET:
            field_dict["label"] = label
        if evaluator_ground_truth is not UNSET:
            field_dict["evaluator_ground_truth"] = evaluator_ground_truth
        if tools is not UNSET:
            field_dict["tools"] = tools
        if documents is not UNSET:
            field_dict["documents"] = documents
        if mgt is not UNSET:
            field_dict["mgt"] = mgt

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.column_mapping_config import ColumnMappingConfig
        from ..models.column_mapping_mgt_type_0 import ColumnMappingMgtType0

        d = dict(src_dict)

        def _parse_input_(data: object) -> Union["ColumnMappingConfig", None, Unset, list[str]]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return ColumnMappingConfig.from_dict(data)

            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, list):
                    raise TypeError()
                return cast(list[str], data)

            except:  # noqa: E722
                pass
            return cast(Union["ColumnMappingConfig", None, Unset, list[str]], data)

        input_ = _parse_input_(d.pop("input", UNSET))

        def _parse_output(data: object) -> Union["ColumnMappingConfig", None, Unset, list[str]]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return ColumnMappingConfig.from_dict(data)

            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, list):
                    raise TypeError()
                return cast(list[str], data)

            except:  # noqa: E722
                pass
            return cast(Union["ColumnMappingConfig", None, Unset, list[str]], data)

        output = _parse_output(d.pop("output", UNSET))

        def _parse_generated_output(data: object) -> Union["ColumnMappingConfig", None, Unset, list[str]]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return ColumnMappingConfig.from_dict(data)

            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, list):
                    raise TypeError()
                return cast(list[str], data)

            except:  # noqa: E722
                pass
            return cast(Union["ColumnMappingConfig", None, Unset, list[str]], data)

        generated_output = _parse_generated_output(d.pop("generated_output", UNSET))

        def _parse_metadata(data: object) -> Union["ColumnMappingConfig", None, Unset, list[str]]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return ColumnMappingConfig.from_dict(data)

            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, list):
                    raise TypeError()
                return cast(list[str], data)

            except:  # noqa: E722
                pass
            return cast(Union["ColumnMappingConfig", None, Unset, list[str]], data)

        metadata = _parse_metadata(d.pop("metadata", UNSET))

        def _parse_label(data: object) -> Union["ColumnMappingConfig", None, Unset, list[str]]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return ColumnMappingConfig.from_dict(data)

            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, list):
                    raise TypeError()
                return cast(list[str], data)

            except:  # noqa: E722
                pass
            return cast(Union["ColumnMappingConfig", None, Unset, list[str]], data)

        label = _parse_label(d.pop("label", UNSET))

        def _parse_evaluator_ground_truth(data: object) -> Union["ColumnMappingConfig", None, Unset, list[str]]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return ColumnMappingConfig.from_dict(data)

            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, list):
                    raise TypeError()
                return cast(list[str], data)

            except:  # noqa: E722
                pass
            return cast(Union["ColumnMappingConfig", None, Unset, list[str]], data)

        evaluator_ground_truth = _parse_evaluator_ground_truth(d.pop("evaluator_ground_truth", UNSET))

        def _parse_tools(data: object) -> Union["ColumnMappingConfig", None, Unset, list[str]]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return ColumnMappingConfig.from_dict(data)

            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, list):
                    raise TypeError()
                return cast(list[str], data)

            except:  # noqa: E722
                pass
            return cast(Union["ColumnMappingConfig", None, Unset, list[str]], data)

        tools = _parse_tools(d.pop("tools", UNSET))

        def _parse_documents(data: object) -> Union["ColumnMappingConfig", None, Unset, list[str]]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return ColumnMappingConfig.from_dict(data)

            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, list):
                    raise TypeError()
                return cast(list[str], data)

            except:  # noqa: E722
                pass
            return cast(Union["ColumnMappingConfig", None, Unset, list[str]], data)

        documents = _parse_documents(d.pop("documents", UNSET))

        def _parse_mgt(data: object) -> Union["ColumnMappingMgtType0", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return ColumnMappingMgtType0.from_dict(data)

            except:  # noqa: E722
                pass
            return cast(Union["ColumnMappingMgtType0", None, Unset], data)

        mgt = _parse_mgt(d.pop("mgt", UNSET))

        column_mapping = cls(
            input_=input_,
            output=output,
            generated_output=generated_output,
            metadata=metadata,
            label=label,
            evaluator_ground_truth=evaluator_ground_truth,
            tools=tools,
            documents=documents,
            mgt=mgt,
        )

        column_mapping.additional_properties = d
        return column_mapping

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
