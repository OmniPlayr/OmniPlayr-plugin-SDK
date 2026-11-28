# This file is generated from the OmniPlayr server backend.
from __future__ import annotations

from typing import Any, Callable, Literal

from ._runtime import runtime_unavailable

"""Generated SDK stubs for OmniPlayr backend `updater` helpers."""

ROOT_PRESERVED = {'backend', 'frontend', '.git', '.github', '.gitignore', '.gitattributes', 'README.md', 'docker-compose.yml', 'db', 'logs', 'user_storage', '.env'}

BACKEND_PRESERVED = {'plugins', 'config', 'config.local.json', 'logs', '.safe_mode'}

FRONTEND_PRESERVED = {}

class GithubRateLimitError(RuntimeError):
    """Development-time type stub for `GithubRateLimitError` from the OmniPlayr backend `updater` helpers."""
    pass

class ReleaseManifestUnavailable(RuntimeError):
    """Development-time type stub for `ReleaseManifestUnavailable` from the OmniPlayr backend `updater` helpers."""
    pass

def check_for_updates(force: bool = ...) -> dict:
    """Check GitHub for available backend or frontend updates."""
    raise runtime_unavailable("check_for_updates")

def verify_startup_signature() -> dict:
    """Verify the current installation against the GitHub release manifest."""
    raise runtime_unavailable("verify_startup_signature")

def apply_update() -> dict:
    """Download and apply the latest available OmniPlayr update."""
    raise runtime_unavailable("apply_update")

__all__ = ['BACKEND_PRESERVED', 'FRONTEND_PRESERVED', 'GithubRateLimitError', 'ROOT_PRESERVED', 'ReleaseManifestUnavailable', 'apply_update', 'check_for_updates', 'verify_startup_signature']
