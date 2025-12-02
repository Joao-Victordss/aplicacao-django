import os
import socket
import requests


DEFAULT_BACKEND_URL = os.getenv("BACKEND_INFO_URL", "http://backend:8000/api/backend-info/")


def runtime_identity(service_name: str) -> dict:
    hostname = socket.gethostname()
    container_id = os.environ.get("HOSTNAME", hostname)
    return {
        "service": service_name,
        "hostname": hostname,
        "container_id": container_id,
        "message": f"{service_name.capitalize()} servido pela instancia: {container_id}",
    }


def fetch_backend_info() -> dict:
    try:
        response = requests.get(DEFAULT_BACKEND_URL, timeout=5)
        response.raise_for_status()
        return response.json()
    except Exception as exc:  # pragma: no cover - resiliencia de ambiente
        return {"error": str(exc)}


def frontend_payload() -> dict:
    payload = runtime_identity("frontend")
    payload["backend_response"] = fetch_backend_info()
    return payload


def backend_payload() -> dict:
    return runtime_identity("backend")
