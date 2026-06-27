"""Streamlit Cloud compatible entrypoint.

The main prototype lives in app.py. Keeping this thin wrapper lets the project
run on platforms that default to streamlit_app.py without duplicating UI code.
"""

from app import *  # noqa: F401,F403
