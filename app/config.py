EURI_API_KEY = "euri-0e6c51b589d3c68ac63a1d98a720cfe69eaf67395ecbfcf2468bcb4b7f6e2420"
try:
    # Preferred: put {"EURI_API_KEY": "..." } in .streamlit/secrets.toml
    import streamlit as st  # noqa: F401
    from streamlit import secrets
    EURI_API_KEY = secrets.get("Eeuri-0e6c51b589d3c68ac63a1d98a720cfe69eaf67395ecbfcf2468bcb4b7f6e2420") or ""
except Exception:
    # Fallback to hardcoded default (replace with a safe value or leave empty)
    EURI_API_KEY = "euri-0e6c51b589d3c68ac63a1d98a720cfe69eaf67395ecbfcf2468bcb4b7f6e2420"  # ← put your key here if you aren't using secrets
