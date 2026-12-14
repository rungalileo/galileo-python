import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.scenario_origin import ScenarioOrigin
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.scenario_actor_mix_entry import ScenarioActorMixEntry
    from ..models.scenario_evaluation_item import ScenarioEvaluationItem
    from ..models.scenario_fact import ScenarioFact
    from ..models.scenario_goal import ScenarioGoal
    from ..models.scenario_limits import ScenarioLimits
    from ..models.scenario_model_config import ScenarioModelConfig
    from ..models.scenario_simulated_tool import ScenarioSimulatedTool
    from ..models.user_info import UserInfo


T = TypeVar("T", bound="ScenarioResponse")


@_attrs_define
class ScenarioResponse:
    """A scenario: one test of an agent, in a project.

    Attributes
    ----------
        id (str):
        project_id (str):
        name (str):
        purpose (str):
        origin (ScenarioOrigin):
        agent_name (str):
        model (ScenarioModelConfig): The model that plays the actors and the simulated tools.
        limits (ScenarioLimits): Bounds on each simulated session.
        content_hash (str):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        agent_description (Union[None, Unset, str]):
        agent_intent_id (Union[None, Unset, str]):
        user_context (Union[None, Unset, str]):
        goals (Union[Unset, list['ScenarioGoal']]):
        actor_mix (Union[Unset, list['ScenarioActorMixEntry']]):
        facts (Union[Unset, list['ScenarioFact']]):
        tools (Union[Unset, list['ScenarioSimulatedTool']]):
        evaluation_items (Union[Unset, list['ScenarioEvaluationItem']]):
        briefs_content_hash (Union[None, Unset, str]): The hash of the scenario snapshot that the last recorded brief
            generation run used. Null until a run records one. It is a snapshot hash, so do not compare it with
            content_hash.
        created_by (Union[None, Unset, str]):
        created_by_user (Union['UserInfo', None, Unset]):
        updated_by (Union[None, Unset, str]):
        updated_by_user (Union['UserInfo', None, Unset]):
    """

    id: str
    project_id: str
    name: str
    purpose: str
    origin: ScenarioOrigin
    agent_name: str
    model: "ScenarioModelConfig"
    limits: "ScenarioLimits"
    content_hash: str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    agent_description: None | Unset | str = UNSET
    agent_intent_id: None | Unset | str = UNSET
    user_context: None | Unset | str = UNSET
    goals: Unset | list["ScenarioGoal"] = UNSET
    actor_mix: Unset | list["ScenarioActorMixEntry"] = UNSET
    facts: Unset | list["ScenarioFact"] = UNSET
    tools: Unset | list["ScenarioSimulatedTool"] = UNSET
    evaluation_items: Unset | list["ScenarioEvaluationItem"] = UNSET
    briefs_content_hash: None | Unset | str = UNSET
    created_by: None | Unset | str = UNSET
    created_by_user: Union["UserInfo", None, Unset] = UNSET
    updated_by: None | Unset | str = UNSET
    updated_by_user: Union["UserInfo", None, Unset] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.user_info import UserInfo

        id = self.id

        project_id = self.project_id

        name = self.name

        purpose = self.purpose

        origin = self.origin.value

        agent_name = self.agent_name

        model = self.model.to_dict()

        limits = self.limits.to_dict()

        content_hash = self.content_hash

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        agent_description: None | Unset | str
        agent_description = UNSET if isinstance(self.agent_description, Unset) else self.agent_description

        agent_intent_id: None | Unset | str
        agent_intent_id = UNSET if isinstance(self.agent_intent_id, Unset) else self.agent_intent_id

        user_context: None | Unset | str
        user_context = UNSET if isinstance(self.user_context, Unset) else self.user_context

        goals: Unset | list[dict[str, Any]] = UNSET
        if not isinstance(self.goals, Unset):
            goals = []
            for goals_item_data in self.goals:
                goals_item = goals_item_data.to_dict()
                goals.append(goals_item)

        actor_mix: Unset | list[dict[str, Any]] = UNSET
        if not isinstance(self.actor_mix, Unset):
            actor_mix = []
            for actor_mix_item_data in self.actor_mix:
                actor_mix_item = actor_mix_item_data.to_dict()
                actor_mix.append(actor_mix_item)

        facts: Unset | list[dict[str, Any]] = UNSET
        if not isinstance(self.facts, Unset):
            facts = []
            for facts_item_data in self.facts:
                facts_item = facts_item_data.to_dict()
                facts.append(facts_item)

        tools: Unset | list[dict[str, Any]] = UNSET
        if not isinstance(self.tools, Unset):
            tools = []
            for tools_item_data in self.tools:
                tools_item = tools_item_data.to_dict()
                tools.append(tools_item)

        evaluation_items: Unset | list[dict[str, Any]] = UNSET
        if not isinstance(self.evaluation_items, Unset):
            evaluation_items = []
            for evaluation_items_item_data in self.evaluation_items:
                evaluation_items_item = evaluation_items_item_data.to_dict()
                evaluation_items.append(evaluation_items_item)

        briefs_content_hash: None | Unset | str
        briefs_content_hash = UNSET if isinstance(self.briefs_content_hash, Unset) else self.briefs_content_hash

        created_by: None | Unset | str
        created_by = UNSET if isinstance(self.created_by, Unset) else self.created_by

        created_by_user: None | Unset | dict[str, Any]
        if isinstance(self.created_by_user, Unset):
            created_by_user = UNSET
        elif isinstance(self.created_by_user, UserInfo):
            created_by_user = self.created_by_user.to_dict()
        else:
            created_by_user = self.created_by_user

        updated_by: None | Unset | str
        updated_by = UNSET if isinstance(self.updated_by, Unset) else self.updated_by

        updated_by_user: None | Unset | dict[str, Any]
        if isinstance(self.updated_by_user, Unset):
            updated_by_user = UNSET
        elif isinstance(self.updated_by_user, UserInfo):
            updated_by_user = self.updated_by_user.to_dict()
        else:
            updated_by_user = self.updated_by_user

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "project_id": project_id,
                "name": name,
                "purpose": purpose,
                "origin": origin,
                "agent_name": agent_name,
                "model": model,
                "limits": limits,
                "content_hash": content_hash,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if agent_description is not UNSET:
            field_dict["agent_description"] = agent_description
        if agent_intent_id is not UNSET:
            field_dict["agent_intent_id"] = agent_intent_id
        if user_context is not UNSET:
            field_dict["user_context"] = user_context
        if goals is not UNSET:
            field_dict["goals"] = goals
        if actor_mix is not UNSET:
            field_dict["actor_mix"] = actor_mix
        if facts is not UNSET:
            field_dict["facts"] = facts
        if tools is not UNSET:
            field_dict["tools"] = tools
        if evaluation_items is not UNSET:
            field_dict["evaluation_items"] = evaluation_items
        if briefs_content_hash is not UNSET:
            field_dict["briefs_content_hash"] = briefs_content_hash
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if created_by_user is not UNSET:
            field_dict["created_by_user"] = created_by_user
        if updated_by is not UNSET:
            field_dict["updated_by"] = updated_by
        if updated_by_user is not UNSET:
            field_dict["updated_by_user"] = updated_by_user

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.scenario_actor_mix_entry import ScenarioActorMixEntry
        from ..models.scenario_evaluation_item import ScenarioEvaluationItem
        from ..models.scenario_fact import ScenarioFact
        from ..models.scenario_goal import ScenarioGoal
        from ..models.scenario_limits import ScenarioLimits
        from ..models.scenario_model_config import ScenarioModelConfig
        from ..models.scenario_simulated_tool import ScenarioSimulatedTool
        from ..models.user_info import UserInfo

        d = dict(src_dict)
        id = d.pop("id")

        project_id = d.pop("project_id")

        name = d.pop("name")

        purpose = d.pop("purpose")

        origin = ScenarioOrigin(d.pop("origin"))

        agent_name = d.pop("agent_name")

        model = ScenarioModelConfig.from_dict(d.pop("model"))

        limits = ScenarioLimits.from_dict(d.pop("limits"))

        content_hash = d.pop("content_hash")

        created_at = isoparse(d.pop("created_at"))

        updated_at = isoparse(d.pop("updated_at"))

        def _parse_agent_description(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        agent_description = _parse_agent_description(d.pop("agent_description", UNSET))

        def _parse_agent_intent_id(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        agent_intent_id = _parse_agent_intent_id(d.pop("agent_intent_id", UNSET))

        def _parse_user_context(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        user_context = _parse_user_context(d.pop("user_context", UNSET))

        goals = []
        _goals = d.pop("goals", UNSET)
        for goals_item_data in _goals or []:
            goals_item = ScenarioGoal.from_dict(goals_item_data)

            goals.append(goals_item)

        actor_mix = []
        _actor_mix = d.pop("actor_mix", UNSET)
        for actor_mix_item_data in _actor_mix or []:
            actor_mix_item = ScenarioActorMixEntry.from_dict(actor_mix_item_data)

            actor_mix.append(actor_mix_item)

        facts = []
        _facts = d.pop("facts", UNSET)
        for facts_item_data in _facts or []:
            facts_item = ScenarioFact.from_dict(facts_item_data)

            facts.append(facts_item)

        tools = []
        _tools = d.pop("tools", UNSET)
        for tools_item_data in _tools or []:
            tools_item = ScenarioSimulatedTool.from_dict(tools_item_data)

            tools.append(tools_item)

        evaluation_items = []
        _evaluation_items = d.pop("evaluation_items", UNSET)
        for evaluation_items_item_data in _evaluation_items or []:
            evaluation_items_item = ScenarioEvaluationItem.from_dict(evaluation_items_item_data)

            evaluation_items.append(evaluation_items_item)

        def _parse_briefs_content_hash(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        briefs_content_hash = _parse_briefs_content_hash(d.pop("briefs_content_hash", UNSET))

        def _parse_created_by(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        created_by = _parse_created_by(d.pop("created_by", UNSET))

        def _parse_created_by_user(data: object) -> Union["UserInfo", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return UserInfo.from_dict(data)

            except:  # noqa: E722
                pass
            return cast(Union["UserInfo", None, Unset], data)

        created_by_user = _parse_created_by_user(d.pop("created_by_user", UNSET))

        def _parse_updated_by(data: object) -> None | Unset | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | str, data)

        updated_by = _parse_updated_by(d.pop("updated_by", UNSET))

        def _parse_updated_by_user(data: object) -> Union["UserInfo", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return UserInfo.from_dict(data)

            except:  # noqa: E722
                pass
            return cast(Union["UserInfo", None, Unset], data)

        updated_by_user = _parse_updated_by_user(d.pop("updated_by_user", UNSET))

        scenario_response = cls(
            id=id,
            project_id=project_id,
            name=name,
            purpose=purpose,
            origin=origin,
            agent_name=agent_name,
            model=model,
            limits=limits,
            content_hash=content_hash,
            created_at=created_at,
            updated_at=updated_at,
            agent_description=agent_description,
            agent_intent_id=agent_intent_id,
            user_context=user_context,
            goals=goals,
            actor_mix=actor_mix,
            facts=facts,
            tools=tools,
            evaluation_items=evaluation_items,
            briefs_content_hash=briefs_content_hash,
            created_by=created_by,
            created_by_user=created_by_user,
            updated_by=updated_by,
            updated_by_user=updated_by_user,
        )

        scenario_response.additional_properties = d
        return scenario_response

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
