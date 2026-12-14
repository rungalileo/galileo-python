import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.collaborator_role import CollaboratorRole
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.permission import Permission
    from ..models.project_custom_access_level_summary import ProjectCustomAccessLevelSummary


T = TypeVar("T", bound="ProjectUserCollaborator")


@_attrs_define
class ProjectUserCollaborator:
    """
    Attributes
    ----------
        id (str):
        role (CollaboratorRole):
        created_at (datetime.datetime):
        user_id (str):
        first_name (Union[None, str]):
        last_name (Union[None, str]):
        email (str):
        permissions (Union[Unset, list['Permission']]):
        custom_access_level_id (Union[None, Unset, str]):
        custom_access_level (Union['ProjectCustomAccessLevelSummary', None, Unset]):
    """

    id: str
    role: CollaboratorRole
    created_at: datetime.datetime
    user_id: str
    first_name: None | str
    last_name: None | str
    email: str
    permissions: Unset | list["Permission"] = UNSET
    custom_access_level_id: None | Unset | str = UNSET
    custom_access_level: Union["ProjectCustomAccessLevelSummary", None, Unset] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.project_custom_access_level_summary import ProjectCustomAccessLevelSummary

        id = self.id

        role = self.role.value

        created_at = self.created_at.isoformat()

        user_id = self.user_id

        first_name: None | str
        first_name = self.first_name

        last_name: None | str
        last_name = self.last_name

        email = self.email

        permissions: Unset | list[dict[str, Any]] = UNSET
        if not isinstance(self.permissions, Unset):
            permissions = []
            for permissions_item_data in self.permissions:
                permissions_item = permissions_item_data.to_dict()
                permissions.append(permissions_item)

        custom_access_level_id: None | Unset | str
        if isinstance(self.custom_access_level_id, Unset):
            custom_access_level_id = UNSET
        else:
            custom_access_level_id = self.custom_access_level_id

        custom_access_level: None | Unset | dict[str, Any]
        if isinstance(self.custom_access_level, Unset):
            custom_access_level = UNSET
        elif isinstance(self.custom_access_level, ProjectCustomAccessLevelSummary):
            custom_access_level = self.custom_access_level.to_dict()
        else:
            custom_access_level = self.custom_access_level

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "role": role,
                "created_at": created_at,
                "user_id": user_id,
                "first_name": first_name,
                "last_name": last_name,
                "email": email,
            }
        )
        if permissions is not UNSET:
            field_dict["permissions"] = permissions
        if custom_access_level_id is not UNSET:
            field_dict["custom_access_level_id"] = custom_access_level_id
        if custom_access_level is not UNSET:
            field_dict["custom_access_level"] = custom_access_level

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.permission import Permission
        from ..models.project_custom_access_level_summary import ProjectCustomAccessLevelSummary

        d = dict(src_dict)
        id = d.pop("id")

        role = CollaboratorRole(d.pop("role"))

        created_at = isoparse(d.pop("created_at"))

        user_id = d.pop("user_id")

        def _parse_first_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        first_name = _parse_first_name(d.pop("first_name"))

        def _parse_last_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        last_name = _parse_last_name(d.pop("last_name"))

        email = d.pop("email")

        permissions = []
        _permissions = d.pop("permissions", UNSET)
        for permissions_item_data in _permissions or []:
            permissions_item = Permission.from_dict(permissions_item_data)

            permissions.append(permissions_item)

        def _parse_custom_access_level_id(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        custom_access_level_id = _parse_custom_access_level_id(d.pop("custom_access_level_id", UNSET))

        def _parse_custom_access_level(data: object) -> Union["ProjectCustomAccessLevelSummary", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return ProjectCustomAccessLevelSummary.from_dict(data)

            except:  # noqa: E722
                pass
            return cast(Union["ProjectCustomAccessLevelSummary", None, Unset], data)

        custom_access_level = _parse_custom_access_level(d.pop("custom_access_level", UNSET))

        project_user_collaborator = cls(
            id=id,
            role=role,
            created_at=created_at,
            user_id=user_id,
            first_name=first_name,
            last_name=last_name,
            email=email,
            permissions=permissions,
            custom_access_level_id=custom_access_level_id,
            custom_access_level=custom_access_level,
        )

        project_user_collaborator.additional_properties = d
        return project_user_collaborator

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
