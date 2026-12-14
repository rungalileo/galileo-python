from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from galileo.exceptions import (
    AuthenticationError,
    BadRequestError,
    ConflictError,
    ForbiddenError,
    NotFoundError,
    RateLimitError,
    ServerError,
)
from galileo.utils.headers_data import get_sdk_header
from galileo_core.constants.request_method import RequestMethod
from galileo_core.helpers.api_client import ApiClient

from ... import errors
from ...models.http_validation_error import HTTPValidationError
from ...models.simulation_tool_call_boolean_result import SimulationToolCallBooleanResult
from ...models.simulation_tool_call_number_result import SimulationToolCallNumberResult
from ...models.simulation_tool_call_object_result import SimulationToolCallObjectResult
from ...models.simulation_tool_call_simulate_request import SimulationToolCallSimulateRequest
from ...models.simulation_tool_call_string_result import SimulationToolCallStringResult
from ...types import Response


def _get_kwargs(
    project_id: str, scenario_id: str, run_id: UUID, session_id: UUID, *, body: SimulationToolCallSimulateRequest
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": RequestMethod.POST,
        "return_raw_response": True,
        "path": f"/projects/{project_id}/scenarios/{scenario_id}/runs/{run_id}/sessions/{session_id}/tool_calls",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    headers["X-Galileo-SDK"] = get_sdk_header()

    _kwargs["content_headers"] = headers
    return _kwargs


def _parse_response(
    *, client: ApiClient, response: httpx.Response
) -> (
    HTTPValidationError
    | Union[
        "SimulationToolCallBooleanResult",
        "SimulationToolCallNumberResult",
        "SimulationToolCallObjectResult",
        "SimulationToolCallStringResult",
    ]
):
    if response.status_code == 200:

        def _parse_response_200(
            data: object,
        ) -> Union[
            "SimulationToolCallBooleanResult",
            "SimulationToolCallNumberResult",
            "SimulationToolCallObjectResult",
            "SimulationToolCallStringResult",
        ]:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return SimulationToolCallStringResult.from_dict(data)

            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return SimulationToolCallBooleanResult.from_dict(data)

            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return SimulationToolCallNumberResult.from_dict(data)

            except:  # noqa: E722
                pass
            if not isinstance(data, dict):
                raise TypeError()
            return SimulationToolCallObjectResult.from_dict(data)

        return _parse_response_200(response.json())

    if response.status_code == 422:
        return HTTPValidationError.from_dict(response.json())

    # Handle common HTTP errors with actionable messages
    if response.status_code == 400:
        raise BadRequestError(response.status_code, response.content)
    if response.status_code == 401:
        raise AuthenticationError(response.status_code, response.content)
    if response.status_code == 403:
        raise ForbiddenError(response.status_code, response.content)
    if response.status_code == 404:
        raise NotFoundError(response.status_code, response.content)
    if response.status_code == 409:
        raise ConflictError(response.status_code, response.content)
    if response.status_code == 429:
        raise RateLimitError(response.status_code, response.content)
    if response.status_code >= 500:
        raise ServerError(response.status_code, response.content)
    raise errors.UnexpectedStatus(response.status_code, response.content)


def _build_response(
    *, client: ApiClient, response: httpx.Response
) -> Response[
    HTTPValidationError
    | Union[
        "SimulationToolCallBooleanResult",
        "SimulationToolCallNumberResult",
        "SimulationToolCallObjectResult",
        "SimulationToolCallStringResult",
    ]
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    project_id: str,
    scenario_id: str,
    run_id: UUID,
    session_id: UUID,
    *,
    client: ApiClient,
    body: SimulationToolCallSimulateRequest,
) -> Response[
    HTTPValidationError
    | Union[
        "SimulationToolCallBooleanResult",
        "SimulationToolCallNumberResult",
        "SimulationToolCallObjectResult",
        "SimulationToolCallStringResult",
    ]
]:
    """Simulate Tool Call.

     Simulate the output of a tool call in a session.

    Args:
        project_id (str):
        scenario_id (str):
        run_id (UUID):
        session_id (UUID):
        body (SimulationToolCallSimulateRequest):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Response[Union[HTTPValidationError, Union['SimulationToolCallBooleanResult', 'SimulationToolCallNumberResult', 'SimulationToolCallObjectResult', 'SimulationToolCallStringResult']]]
    """
    kwargs = _get_kwargs(
        project_id=project_id, scenario_id=scenario_id, run_id=run_id, session_id=session_id, body=body
    )

    response = client.request(**kwargs)

    return _build_response(client=client, response=response)


def sync(
    project_id: str,
    scenario_id: str,
    run_id: UUID,
    session_id: UUID,
    *,
    client: ApiClient,
    body: SimulationToolCallSimulateRequest,
) -> (
    HTTPValidationError
    | Union[
        "SimulationToolCallBooleanResult",
        "SimulationToolCallNumberResult",
        "SimulationToolCallObjectResult",
        "SimulationToolCallStringResult",
    ]
    | None
):
    """Simulate Tool Call.

     Simulate the output of a tool call in a session.

    Args:
        project_id (str):
        scenario_id (str):
        run_id (UUID):
        session_id (UUID):
        body (SimulationToolCallSimulateRequest):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Union[HTTPValidationError, Union['SimulationToolCallBooleanResult', 'SimulationToolCallNumberResult', 'SimulationToolCallObjectResult', 'SimulationToolCallStringResult']]
    """
    return sync_detailed(
        project_id=project_id, scenario_id=scenario_id, run_id=run_id, session_id=session_id, client=client, body=body
    ).parsed


async def asyncio_detailed(
    project_id: str,
    scenario_id: str,
    run_id: UUID,
    session_id: UUID,
    *,
    client: ApiClient,
    body: SimulationToolCallSimulateRequest,
) -> Response[
    HTTPValidationError
    | Union[
        "SimulationToolCallBooleanResult",
        "SimulationToolCallNumberResult",
        "SimulationToolCallObjectResult",
        "SimulationToolCallStringResult",
    ]
]:
    """Simulate Tool Call.

     Simulate the output of a tool call in a session.

    Args:
        project_id (str):
        scenario_id (str):
        run_id (UUID):
        session_id (UUID):
        body (SimulationToolCallSimulateRequest):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Response[Union[HTTPValidationError, Union['SimulationToolCallBooleanResult', 'SimulationToolCallNumberResult', 'SimulationToolCallObjectResult', 'SimulationToolCallStringResult']]]
    """
    kwargs = _get_kwargs(
        project_id=project_id, scenario_id=scenario_id, run_id=run_id, session_id=session_id, body=body
    )

    response = await client.arequest(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: str,
    scenario_id: str,
    run_id: UUID,
    session_id: UUID,
    *,
    client: ApiClient,
    body: SimulationToolCallSimulateRequest,
) -> (
    HTTPValidationError
    | Union[
        "SimulationToolCallBooleanResult",
        "SimulationToolCallNumberResult",
        "SimulationToolCallObjectResult",
        "SimulationToolCallStringResult",
    ]
    | None
):
    """Simulate Tool Call.

     Simulate the output of a tool call in a session.

    Args:
        project_id (str):
        scenario_id (str):
        run_id (UUID):
        session_id (UUID):
        body (SimulationToolCallSimulateRequest):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Union[HTTPValidationError, Union['SimulationToolCallBooleanResult', 'SimulationToolCallNumberResult', 'SimulationToolCallObjectResult', 'SimulationToolCallStringResult']]
    """
    return (
        await asyncio_detailed(
            project_id=project_id,
            scenario_id=scenario_id,
            run_id=run_id,
            session_id=session_id,
            client=client,
            body=body,
        )
    ).parsed
