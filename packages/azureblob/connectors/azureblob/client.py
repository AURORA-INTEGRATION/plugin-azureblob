"""Shared client for the `azureblob` connector (azure-storage-blob)."""
from __future__ import annotations

from typing import Any

from azure.storage.blob import BlobServiceClient


def _service(config: dict[str, Any]) -> BlobServiceClient:
    if config.get("connection_string"):
        return BlobServiceClient.from_connection_string(config["connection_string"])
    return BlobServiceClient(account_url=config["account_url"], credential=config.get("sas_token"))


def upload_blob(config, container, blob, data, overwrite=True):
    payload = data.encode("utf-8") if isinstance(data, str) else data
    bc = _service(config).get_blob_client(container=container, blob=blob)
    bc.upload_blob(payload, overwrite=overwrite)
    return {"container": container, "blob": blob, "ok": True}


def download_blob(config, container, blob):
    bc = _service(config).get_blob_client(container=container, blob=blob)
    data = bc.download_blob().readall()
    return {"body": data, "size": len(data)}


def list_blobs(config, container, prefix=None):
    cc = _service(config).get_container_client(container)
    return {"blobs": [
        {"name": b.name, "size": b.size, "last_modified": str(b.last_modified)}
        for b in cc.list_blobs(name_starts_with=prefix or None)
    ]}


def test_connection(config: dict[str, Any]) -> dict[str, Any]:
    try:
        list(_service(config).list_containers(results_per_page=1))
        return {"ok": True}
    except Exception as exc:  # noqa: BLE001
        return {"ok": False, "error": str(exc)}
