#!/bin/bash

#
# Fetches the OpenAPI JSON from the provided HOST_URL and converts it to YAML.
#

# Ensure the user provides a HOST_URL
if [ -z "$1" ]; then
  echo "Usage: $0 <HOST_URL>"
  exit 1
fi

# Normalize the URL to ensure it doesn't end with a slash
HOST_URL="${1%/}"

HOME_DIR="$(pwd)"

# Fetch the OpenAPI JSON and convert it to YAML
curl -s "${HOST_URL}/openapi.json" | poetry run python -c 'import sys, json, yaml; yaml.safe_dump(json.load(sys.stdin), sys.stdout, default_flow_style=False, sort_keys=False)' > "$HOME_DIR/openapi.yaml"

# **Patch the OpenAPI YAML to fix some schema issues**
# OpenAPI doesn't respect aliases in the router code specifically for Pydantic-based models.
#   So if two models have the same name but one is aliased as something else on import, the OpenAPI spec
#   will create two schemas with the same title, which will make client generation fail. It also doesn't handle
#   default values for query parameters in some cases.
#
#
#   The following patches fix these issues:
#   - api__schemas__project_v2__GetProjectsPaginatedResponse.title = "GetProjectsPaginatedResponseV2"
#   - galileo_core__schemas__shared__message__Message.title = "MessagesListItem"
#   - galileo_core__schemas__shared__message_role__MessageRole.title = "MessagesListItemRole"
#   - ListDatasetParams.properties.sort.default = "None"
#   - ListPromptTemplateParams.properties.sort.default = "None"
#   - ProjectCollectionParams.properties.sort.default = "None"
#   - Normalize the qualified or unified ScorerName enum.
#   - Preserve the legacy ProjectAction.update enum value.
#   - /llm_integrations/projects/{project_id}/runs/{run_id}.get.responses[200].schema.title = "GetRunIntegrationsResponse" (Windows filename length fix)
#   - Document.properties.page_content -> Document.properties.content (Fix field name mismatch with API)
#   - Rename long schema titles to shorter ones (Windows filename length fix - prevents "Filename too long" errors):
#     - AndNode_Annotated_Union_LogRecordsIDFilter__LogRecordsDateFilter__LogRecordsNumberFilter__LogRecordsBooleanFilter__LogRecordsCollectionFilter__LogRecordsTextFilter__LogRecordsFullyAnnotatedFilter___FieldInfo_annotation_NoneType__required_True__discriminator__type____.title = "AndNodeLogRecordsFilter"
#     - FilterExpression_Annotated_Union_LogRecordsIDFilter__LogRecordsDateFilter__LogRecordsNumberFilter__LogRecordsBooleanFilter__LogRecordsCollectionFilter__LogRecordsTextFilter__LogRecordsFullyAnnotatedFilter___FieldInfo_annotation_NoneType__required_True__discriminator__type____.title = "FilterExpressionLogRecordsFilter"
#     - FilterLeaf_Annotated_Union_LogRecordsIDFilter__LogRecordsDateFilter__LogRecordsNumberFilter__LogRecordsBooleanFilter__LogRecordsCollectionFilter__LogRecordsTextFilter__LogRecordsFullyAnnotatedFilter___FieldInfo_annotation_NoneType__required_True__discriminator__type____.title = "FilterLeafLogRecordsFilter"
#     - NotNode_Annotated_Union_LogRecordsIDFilter__LogRecordsDateFilter__LogRecordsNumberFilter__LogRecordsBooleanFilter__LogRecordsCollectionFilter__LogRecordsTextFilter__LogRecordsFullyAnnotatedFilter___FieldInfo_annotation_NoneType__required_True__discriminator__type____.title = "NotNodeLogRecordsFilter"
#     - OrNode_Annotated_Union_LogRecordsIDFilter__LogRecordsDateFilter__LogRecordsNumberFilter__LogRecordsBooleanFilter__LogRecordsCollectionFilter__LogRecordsTextFilter__LogRecordsFullyAnnotatedFilter___FieldInfo_annotation_NoneType__required_True__discriminator__type____.title = "OrNodeLogRecordsFilter"
#   - StepType.enum += ["control"] |= unique: server omits this value from the spec but returns it for some log-stream columns (sc-62628); unique deduplicates if the server spec is later fixed
#   - multipart/form-data binary fields: contentMediaType = "application/octet-stream" -> format = "binary"
#
# If you run into related issues with the auto-generate-api-client.sh script, add the openapi.yaml patches here.

# Apply all patches using yq in a single command
poetry run python -m yq --in-place -Y '.components.schemas.api__schemas__project_v2__GetProjectsPaginatedResponse.title = "GetProjectsPaginatedResponseV2" | .components.schemas.galileo_core__schemas__shared__message__Message.title = "MessagesListItem" | .components.schemas.galileo_core__schemas__shared__message_role__MessageRole.title = "MessagesListItemRole" | .components.schemas.ListDatasetParams.properties.sort.default = "None" | .components.schemas.ListPromptTemplateParams.properties.sort.default = "None" | .components.schemas.ProjectCollectionParams.properties.sort.default = "None" | .components.schemas.ListAnnotationQueueParams.properties.sort.default = "None" | (if (.components.schemas.galileo_core__schemas__shared__scorers__scorer_name__ScorerName.enum | type) == "array" then .components.schemas.galileo_core__schemas__shared__scorers__scorer_name__ScorerName.title = "CoreScorerName" | .components.schemas.galileo_core__schemas__shared__scorers__scorer_name__ScorerName.enum |= unique elif (.components.schemas.ScorerName.enum | type) == "array" then .components.schemas.ScorerName.enum |= unique else error("Client OpenAPI is missing ScorerName.enum") end) | .paths["/llm_integrations/projects/{project_id}/runs/{run_id}"].get.responses["200"].content["application/json"].schema.title = "GetRunIntegrationsResponse" | (if .components.schemas.Document.properties.page_content then .components.schemas.Document.properties.content = .components.schemas.Document.properties.page_content | del(.components.schemas.Document.properties.page_content) | .components.schemas.Document.properties.content.title = "Content" | .components.schemas.Document.required = ["content"] else . end) | .components.schemas["AndNode_Annotated_Union_LogRecordsIDFilter__LogRecordsDateFilter__LogRecordsNumberFilter__LogRecordsBooleanFilter__LogRecordsCollectionFilter__LogRecordsTextFilter__LogRecordsFullyAnnotatedFilter___FieldInfo_annotation_NoneType__required_True__discriminator__type____"].title = "AndNodeLogRecordsFilter" | .components.schemas["FilterExpression_Annotated_Union_LogRecordsIDFilter__LogRecordsDateFilter__LogRecordsNumberFilter__LogRecordsBooleanFilter__LogRecordsCollectionFilter__LogRecordsTextFilter__LogRecordsFullyAnnotatedFilter___FieldInfo_annotation_NoneType__required_True__discriminator__type____"].title = "FilterExpressionLogRecordsFilter" | .components.schemas["FilterLeaf_Annotated_Union_LogRecordsIDFilter__LogRecordsDateFilter__LogRecordsNumberFilter__LogRecordsBooleanFilter__LogRecordsCollectionFilter__LogRecordsTextFilter__LogRecordsFullyAnnotatedFilter___FieldInfo_annotation_NoneType__required_True__discriminator__type____"].title = "FilterLeafLogRecordsFilter" | .components.schemas["NotNode_Annotated_Union_LogRecordsIDFilter__LogRecordsDateFilter__LogRecordsNumberFilter__LogRecordsBooleanFilter__LogRecordsCollectionFilter__LogRecordsTextFilter__LogRecordsFullyAnnotatedFilter___FieldInfo_annotation_NoneType__required_True__discriminator__type____"].title = "NotNodeLogRecordsFilter" | .components.schemas["OrNode_Annotated_Union_LogRecordsIDFilter__LogRecordsDateFilter__LogRecordsNumberFilter__LogRecordsBooleanFilter__LogRecordsCollectionFilter__LogRecordsTextFilter__LogRecordsFullyAnnotatedFilter___FieldInfo_annotation_NoneType__required_True__discriminator__type____"].title = "OrNodeLogRecordsFilter" | .components.schemas.StepType.enum += ["control"] | .components.schemas.StepType.enum |= unique | (.components.schemas.ProjectAction.enum |= (if type != "array" then error("Client OpenAPI is missing ProjectAction.enum") elif index("update") == null then ["update"] + . else . end)) | .components.schemas.Body_create_code_scorer_version_scorers__scorer_id__version_code_post.properties.file.format = "binary" | del(.components.schemas.Body_create_code_scorer_version_scorers__scorer_id__version_code_post.properties.file.contentMediaType) | .components.schemas.Body_create_dataset_datasets_post.properties.file.anyOf[0].format = "binary" | del(.components.schemas.Body_create_dataset_datasets_post.properties.file.anyOf[0].contentMediaType) | .components.schemas.Body_manual_llm_validate_multipart_scorers_llm_validate_multipart_post.properties.query_files.items.format = "binary" | del(.components.schemas.Body_manual_llm_validate_multipart_scorers_llm_validate_multipart_post.properties.query_files.items.contentMediaType) | .components.schemas.Body_manual_llm_validate_multipart_scorers_llm_validate_multipart_post.properties.response_files.items.format = "binary" | del(.components.schemas.Body_manual_llm_validate_multipart_scorers_llm_validate_multipart_post.properties.response_files.items.contentMediaType) | .components.schemas.Body_validate_code_scorer_dataset_scorers_code_validate_dataset_post.properties.file.format = "binary" | del(.components.schemas.Body_validate_code_scorer_dataset_scorers_code_validate_dataset_post.properties.file.contentMediaType) | .components.schemas.Body_validate_code_scorer_log_record_scorers_code_validate_log_record_post.properties.file.format = "binary" | del(.components.schemas.Body_validate_code_scorer_log_record_scorers_code_validate_log_record_post.properties.file.contentMediaType) | .components.schemas.Body_validate_code_scorer_scorers_code_validate_post.properties.file.format = "binary" | del(.components.schemas.Body_validate_code_scorer_scorers_code_validate_post.properties.file.contentMediaType)'  "$HOME_DIR/openapi.yaml"

# Check if the command was successful
if [ $? -ne 0 ]; then
  echo "Failed to patch OpenAPI YAML"
  exit 1
fi

# Separate input and output models with duplicate titles before generation.
if ! poetry run python -m yq --in-place -Y \
  -f "$(dirname "$0")/disambiguate-openapi-model-titles.jq" "$HOME_DIR/openapi.yaml"; then
  echo "Failed to disambiguate OpenAPI input and output model titles"
  exit 1
fi

poetry run python -m yq -e '
  [
    .components.schemas.Body_create_code_scorer_version_scorers__scorer_id__version_code_post.properties.file.format == "binary",
    (.components.schemas.Body_create_code_scorer_version_scorers__scorer_id__version_code_post.properties.file | has("contentMediaType") | not),
    .components.schemas.Body_create_dataset_datasets_post.properties.file.anyOf[0].format == "binary",
    (.components.schemas.Body_create_dataset_datasets_post.properties.file.anyOf[0] | has("contentMediaType") | not),
    .components.schemas.Body_manual_llm_validate_multipart_scorers_llm_validate_multipart_post.properties.query_files.items.format == "binary",
    (.components.schemas.Body_manual_llm_validate_multipart_scorers_llm_validate_multipart_post.properties.query_files.items | has("contentMediaType") | not),
    .components.schemas.Body_manual_llm_validate_multipart_scorers_llm_validate_multipart_post.properties.response_files.items.format == "binary",
    (.components.schemas.Body_manual_llm_validate_multipart_scorers_llm_validate_multipart_post.properties.response_files.items | has("contentMediaType") | not),
    .components.schemas.Body_validate_code_scorer_dataset_scorers_code_validate_dataset_post.properties.file.format == "binary",
    (.components.schemas.Body_validate_code_scorer_dataset_scorers_code_validate_dataset_post.properties.file | has("contentMediaType") | not),
    .components.schemas.Body_validate_code_scorer_log_record_scorers_code_validate_log_record_post.properties.file.format == "binary",
    (.components.schemas.Body_validate_code_scorer_log_record_scorers_code_validate_log_record_post.properties.file | has("contentMediaType") | not),
    .components.schemas.Body_validate_code_scorer_scorers_code_validate_post.properties.file.format == "binary",
    (.components.schemas.Body_validate_code_scorer_scorers_code_validate_post.properties.file | has("contentMediaType") | not)
  ] | all
' "$HOME_DIR/openapi.yaml" > /dev/null

if [ $? -ne 0 ]; then
  echo "Failed to patch multipart binary fields in OpenAPI YAML"
  exit 1
fi

echo "OpenAPI YAML saved to $HOME_DIR/openapi.yaml"
