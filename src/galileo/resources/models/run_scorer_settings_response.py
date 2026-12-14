from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.runtime_scorer_config import RuntimeScorerConfig
    from ..models.segment_filter import SegmentFilter


T = TypeVar("T", bound="RunScorerSettingsResponse")


@_attrs_define
class RunScorerSettingsResponse:
    """
    Attributes
    ----------
        scorers (list['RuntimeScorerConfig']):
        run_id (str): ID of the run.
        expected_settings_revision (Union[None, Unset, str]): Revision read before replacing settings. A stale revision
            returns 409.
        segment_filters (Union[None, Unset, list['SegmentFilter']]): List of segment filters to apply to the run.
        signals_novelty_enabled (Union[Unset, bool]): Enable online Signals scoring for this run. Default: False.
        settings_revision (Union[None, Unset, str]): Revision of the persisted evaluator settings.
    """

    scorers: list["RuntimeScorerConfig"]
    run_id: str
    expected_settings_revision: None | Unset | str = UNSET
    segment_filters: None | Unset | list["SegmentFilter"] = UNSET
    signals_novelty_enabled: Unset | bool = False
    settings_revision: None | Unset | str = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        scorers = []
        for scorers_item_data in self.scorers:
            scorers_item = scorers_item_data.to_dict()
            scorers.append(scorers_item)

        run_id = self.run_id

        expected_settings_revision: None | Unset | str
        if isinstance(self.expected_settings_revision, Unset):
            expected_settings_revision = UNSET
        else:
            expected_settings_revision = self.expected_settings_revision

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

        settings_revision: None | Unset | str
        settings_revision = UNSET if isinstance(self.settings_revision, Unset) else self.settings_revision

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({"scorers": scorers, "run_id": run_id})
        if expected_settings_revision is not UNSET:
            field_dict["expected_settings_revision"] = expected_settings_revision
        if segment_filters is not UNSET:
            field_dict["segment_filters"] = segment_filters
        if signals_novelty_enabled is not UNSET:
            field_dict["signals_novelty_enabled"] = signals_novelty_enabled
        if settings_revision is not UNSET:
            field_dict["settings_revision"] = settings_revision

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.runtime_scorer_config import RuntimeScorerConfig
        from ..models.segment_filter import SegmentFilter

        d = dict(src_dict)
        scorers = []
        _scorers = d.pop("scorers")
        for scorers_item_data in _scorers:
            scorers_item = RuntimeScorerConfig.from_dict(scorers_item_data)

            scorers.append(scorers_item)

        run_id = d.pop("run_id")

        def _parse_expected_settings_revision(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        expected_settings_revision = _parse_expected_settings_revision(d.pop("expected_settings_revision", UNSET))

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

        def _parse_settings_revision(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        settings_revision = _parse_settings_revision(d.pop("settings_revision", UNSET))

        run_scorer_settings_response = cls(
            scorers=scorers,
            run_id=run_id,
            expected_settings_revision=expected_settings_revision,
            segment_filters=segment_filters,
            signals_novelty_enabled=signals_novelty_enabled,
            settings_revision=settings_revision,
        )

        run_scorer_settings_response.additional_properties = d
        return run_scorer_settings_response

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
