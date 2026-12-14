import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.output_type_enum import OutputTypeEnum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.base_scorer_version_response_luna_validation_contract_type_0 import (
        BaseScorerVersionResponseLunaValidationContractType0,
    )
    from ..models.chain_poll_template import ChainPollTemplate
    from ..models.create_update_registered_scorer_response import CreateUpdateRegisteredScorerResponse
    from ..models.decision_scorer_db import DecisionScorerDB
    from ..models.fine_tuned_scorer_response import FineTunedScorerResponse
    from ..models.generated_scorer_response import GeneratedScorerResponse
    from ..models.luna_3_scorer_response import Luna3ScorerResponse


T = TypeVar("T", bound="BaseScorerVersionResponse")


@_attrs_define
class BaseScorerVersionResponse:
    """
    Attributes
    ----------
        id (str):
        version (int):
        scorer_id (str):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        generated_scorer (Union['GeneratedScorerResponse', None, Unset]):
        registered_scorer (Union['CreateUpdateRegisteredScorerResponse', None, Unset]):
        finetuned_scorer (Union['FineTunedScorerResponse', None, Unset]):
        luna3_scorer (Union['Luna3ScorerResponse', None, Unset]):
        decision_scorer (Union['DecisionScorerDB', None, Unset]):
        model_name (Union[None, Unset, str]):
        num_judges (Union[None, Unset, int]):
        cot_enabled (Union[None, Unset, bool]):
        runtime (Union[None, Unset, str]): The runtime a code metric version runs on, such as python3.14. Null for a
            version saved before runtimes were recorded, which runs on the legacy Python 3.12 runtime.
        code_sha256 (Union[None, Unset, str]): SHA-256 of the code bytes uploaded for a code metric version. Null for a
            version saved before digests were recorded.
        chain_poll_template (Union['ChainPollTemplate', None, Unset]):
        scoreable_node_types (Union[None, Unset, list[str]]):
        output_type (Union[None, OutputTypeEnum, Unset]):
        allowed_model (Union[None, Unset, bool]):
        created_by (Union[None, Unset, str]):
        validation_task_id (Union[None, Unset, str]):
        request_id (Union[None, Unset, str]):
        luna_validation_contract (Union['BaseScorerVersionResponseLunaValidationContractType0', None, Unset]):
    """

    id: str
    version: int
    scorer_id: str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    generated_scorer: Union["GeneratedScorerResponse", None, Unset] = UNSET
    registered_scorer: Union["CreateUpdateRegisteredScorerResponse", None, Unset] = UNSET
    finetuned_scorer: Union["FineTunedScorerResponse", None, Unset] = UNSET
    luna3_scorer: Union["Luna3ScorerResponse", None, Unset] = UNSET
    decision_scorer: Union["DecisionScorerDB", None, Unset] = UNSET
    model_name: None | Unset | str = UNSET
    num_judges: None | Unset | int = UNSET
    cot_enabled: None | Unset | bool = UNSET
    runtime: None | Unset | str = UNSET
    code_sha256: None | Unset | str = UNSET
    chain_poll_template: Union["ChainPollTemplate", None, Unset] = UNSET
    scoreable_node_types: None | Unset | list[str] = UNSET
    output_type: None | OutputTypeEnum | Unset = UNSET
    allowed_model: None | Unset | bool = UNSET
    created_by: None | Unset | str = UNSET
    validation_task_id: None | Unset | str = UNSET
    request_id: None | Unset | str = UNSET
    luna_validation_contract: Union["BaseScorerVersionResponseLunaValidationContractType0", None, Unset] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.base_scorer_version_response_luna_validation_contract_type_0 import (
            BaseScorerVersionResponseLunaValidationContractType0,
        )
        from ..models.chain_poll_template import ChainPollTemplate
        from ..models.create_update_registered_scorer_response import CreateUpdateRegisteredScorerResponse
        from ..models.decision_scorer_db import DecisionScorerDB
        from ..models.fine_tuned_scorer_response import FineTunedScorerResponse
        from ..models.generated_scorer_response import GeneratedScorerResponse
        from ..models.luna_3_scorer_response import Luna3ScorerResponse

        id = self.id

        version = self.version

        scorer_id = self.scorer_id

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        generated_scorer: None | Unset | dict[str, Any]
        if isinstance(self.generated_scorer, Unset):
            generated_scorer = UNSET
        elif isinstance(self.generated_scorer, GeneratedScorerResponse):
            generated_scorer = self.generated_scorer.to_dict()
        else:
            generated_scorer = self.generated_scorer

        registered_scorer: None | Unset | dict[str, Any]
        if isinstance(self.registered_scorer, Unset):
            registered_scorer = UNSET
        elif isinstance(self.registered_scorer, CreateUpdateRegisteredScorerResponse):
            registered_scorer = self.registered_scorer.to_dict()
        else:
            registered_scorer = self.registered_scorer

        finetuned_scorer: None | Unset | dict[str, Any]
        if isinstance(self.finetuned_scorer, Unset):
            finetuned_scorer = UNSET
        elif isinstance(self.finetuned_scorer, FineTunedScorerResponse):
            finetuned_scorer = self.finetuned_scorer.to_dict()
        else:
            finetuned_scorer = self.finetuned_scorer

        luna3_scorer: None | Unset | dict[str, Any]
        if isinstance(self.luna3_scorer, Unset):
            luna3_scorer = UNSET
        elif isinstance(self.luna3_scorer, Luna3ScorerResponse):
            luna3_scorer = self.luna3_scorer.to_dict()
        else:
            luna3_scorer = self.luna3_scorer

        decision_scorer: None | Unset | dict[str, Any]
        if isinstance(self.decision_scorer, Unset):
            decision_scorer = UNSET
        elif isinstance(self.decision_scorer, DecisionScorerDB):
            decision_scorer = self.decision_scorer.to_dict()
        else:
            decision_scorer = self.decision_scorer

        model_name: None | Unset | str
        model_name = UNSET if isinstance(self.model_name, Unset) else self.model_name

        num_judges: None | Unset | int
        num_judges = UNSET if isinstance(self.num_judges, Unset) else self.num_judges

        cot_enabled: None | Unset | bool
        cot_enabled = UNSET if isinstance(self.cot_enabled, Unset) else self.cot_enabled

        runtime: None | Unset | str
        runtime = UNSET if isinstance(self.runtime, Unset) else self.runtime

        code_sha256: None | Unset | str
        code_sha256 = UNSET if isinstance(self.code_sha256, Unset) else self.code_sha256

        chain_poll_template: None | Unset | dict[str, Any]
        if isinstance(self.chain_poll_template, Unset):
            chain_poll_template = UNSET
        elif isinstance(self.chain_poll_template, ChainPollTemplate):
            chain_poll_template = self.chain_poll_template.to_dict()
        else:
            chain_poll_template = self.chain_poll_template

        scoreable_node_types: None | Unset | list[str]
        if isinstance(self.scoreable_node_types, Unset):
            scoreable_node_types = UNSET
        elif isinstance(self.scoreable_node_types, list):
            scoreable_node_types = self.scoreable_node_types

        else:
            scoreable_node_types = self.scoreable_node_types

        output_type: None | Unset | str
        if isinstance(self.output_type, Unset):
            output_type = UNSET
        elif isinstance(self.output_type, OutputTypeEnum):
            output_type = self.output_type.value
        else:
            output_type = self.output_type

        allowed_model: None | Unset | bool
        allowed_model = UNSET if isinstance(self.allowed_model, Unset) else self.allowed_model

        created_by: None | Unset | str
        created_by = UNSET if isinstance(self.created_by, Unset) else self.created_by

        validation_task_id: None | Unset | str
        validation_task_id = UNSET if isinstance(self.validation_task_id, Unset) else self.validation_task_id

        request_id: None | Unset | str
        request_id = UNSET if isinstance(self.request_id, Unset) else self.request_id

        luna_validation_contract: None | Unset | dict[str, Any]
        if isinstance(self.luna_validation_contract, Unset):
            luna_validation_contract = UNSET
        elif isinstance(self.luna_validation_contract, BaseScorerVersionResponseLunaValidationContractType0):
            luna_validation_contract = self.luna_validation_contract.to_dict()
        else:
            luna_validation_contract = self.luna_validation_contract

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {"id": id, "version": version, "scorer_id": scorer_id, "created_at": created_at, "updated_at": updated_at}
        )
        if generated_scorer is not UNSET:
            field_dict["generated_scorer"] = generated_scorer
        if registered_scorer is not UNSET:
            field_dict["registered_scorer"] = registered_scorer
        if finetuned_scorer is not UNSET:
            field_dict["finetuned_scorer"] = finetuned_scorer
        if luna3_scorer is not UNSET:
            field_dict["luna3_scorer"] = luna3_scorer
        if decision_scorer is not UNSET:
            field_dict["decision_scorer"] = decision_scorer
        if model_name is not UNSET:
            field_dict["model_name"] = model_name
        if num_judges is not UNSET:
            field_dict["num_judges"] = num_judges
        if cot_enabled is not UNSET:
            field_dict["cot_enabled"] = cot_enabled
        if runtime is not UNSET:
            field_dict["runtime"] = runtime
        if code_sha256 is not UNSET:
            field_dict["code_sha256"] = code_sha256
        if chain_poll_template is not UNSET:
            field_dict["chain_poll_template"] = chain_poll_template
        if scoreable_node_types is not UNSET:
            field_dict["scoreable_node_types"] = scoreable_node_types
        if output_type is not UNSET:
            field_dict["output_type"] = output_type
        if allowed_model is not UNSET:
            field_dict["allowed_model"] = allowed_model
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if validation_task_id is not UNSET:
            field_dict["validation_task_id"] = validation_task_id
        if request_id is not UNSET:
            field_dict["request_id"] = request_id
        if luna_validation_contract is not UNSET:
            field_dict["luna_validation_contract"] = luna_validation_contract

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.base_scorer_version_response_luna_validation_contract_type_0 import (
            BaseScorerVersionResponseLunaValidationContractType0,
        )
        from ..models.chain_poll_template import ChainPollTemplate
        from ..models.create_update_registered_scorer_response import CreateUpdateRegisteredScorerResponse
        from ..models.decision_scorer_db import DecisionScorerDB
        from ..models.fine_tuned_scorer_response import FineTunedScorerResponse
        from ..models.generated_scorer_response import GeneratedScorerResponse
        from ..models.luna_3_scorer_response import Luna3ScorerResponse

        d = dict(src_dict)
        id = d.pop("id")

        version = d.pop("version")

        scorer_id = d.pop("scorer_id")

        created_at = isoparse(d.pop("created_at"))

        updated_at = isoparse(d.pop("updated_at"))

        def _parse_generated_scorer(data: object) -> Union["GeneratedScorerResponse", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return GeneratedScorerResponse.from_dict(data)

            except:  # noqa: E722
                pass
            return cast(Union["GeneratedScorerResponse", None, Unset], data)

        generated_scorer = _parse_generated_scorer(d.pop("generated_scorer", UNSET))

        def _parse_registered_scorer(data: object) -> Union["CreateUpdateRegisteredScorerResponse", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return CreateUpdateRegisteredScorerResponse.from_dict(data)

            except:  # noqa: E722
                pass
            return cast(Union["CreateUpdateRegisteredScorerResponse", None, Unset], data)

        registered_scorer = _parse_registered_scorer(d.pop("registered_scorer", UNSET))

        def _parse_finetuned_scorer(data: object) -> Union["FineTunedScorerResponse", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return FineTunedScorerResponse.from_dict(data)

            except:  # noqa: E722
                pass
            return cast(Union["FineTunedScorerResponse", None, Unset], data)

        finetuned_scorer = _parse_finetuned_scorer(d.pop("finetuned_scorer", UNSET))

        def _parse_luna3_scorer(data: object) -> Union["Luna3ScorerResponse", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return Luna3ScorerResponse.from_dict(data)

            except:  # noqa: E722
                pass
            return cast(Union["Luna3ScorerResponse", None, Unset], data)

        luna3_scorer = _parse_luna3_scorer(d.pop("luna3_scorer", UNSET))

        def _parse_decision_scorer(data: object) -> Union["DecisionScorerDB", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return DecisionScorerDB.from_dict(data)

            except:  # noqa: E722
                pass
            return cast(Union["DecisionScorerDB", None, Unset], data)

        decision_scorer = _parse_decision_scorer(d.pop("decision_scorer", UNSET))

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

        def _parse_cot_enabled(data: object) -> None | Unset | bool:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | bool, data)

        cot_enabled = _parse_cot_enabled(d.pop("cot_enabled", UNSET))

        def _parse_runtime(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        runtime = _parse_runtime(d.pop("runtime", UNSET))

        def _parse_code_sha256(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        code_sha256 = _parse_code_sha256(d.pop("code_sha256", UNSET))

        def _parse_chain_poll_template(data: object) -> Union["ChainPollTemplate", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return ChainPollTemplate.from_dict(data)

            except:  # noqa: E722
                pass
            return cast(Union["ChainPollTemplate", None, Unset], data)

        chain_poll_template = _parse_chain_poll_template(d.pop("chain_poll_template", UNSET))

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

        def _parse_allowed_model(data: object) -> None | Unset | bool:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | bool, data)

        allowed_model = _parse_allowed_model(d.pop("allowed_model", UNSET))

        def _parse_created_by(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        created_by = _parse_created_by(d.pop("created_by", UNSET))

        def _parse_validation_task_id(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        validation_task_id = _parse_validation_task_id(d.pop("validation_task_id", UNSET))

        def _parse_request_id(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        request_id = _parse_request_id(d.pop("request_id", UNSET))

        def _parse_luna_validation_contract(
            data: object,
        ) -> Union["BaseScorerVersionResponseLunaValidationContractType0", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return BaseScorerVersionResponseLunaValidationContractType0.from_dict(data)

            except:  # noqa: E722
                pass
            return cast(Union["BaseScorerVersionResponseLunaValidationContractType0", None, Unset], data)

        luna_validation_contract = _parse_luna_validation_contract(d.pop("luna_validation_contract", UNSET))

        base_scorer_version_response = cls(
            id=id,
            version=version,
            scorer_id=scorer_id,
            created_at=created_at,
            updated_at=updated_at,
            generated_scorer=generated_scorer,
            registered_scorer=registered_scorer,
            finetuned_scorer=finetuned_scorer,
            luna3_scorer=luna3_scorer,
            decision_scorer=decision_scorer,
            model_name=model_name,
            num_judges=num_judges,
            cot_enabled=cot_enabled,
            runtime=runtime,
            code_sha256=code_sha256,
            chain_poll_template=chain_poll_template,
            scoreable_node_types=scoreable_node_types,
            output_type=output_type,
            allowed_model=allowed_model,
            created_by=created_by,
            validation_task_id=validation_task_id,
            request_id=request_id,
            luna_validation_contract=luna_validation_contract,
        )

        base_scorer_version_response.additional_properties = d
        return base_scorer_version_response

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
