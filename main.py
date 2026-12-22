"""Command-line entry point for the CIINQ modernization workflow."""
from __future__ import annotations

import argparse
import os
from pathlib import Path

from logging_config import configure_logging
from workflow.graph import build_graph


def main() -> int:
    """Read command-line options and stream each LangGraph node update."""
    parser = argparse.ArgumentParser(description="Modernize a supported COBOL customer account program")
    parser.add_argument("--input", required=True, help="COBOL source path, relative to the project root")
    parser.add_argument("--thread-id", default="customer-account-cli")
    parser.add_argument("--program", help="Optional program name for future multi-program routing")
    parser.add_argument("--max-retries", type=int, default=int(os.getenv("MODERNIZATION_MAX_RETRIES", "3")))
    parser.add_argument("--verbose", action="store_true")
    parser.add_argument("--agent-mode", choices=("offline", "langchain"), default=None,
                        help="Use deterministic local nodes or the five real LangChain agents (auto-detects API key)")
    parser.add_argument("--offline", action="store_true", help="Explicitly select deterministic offline mode")
    args = parser.parse_args()
    
    # Auto-detect agent mode: use langchain if API key is set, unless --offline is specified
    if args.offline:
        args.agent_mode = "offline"
    elif args.agent_mode is None:
        # Auto-detect: use langchain if OPENAI_API_KEY is set, otherwise offline
        args.agent_mode = "langchain" if os.getenv("OPENAI_API_KEY") else "offline"
    configure_logging(args.verbose)
    root = Path.cwd().resolve()
    initial = {"project_root": str(root), "input_file": args.input, "input_path": args.input,
               "source_file": args.input, "program": args.program, "thread_id": args.thread_id,
               "agent_mode": args.agent_mode,
               "copybook_files": [str(root / "input" / "CPCI01.cobol.txt")]
               if (root / "input" / "CPCI01.cobol.txt").is_file() else [],
               "retry_count": 0,
               "max_retries": args.max_retries, "current_stage": "started"}
    graph = build_graph(agent_mode=args.agent_mode)
    final_state = None
    # stream() lets the learner see each node as it finishes.
    for update in graph.stream(initial, config={"configurable": {"thread_id": args.thread_id}}, stream_mode="updates"):
        for node, state in update.items():
            final_state = state
            print(f"[{node}] {state.get('current_stage', 'updated')}")
    print(f"Validation status: {final_state.get('validation_status', 'UNKNOWN') if final_state else 'UNKNOWN'}")
    print("Artifacts: output/analysis, specs, output/python, output/reports")
    return 0 if final_state and final_state.get("validation_status") == "COMPLETED" else 1


if __name__ == "__main__":
    raise SystemExit(main())
