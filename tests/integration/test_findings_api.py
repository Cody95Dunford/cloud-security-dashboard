def test_create_finding(client):
    response = client.post(
        "/findings/",
        json={
            "title": "Unpatched Windows Server",
            "description": "Missing security updates",
            "affected_asset": "WIN-SRV-01",
            "severity": "Critical",
            "status": "Open"
        }
    )

    assert response.status_code == 201
    assert response.json()["title"] == "Unpatched Windows Server"
    assert response.json()["severity"] == "Critical"


def test_get_findings(client):
    client.post(
        "/findings/",
        json={
            "title": "Missing MFA",
            "affected_asset": "ADMIN-01",
            "severity": "High"
        }
    )

    response = client.get("/findings/")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_single_finding(client):
    create_response = client.post(
        "/findings/",
        json={
            "title": "Weak SSH Configuration",
            "affected_asset": "LINUX-01",
            "severity": "Medium"
        }
    )

    finding_id = create_response.json()["id"]

    response = client.get(f"/findings/{finding_id}")

    assert response.status_code == 200
    assert response.json()["title"] == "Weak SSH Configuration"


def test_update_finding(client):
    create_response = client.post(
        "/findings/",
        json={
            "title": "Outdated Software",
            "affected_asset": "SERVER-02",
            "severity": "Low"
        }
    )

    finding_id = create_response.json()["id"]

    response = client.put(
        f"/findings/{finding_id}",
        json={"status": "Resolved"}
    )

    assert response.status_code == 200
    assert response.json()["status"] == "Resolved"


def test_delete_finding(client):
    create_response = client.post(
        "/findings/",
        json={
            "title": "Test Finding",
            "affected_asset": "SERVER-03",
            "severity": "Low"
        }
    )

    finding_id = create_response.json()["id"]

    response = client.delete(f"/findings/{finding_id}")

    assert response.status_code == 200

    get_response = client.get(f"/findings/{finding_id}")

    assert get_response.status_code == 404


def test_invalid_severity_rejected(client):
    response = client.post(
        "/findings/",
        json={
            "title": "Invalid Finding",
            "affected_asset": "SERVER-04",
            "severity": "Super Critical"
        }
    )

    assert response.status_code == 422


def test_nonexistent_finding_returns_404(client):
    response = client.get("/findings/999")

    assert response.status_code == 404