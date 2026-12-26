import ta_glue


def validate_input(definition):
    ta_glue.validate_input(definition)


def stream_events(inputs, event_writer):
    ta_glue.stream_events(inputs, event_writer, "metabase_query_execution")
