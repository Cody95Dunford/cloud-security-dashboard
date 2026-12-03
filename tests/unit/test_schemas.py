import pytest

from pydantic import ValidationError
from app.schemas import FindingCreate


def test_valid_finding():
    finding = FindingCreate(
        title="Unpatched Windows Server",
        description="Missing security updates",
        affected_asset="WIN-SRV-01",
        severity="Critical",
        status="Open"
    )

    assert finding.title == "Unpatched Windows Server"
    assert finding.severity == "Critical"
    assert finding.status == "Open"


def test_invalid_severity():
    with pytest.raises(ValidationError):
        FindingCreate(
            title="Test Finding",
            affected_asset="SERVER-01",
            severity="Super Critical"
        )


def test_default_status():
    finding = FindingCreate(
        title="Weak SSH Configuration",
        affected_asset="LINUX-01",
        severity="High"
    )

    assert finding.status == "Open"


def test_title_too_short():
    with pytest.raises(ValidationError):
        FindingCreate(
            title="AB",
            affected_asset="SERVER-01",
            severity="High"
        )