from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.environment_tier import EnvironmentTier
from ..types import UNSET, Unset

T = TypeVar("T", bound="ScorerEnvironment")


@_attrs_define
class ScorerEnvironment:
    """Which execution environment the validated scorer was classified into.

    Produced by the runners validation job, which resolves the scorer's
    dependencies against the standard environment using the same uv binary and
    package index the executor installs from. Absent when the deployment has
    no standard environment configured, which is the default.

    The API does **not** trust the copy a client posts back at save time; it
    re-reads this from the stored task result. The fields travel here so the
    runner has somewhere to persist them, not as an input to the save.

    Attributes
    ----------
            tier (EnvironmentTier): Which execution environment serves a scorer version.

                ``standard`` is the platform-curated set baked into the executor image, so
                it has no ``environments`` row -- but it does have a hash, the digest of
                the pin list the image was built from. ``custom`` is resolved on demand and
                gets a content-addressed row plus a warm parent of its own.
            env_hash (str):
            runtime (Union[None, Unset, str]):
            lockfile (Union[None, Unset, str]):
            includes_standard (Union[Unset, bool]):  Default: True.
            hashed_lockfile (Union[None, Unset, str]):
    """

    tier: EnvironmentTier
    env_hash: str
    runtime: None | Unset | str = UNSET
    lockfile: None | Unset | str = UNSET
    includes_standard: Unset | bool = True
    hashed_lockfile: None | Unset | str = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tier = self.tier.value

        env_hash = self.env_hash

        runtime: None | Unset | str
        runtime = UNSET if isinstance(self.runtime, Unset) else self.runtime

        lockfile: None | Unset | str
        lockfile = UNSET if isinstance(self.lockfile, Unset) else self.lockfile

        includes_standard = self.includes_standard

        hashed_lockfile: None | Unset | str
        hashed_lockfile = UNSET if isinstance(self.hashed_lockfile, Unset) else self.hashed_lockfile

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({"tier": tier, "env_hash": env_hash})
        if runtime is not UNSET:
            field_dict["runtime"] = runtime
        if lockfile is not UNSET:
            field_dict["lockfile"] = lockfile
        if includes_standard is not UNSET:
            field_dict["includes_standard"] = includes_standard
        if hashed_lockfile is not UNSET:
            field_dict["hashed_lockfile"] = hashed_lockfile

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        tier = EnvironmentTier(d.pop("tier"))

        env_hash = d.pop("env_hash")

        def _parse_runtime(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        runtime = _parse_runtime(d.pop("runtime", UNSET))

        def _parse_lockfile(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        lockfile = _parse_lockfile(d.pop("lockfile", UNSET))

        includes_standard = d.pop("includes_standard", UNSET)

        def _parse_hashed_lockfile(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        hashed_lockfile = _parse_hashed_lockfile(d.pop("hashed_lockfile", UNSET))

        scorer_environment = cls(
            tier=tier,
            env_hash=env_hash,
            runtime=runtime,
            lockfile=lockfile,
            includes_standard=includes_standard,
            hashed_lockfile=hashed_lockfile,
        )

        scorer_environment.additional_properties = d
        return scorer_environment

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
