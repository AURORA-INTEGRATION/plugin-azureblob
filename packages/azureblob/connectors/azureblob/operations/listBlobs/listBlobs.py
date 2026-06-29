"""Azure Blob connector — List."""
from __future__ import annotations

from aurora_engine.connector_helper import get_connector_config

from connectors.azureblob.client import list_blobs


def run(input: dict, context: dict) -> dict:
    config = get_connector_config("azureblob", input["azureblob_alias"])
    return list_blobs(config, input["container"], prefix=input.get("prefix"))
