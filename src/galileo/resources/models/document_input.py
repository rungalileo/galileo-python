from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.document_input_metadata import DocumentInputMetadata


T = TypeVar("T", bound="DocumentInput")


@_attrs_define
class DocumentInput:
    """
    Attributes
    ----------
        page_content (str): Content of the document.
        metadata (Union[Unset, DocumentInputMetadata]):
    """

    page_content: str
    metadata: Union[Unset, "DocumentInputMetadata"] = UNSET

    def to_dict(self) -> dict[str, Any]:
        page_content = self.page_content

        metadata: Unset | dict[str, Any] = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({"page_content": page_content})
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.document_input_metadata import DocumentInputMetadata

        d = dict(src_dict)
        page_content = d.pop("page_content")

        _metadata = d.pop("metadata", UNSET)
        metadata: Unset | DocumentInputMetadata
        metadata = UNSET if isinstance(_metadata, Unset) else DocumentInputMetadata.from_dict(_metadata)

        return cls(page_content=page_content, metadata=metadata)
