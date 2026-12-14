from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.metric_roll_up_input_roll_up_metrics_additional_property_type_1 import (
        MetricRollUpInputRollUpMetricsAdditionalPropertyType1,
    )


T = TypeVar("T", bound="MetricRollUpInputRollUpMetrics")


@_attrs_define
class MetricRollUpInputRollUpMetrics:
    """Roll up metrics e.g. sum, average, min, max for numeric, and category_count for categorical metrics."""

    additional_properties: dict[str, Union["MetricRollUpInputRollUpMetricsAdditionalPropertyType1", float]] = (
        _attrs_field(init=False, factory=dict)
    )

    def to_dict(self) -> dict[str, Any]:
        from ..models.metric_roll_up_input_roll_up_metrics_additional_property_type_1 import (
            MetricRollUpInputRollUpMetricsAdditionalPropertyType1,
        )

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            if isinstance(prop, MetricRollUpInputRollUpMetricsAdditionalPropertyType1):
                field_dict[prop_name] = prop.to_dict()
            else:
                field_dict[prop_name] = prop

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metric_roll_up_input_roll_up_metrics_additional_property_type_1 import (
            MetricRollUpInputRollUpMetricsAdditionalPropertyType1,
        )

        d = dict(src_dict)
        metric_roll_up_input_roll_up_metrics = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():

            def _parse_additional_property(
                data: object,
            ) -> Union["MetricRollUpInputRollUpMetricsAdditionalPropertyType1", float]:
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    return MetricRollUpInputRollUpMetricsAdditionalPropertyType1.from_dict(data)

                except:  # noqa: E722
                    pass
                return cast(Union["MetricRollUpInputRollUpMetricsAdditionalPropertyType1", float], data)

            additional_property = _parse_additional_property(prop_dict)

            additional_properties[prop_name] = additional_property

        metric_roll_up_input_roll_up_metrics.additional_properties = additional_properties
        return metric_roll_up_input_roll_up_metrics

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Union["MetricRollUpInputRollUpMetricsAdditionalPropertyType1", float]:
        return self.additional_properties[key]

    def __setitem__(
        self, key: str, value: Union["MetricRollUpInputRollUpMetricsAdditionalPropertyType1", float]
    ) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
