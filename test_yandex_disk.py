import os
import time
import requests
import pytest
import dotenv
dotenv.load_dotenv()

DISK_API = "https://cloud-api.yandex.net/v1/disk"

@pytest.fixture(scope="session")
def yandex_disk_token():
    token = os.getenv("YANDEX_DISK_TOKEN")
    if not token:
        pytest.skip("YANDEX_DISK_TOKEN not set in environment or .env file")
    return token

@pytest.fixture
def headers(yandex_disk_token):
    return {
        "Authorization": f"OAuth {yandex_disk_token}",
        "Content-Type": "application/json",
    }

@pytest.fixture
def folder_name():
    return f"test_folder_{int(time.time())}"

@pytest.fixture
def created_folder(folder_name, headers):
    path = f"/{folder_name}"
    resp = requests.put(f"{DISK_API}/resources", headers=headers, params={"path": path})
    if resp.status_code != 201:
        pytest.fail(f"Failed to create folder: {resp.status_code} {resp.text}")

    try:
        yield folder_name
    finally:
        requests.delete(f"{DISK_API}/resources", headers=headers, params={"path": path})

def list_folders(headers):
    resp = requests.get(f"{DISK_API}/resources", headers=headers, params={"path": "/"})
    resp.raise_for_status()
    data = resp.json()
    embedded = data.get("_embedded", {})
    items = embedded.get("items", [])
    return {item["name"] for item in items if item.get("type") == "dir"}

@pytest.mark.parametrize("name", [
    "valid_folder_name",
    "folder_with_123",
    "кириллица_папка",
])
def test_create_folder_positive(name, headers):
    path = f"/{name}"
    resp = requests.put(f"{DISK_API}/resources", headers=headers, params={"path": path})
    assert resp.status_code == 201

    folders = list_folders(headers)
    assert name in folders

    # Очистка
    requests.delete(f"{DISK_API}/resources", headers=headers, params={"path": path})

def test_cannot_create_duplicate_folder(created_folder, headers):
    path = f"/{created_folder}"
    resp = requests.put(f"{DISK_API}/resources", headers=headers, params={"path": path})
    assert resp.status_code == 409