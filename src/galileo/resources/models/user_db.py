import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.auth_method import AuthMethod
from ..models.user_lifecycle_state import UserLifecycleState
from ..models.user_role import UserRole
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.permission import Permission


T = TypeVar("T", bound="UserDB")


@_attrs_define
class UserDB:
    """
    Attributes
    ----------
        id (str):
        email (str):
        organization_id (str):
        organization_name (str):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        permissions (Union[Unset, list['Permission']]):
        first_name (Union[None, Unset, str]):  Default: ''.
        last_name (Union[None, Unset, str]):  Default: ''.
        auth_method (Union[Unset, AuthMethod]):
        role (Union[Unset, UserRole]):
        email_is_verified (Union[None, Unset, bool]):
        lifecycle_state (Union[Unset, UserLifecycleState]): Retention state, separate from invitation, verification, and
            sign-in status.

            Active identities are neither deactivated nor removed. Deactivated identities retain
            their profile with access revoked. Removed identities have an anonymized live profile.
    """

    id: str
    email: str
    organization_id: str
    organization_name: str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    permissions: Unset | list["Permission"] = UNSET
    first_name: None | Unset | str = ""
    last_name: None | Unset | str = ""
    auth_method: Unset | AuthMethod = UNSET
    role: Unset | UserRole = UNSET
    email_is_verified: None | Unset | bool = UNSET
    lifecycle_state: Unset | UserLifecycleState = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        email = self.email

        organization_id = self.organization_id

        organization_name = self.organization_name

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        permissions: Unset | list[dict[str, Any]] = UNSET
        if not isinstance(self.permissions, Unset):
            permissions = []
            for permissions_item_data in self.permissions:
                permissions_item = permissions_item_data.to_dict()
                permissions.append(permissions_item)

        first_name: None | Unset | str
        first_name = UNSET if isinstance(self.first_name, Unset) else self.first_name

        last_name: None | Unset | str
        last_name = UNSET if isinstance(self.last_name, Unset) else self.last_name

        auth_method: Unset | str = UNSET
        if not isinstance(self.auth_method, Unset):
            auth_method = self.auth_method.value

        role: Unset | str = UNSET
        if not isinstance(self.role, Unset):
            role = self.role.value

        email_is_verified: None | Unset | bool
        email_is_verified = UNSET if isinstance(self.email_is_verified, Unset) else self.email_is_verified

        lifecycle_state: Unset | str = UNSET
        if not isinstance(self.lifecycle_state, Unset):
            lifecycle_state = self.lifecycle_state.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "email": email,
                "organization_id": organization_id,
                "organization_name": organization_name,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if permissions is not UNSET:
            field_dict["permissions"] = permissions
        if first_name is not UNSET:
            field_dict["first_name"] = first_name
        if last_name is not UNSET:
            field_dict["last_name"] = last_name
        if auth_method is not UNSET:
            field_dict["auth_method"] = auth_method
        if role is not UNSET:
            field_dict["role"] = role
        if email_is_verified is not UNSET:
            field_dict["email_is_verified"] = email_is_verified
        if lifecycle_state is not UNSET:
            field_dict["lifecycle_state"] = lifecycle_state

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.permission import Permission

        d = dict(src_dict)
        id = d.pop("id")

        email = d.pop("email")

        organization_id = d.pop("organization_id")

        organization_name = d.pop("organization_name")

        created_at = isoparse(d.pop("created_at"))

        updated_at = isoparse(d.pop("updated_at"))

        permissions = []
        _permissions = d.pop("permissions", UNSET)
        for permissions_item_data in _permissions or []:
            permissions_item = Permission.from_dict(permissions_item_data)

            permissions.append(permissions_item)

        def _parse_first_name(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        first_name = _parse_first_name(d.pop("first_name", UNSET))

        def _parse_last_name(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        last_name = _parse_last_name(d.pop("last_name", UNSET))

        _auth_method = d.pop("auth_method", UNSET)
        auth_method: Unset | AuthMethod
        auth_method = UNSET if isinstance(_auth_method, Unset) else AuthMethod(_auth_method)

        _role = d.pop("role", UNSET)
        role: Unset | UserRole
        role = UNSET if isinstance(_role, Unset) else UserRole(_role)

        def _parse_email_is_verified(data: object) -> None | Unset | bool:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | bool, data)

        email_is_verified = _parse_email_is_verified(d.pop("email_is_verified", UNSET))

        _lifecycle_state = d.pop("lifecycle_state", UNSET)
        lifecycle_state: Unset | UserLifecycleState
        lifecycle_state = UNSET if isinstance(_lifecycle_state, Unset) else UserLifecycleState(_lifecycle_state)

        user_db = cls(
            id=id,
            email=email,
            organization_id=organization_id,
            organization_name=organization_name,
            created_at=created_at,
            updated_at=updated_at,
            permissions=permissions,
            first_name=first_name,
            last_name=last_name,
            auth_method=auth_method,
            role=role,
            email_is_verified=email_is_verified,
            lifecycle_state=lifecycle_state,
        )

        user_db.additional_properties = d
        return user_db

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
