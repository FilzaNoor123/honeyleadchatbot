"""Sends INFO logs from the app's modules to the terminal."""

import logging

_FORMAT = "%(asctime)s [%(levelname)s] %(name)s: %(message)s"


def setup_logging():
    """Route agent/ and tools/ INFO logs to the terminal (idempotent)."""
    handler = logging.StreamHandler()
    handler.setFormatter(logging.Formatter(_FORMAT))
    for name in ("agent", "tools"):
        lg = logging.getLogger(name)
        if not lg.handlers:  # Streamlit reruns the script; add the handler once
            lg.addHandler(handler)
            lg.setLevel(logging.INFO)
            lg.propagate = False
