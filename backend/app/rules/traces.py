"""Persist rule evaluation traces to rule_trace table."""
from __future__ import annotations
import json
from app.db.connection import tenant_cursor


def write_rule_trace(
    tenant_id: str,
    assessment_id: str | None,
    rule_key: str,
    input_data: dict,
    output_data: dict,
    passed: bool,
    failed_path: str | None = None,
    failed_node: dict | None = None,
) -> None:
    with tenant_cursor(tenant_id) as cur:
        cur.execute(
            """
            INSERT INTO rule_trace
              (assessment_id, rule_key, input_json, output_json,
               passed, failed_path, failed_node, resolved_vars)
            VALUES (%s, %s, %s::jsonb, %s::jsonb, %s, %s, %s::jsonb, %s::jsonb)
            """,
            (
                assessment_id,
                rule_key,
                json.dumps(input_data),
                json.dumps(output_data),
                passed,
                failed_path,
                json.dumps(failed_node) if failed_node else None,
                json.dumps(input_data),
            ),
        )