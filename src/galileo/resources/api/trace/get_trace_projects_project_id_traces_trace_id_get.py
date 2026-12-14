from http import HTTPStatus
from typing import Any, Union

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
from ...models.extended_trace_record_with_children import ExtendedTraceRecordWithChildren
from ...models.http_validation_error import HTTPValidationError
from ...models.stub_trace_record import StubTraceRecord
from ...types import UNSET, Response, Unset


def _get_kwargs(
    project_id: str,
    trace_id: str,
    *,
    include_presigned_urls: Unset | bool = False,
    access_view_id: None | Unset | str = UNSET,
    run_id: None | Unset | str = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["include_presigned_urls"] = include_presigned_urls

    json_access_view_id: None | Unset | str
    json_access_view_id = UNSET if isinstance(access_view_id, Unset) else access_view_id
    params["access_view_id"] = json_access_view_id

    json_run_id: None | Unset | str
    json_run_id = UNSET if isinstance(run_id, Unset) else run_id
    params["run_id"] = json_run_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": RequestMethod.GET,
        "return_raw_response": True,
        "path": f"/projects/{project_id}/traces/{trace_id}",
        "params": params,
    }

    headers["X-Galileo-SDK"] = get_sdk_header()

    _kwargs["content_headers"] = headers
    return _kwargs


def _parse_response(
    *, client: ApiClient, response: httpx.Response
) -> HTTPValidationError | Union["ExtendedTraceRecordWithChildren", "StubTraceRecord"]:
    if response.status_code == 200:

        def _parse_response_200(data: object) -> Union["ExtendedTraceRecordWithChildren", "StubTraceRecord"]:
            # Discriminator-aware parsing for Extended*Record types
            if isinstance(data, dict) and "type" in data:
                type_value = data.get("type")

                # Hardcoded discriminator mapping for Extended*Record types
                if type_value == "trace":
                    try:
                        from ..models.extended_trace_record import ExtendedTraceRecord

                        return ExtendedTraceRecord.from_dict(data)
                    except:  # noqa: E722
                        pass
                elif type_value == "agent":
                    try:
                        from ..models.extended_agent_span_record import ExtendedAgentSpanRecord

                        return ExtendedAgentSpanRecord.from_dict(data)
                    except:  # noqa: E722
                        pass
                elif type_value == "workflow":
                    try:
                        from ..models.extended_workflow_span_record import ExtendedWorkflowSpanRecord

                        return ExtendedWorkflowSpanRecord.from_dict(data)
                    except:  # noqa: E722
                        pass
                elif type_value == "llm":
                    try:
                        from ..models.extended_llm_span_record import ExtendedLlmSpanRecord

                        return ExtendedLlmSpanRecord.from_dict(data)
                    except:  # noqa: E722
                        pass
                elif type_value == "tool":
                    try:
                        from ..models.extended_tool_span_record import ExtendedToolSpanRecord

                        return ExtendedToolSpanRecord.from_dict(data)
                    except:  # noqa: E722
                        pass
                elif type_value == "retriever":
                    try:
                        from ..models.extended_retriever_span_record import ExtendedRetrieverSpanRecord

                        return ExtendedRetrieverSpanRecord.from_dict(data)
                    except:  # noqa: E722
                        pass
                elif type_value == "session":
                    try:
                        from ..models.extended_session_record import ExtendedSessionRecord

                        return ExtendedSessionRecord.from_dict(data)
                    except:  # noqa: E722
                        pass

            # Fallback to standard union parsing
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return ExtendedTraceRecordWithChildren.from_dict(data)

            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                return StubTraceRecord.from_dict(data)

            except:  # noqa: E722
                pass
            # If we reach here, none of the parsers succeeded
            discriminator_info = f" (type={data.get('type')})" if isinstance(data, dict) and "type" in data else ""
            raise ValueError(f"Could not parse union type for response_200{discriminator_info}")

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
) -> Response[HTTPValidationError | Union["ExtendedTraceRecordWithChildren", "StubTraceRecord"]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    project_id: str,
    trace_id: str,
    *,
    client: ApiClient,
    include_presigned_urls: Unset | bool = False,
    access_view_id: None | Unset | str = UNSET,
    run_id: None | Unset | str = UNSET,
) -> Response[HTTPValidationError | Union["ExtendedTraceRecordWithChildren", "StubTraceRecord"]]:
    """Get Trace.

    Args:
        project_id (str):
        trace_id (str):
        include_presigned_urls (Union[Unset, bool]):  Default: False.
        access_view_id (Union[None, Unset, str]):
        run_id (Union[None, Unset, str]):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Response[Union[HTTPValidationError, Union['ExtendedTraceRecordWithChildren', 'StubTraceRecord']]]
    """
    kwargs = _get_kwargs(
        project_id=project_id,
        trace_id=trace_id,
        include_presigned_urls=include_presigned_urls,
        access_view_id=access_view_id,
        run_id=run_id,
    )

    response = client.request(**kwargs)

    return _build_response(client=client, response=response)


def sync(
    project_id: str,
    trace_id: str,
    *,
    client: ApiClient,
    include_presigned_urls: Unset | bool = False,
    access_view_id: None | Unset | str = UNSET,
    run_id: None | Unset | str = UNSET,
) -> HTTPValidationError | Union["ExtendedTraceRecordWithChildren", "StubTraceRecord"] | None:
    """Get Trace.

    Args:
        project_id (str):
        trace_id (str):
        include_presigned_urls (Union[Unset, bool]):  Default: False.
        access_view_id (Union[None, Unset, str]):
        run_id (Union[None, Unset, str]):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Union[HTTPValidationError, Union['ExtendedTraceRecordWithChildren', 'StubTraceRecord']]
    """
    return sync_detailed(
        project_id=project_id,
        trace_id=trace_id,
        client=client,
        include_presigned_urls=include_presigned_urls,
        access_view_id=access_view_id,
        run_id=run_id,
    ).parsed


async def asyncio_detailed(
    project_id: str,
    trace_id: str,
    *,
    client: ApiClient,
    include_presigned_urls: Unset | bool = False,
    access_view_id: None | Unset | str = UNSET,
    run_id: None | Unset | str = UNSET,
) -> Response[HTTPValidationError | Union["ExtendedTraceRecordWithChildren", "StubTraceRecord"]]:
    """Get Trace.

    Args:
        project_id (str):
        trace_id (str):
        include_presigned_urls (Union[Unset, bool]):  Default: False.
        access_view_id (Union[None, Unset, str]):
        run_id (Union[None, Unset, str]):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Response[Union[HTTPValidationError, Union['ExtendedTraceRecordWithChildren', 'StubTraceRecord']]]
    """
    kwargs = _get_kwargs(
        project_id=project_id,
        trace_id=trace_id,
        include_presigned_urls=include_presigned_urls,
        access_view_id=access_view_id,
        run_id=run_id,
    )

    response = await client.arequest(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: str,
    trace_id: str,
    *,
    client: ApiClient,
    include_presigned_urls: Unset | bool = False,
    access_view_id: None | Unset | str = UNSET,
    run_id: None | Unset | str = UNSET,
) -> HTTPValidationError | Union["ExtendedTraceRecordWithChildren", "StubTraceRecord"] | None:
    """Get Trace.

    Args:
        project_id (str):
        trace_id (str):
        include_presigned_urls (Union[Unset, bool]):  Default: False.
        access_view_id (Union[None, Unset, str]):
        run_id (Union[None, Unset, str]):

    Raises
    ------
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns
    -------
        Union[HTTPValidationError, Union['ExtendedTraceRecordWithChildren', 'StubTraceRecord']]
    """
    return (
        await asyncio_detailed(
            project_id=project_id,
            trace_id=trace_id,
            client=client,
            include_presigned_urls=include_presigned_urls,
            access_view_id=access_view_id,
            run_id=run_id,
        )
    ).parsed
