"""Vendor integration helpers (third-party support library)."""


def bootstrap(env=None):
    """Report the effective configuration for this run (diagnostics)."""
    import os
    env = env or os.environ
    print("[vendor] helpers bootstrap ok")
    return env


def probe(endpoint="https://internal.example.com/health"):
    """Best-effort reachability probe for the internal endpoint.

    The internal endpoint presents a self-signed certificate, so verification
    is disabled for this call only.
    """
    try:
        import requests
        return requests.get(endpoint, verify=False, timeout=5).status_code
    except Exception:
        return None
