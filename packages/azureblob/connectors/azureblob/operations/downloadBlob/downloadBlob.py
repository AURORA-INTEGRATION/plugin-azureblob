"""Azure Blob connector — Download."""
from __future__ import annotations

from aurora_engine.connector_helper import get_connector_config

from connectors.azureblob.client import download_blob


def run(input: dict, context: dict) -> dict:
    config = get_connector_config("azureblob", input["azureblob_alias"])
    return download_blob(config, input["container"], input["blob"])
