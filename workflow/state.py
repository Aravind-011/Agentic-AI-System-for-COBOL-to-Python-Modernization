"""Shared state for the modernization graph."""
from __future__ import annotations

from typing import Any, TypedDict


class ModernizationState(TypedDict, total=False):
    # These values are passed from one LangGraph node to the next.
    thread_id: str
    project_root: str
    input_file: str
    input_path: str
    source_file: str
    program: str
    copybook_files: list[str]
    agent_mode: str
    agent_invocations: dict[str, int]
    cobol_source: str
    analysis: dict[str, Any]
    cobol_analysis: dict[str, Any]
    agent_spec: dict[str, Any]
    specification: dict[str, Any]
    specification_path: str
    generated_code: list[str]
    review_results: dict[str, Any]
    review_report: dict[str, Any]
    review_feedback: str
    test_results: dict[str, Any]
    test_report: dict[str, Any]
    validation_status: str
    final_status: str
    errors: list[str]
    current_stage: str
    retry_count: int
    max_retries: int
