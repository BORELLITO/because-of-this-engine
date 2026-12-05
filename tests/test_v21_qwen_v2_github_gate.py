"""V2.1 discovery hook for the GitHub-only Qwen V2 gate tests.

The canonical CI discovers test_v21*.py. Re-exporting the focused gate suite
keeps that existing CI contract authoritative without creating another workflow
or a second execution engine.
"""
from test_qwen_v2_github_gate import QwenV2GitHubGateTests

__all__ = ["QwenV2GitHubGateTests"]
