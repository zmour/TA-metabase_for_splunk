"""API description of this add-on, read by ta_core."""
ADDON = "TA-metabase_for_splunk"
ROOT = "ta_metabase_for_splunk"
STREAMS = {'metabase_audit_log': {'sourcetype': 'metabase:audit_log',
                        'spec': {'table': 'audit_log',
                                 'time': 'timestamp',
                                 'handler': 'metabase',
                                 'headers': {'x-api-key': '{api_token}'}}},
 'metabase_view_log': {'sourcetype': 'metabase:view_log',
                       'spec': {'table': 'view_log',
                                'time': 'timestamp',
                                'handler': 'metabase',
                                'headers': {'x-api-key': '{api_token}'}}},
 'metabase_query_execution': {'sourcetype': 'metabase:query_execution',
                              'spec': {'table': 'query_execution',
                                       'time': 'started_at',
                                       'handler': 'metabase',
                                       'headers': {'x-api-key': '{api_token}'}}}}
