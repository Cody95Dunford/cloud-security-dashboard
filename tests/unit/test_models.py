from app.models import Finding


def test_finding_model_creation():
    finding = Finding(
        title="Missing MFA",
        description="Administrator accounts lack MFA",
        affected_asset="ADMIN-01",
        severity="High",
        status="Open"
    )

    assert finding.title == "Missing MFA"
    assert finding.affected_asset == "ADMIN-01"
    assert finding.severity == "High"
    assert finding.status == "Open"