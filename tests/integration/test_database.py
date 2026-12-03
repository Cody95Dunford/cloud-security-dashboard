from app.models import Finding

def test_finding_persists_in_database(client, test_db):
    response = client.post(
        "/findings/",
        json={
            "title": "Missing Security Updates",
            "affected_asset": "WIN-SRV-05",
            "severity": "High"
        }
    )

    assert response.status_code == 201

    finding = test_db.query(Finding).filter_by(
        title="Missing Security Updates"
    ).first()

    assert finding is not None
    assert finding.affected_asset == "WIN-SRV-05"