.components.schemas |= (
  . as $schemas
  | with_entries(
      if (.key | endswith("-Input")) and (.value.title | type == "string") then
        $schemas[.key | sub("-Input$"; "-Output")] as $output
        | if .value.title == $output.title then .value.title += "Input" else . end
      else . end
    )
)
