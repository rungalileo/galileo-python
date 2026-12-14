from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.runtime_scorer_config import RuntimeScorerConfig
    from ..models.segment_filter import SegmentFilter


T = TypeVar("T", bound="RunScorerSettingsPatchRequest")


@_attrs_define
class RunScorerSettingsPatchRequest:
    """
    Attributes
    ----------
        run_id (str): ID of the run.
        expected_settings_revision (Union[None, Unset, str]): Revision read before replacing settings. A stale revision
            returns 409.
        scorers (Union[None, Unset, list['RuntimeScorerConfig']]): List of Galileo scorers to enable.
        segment_filters (Union[None, Unset, list['SegmentFilter']]): List of segment filters to apply to the run.
        signals_novelty_enabled (Union[Unset, bool]): Enable online Signals scoring for this run. Default: False.
    """

    run_id: str
    expected_settings_revision: None | Unset | str = UNSET
    scorers: None | Unset | list["RuntimeScorerConfig"] = UNSET
    segment_filters: None | Unset | list["SegmentFilter"] = UNSET
    signals_novelty_enabled: Unset | bool = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        run_id = self.run_id

        expected_settings_revision: None | Unset | str
        if isinstance(self.expected_settings_revision, Unset):
            expected_settings_revision = UNSET
        else:
            expected_settings_revision = self.expected_settings_revision

        scorers: None | Unset | list[dict[str, Any]]
        if isinstance(self.scorers, Unset):
            scorers = UNSET
        elif isinstance(self.scorers, list):
            scorers = []
            for scorers_type_0_item_data in self.scorers:
                scorers_type_0_item = scorers_type_0_item_data.to_dict()
                scorers.append(scorers_type_0_item)

        else:
            scorers = self.scorers

        segment_filters: None | Unset | list[dict[str, Any]]
        if isinstance(self.segment_filters, Unset):
            segment_filters = UNSET
        elif isinstance(self.segment_filters, list):
            segment_filters = []
            for segment_filters_type_0_item_data in self.segment_filters:
                segment_filters_type_0_item = segment_filters_type_0_item_data.to_dict()
                segment_filters.append(segment_filters_type_0_item)

        else:
            segment_filters = self.segment_filters

        signals_novelty_enabled = self.signals_novelty_enabled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({"run_id": run_id})
        if expected_settings_revision is not UNSET:
            field_dict["expected_settings_revision"] = expected_settings_revision
        if scorers is not UNSET:
            field_dict["scorers"] = scorers
        if segment_filters is not UNSET:
            field_dict["segment_filters"] = segment_filters
        if signals_novelty_enabled is not UNSET:
            field_dict["signals_novelty_enabled"] = signals_novelty_enabled

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.runtime_scorer_config import RuntimeScorerConfig
        from ..models.segment_filter import SegmentFilter

        d = dict(src_dict)
        run_id = d.pop("run_id")

        def _parse_expected_settings_revision(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        expected_settings_revision = _parse_expected_settings_revision(d.pop("expected_settings_revision", UNSET))

        def _parse_scorers(data: object) -> None | Unset | list["RuntimeScorerConfig"]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                scorers_type_0 = []
                _scorers_type_0 = data
                for scorers_type_0_item_data in _scorers_type_0:
                    scorers_type_0_item = RuntimeScorerConfig.from_dict(scorers_type_0_item_data)

                    scorers_type_0.append(scorers_type_0_item)

                return scorers_type_0
            except:  # noqa: E722
                pass
            return cast(None | Unset | list["RuntimeScorerConfig"], data)

        scorers = _parse_scorers(d.pop("scorers", UNSET))

        def _parse_segment_filters(data: object) -> None | Unset | list["SegmentFilter"]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                segment_filters_type_0 = []
                _segment_filters_type_0 = data
                for segment_filters_type_0_item_data in _segment_filters_type_0:
                    segment_filters_type_0_item = SegmentFilter.from_dict(segment_filters_type_0_item_data)

                    segment_filters_type_0.append(segment_filters_type_0_item)

                return segment_filters_type_0
            except:  # noqa: E722
                pass
            return cast(None | Unset | list["SegmentFilter"], data)

        segment_filters = _parse_segment_filters(d.pop("segment_filters", UNSET))

        signals_novelty_enabled = d.pop("signals_novelty_enabled", UNSET)

        run_scorer_settings_patch_request = cls(
            run_id=run_id,
            expected_settings_revision=expected_settings_revision,
            scorers=scorers,
            segment_filters=segment_filters,
            signals_novelty_enabled=signals_novelty_enabled,
        )

        run_scorer_settings_patch_request.additional_properties = d
        return run_scorer_settings_patch_request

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
