"""Minimal verified fixture schema for offline/CI pipeline tests.

Hard limit: EXACTLY 2 realistic mock fixtures per category (no bloated data lists).
Categories: Smartphones, Laptops/PCs, Chips/OS, Gaming Errors, Software/OS,
Audio/TVs, Home Appliances (14 total).
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any, Dict, List

FIXTURE_CATEGORIES: List[str] = [
    "Smartphones",
    "Laptops/PCs",
    "Chips/OS",
    "Gaming Errors",
    "Software/OS",
    "Audio/TVs",
    "Home Appliances",
]


@dataclass(frozen=True)
class MockFixture:
    fixture_id: str
    category: str
    brand: str
    model: str
    symptom: str
    source_name: str
    source_url: str
    verified: bool
    last_checked: str
    notes: str

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


MOCK_FIXTURES: List[MockFixture] = [
    # Smartphones (2)
    MockFixture(
        fixture_id="phone-01",
        category="Smartphones",
        brand="Samsung",
        model="Galaxy S24 Ultra",
        symptom="USB-C moisture detected warning when dry",
        source_name="Official Samsung Support Portal",
        source_url="https://www.samsung.com/support/",
        verified=True,
        last_checked="2027-01-01T00:00:00Z",
        notes="External port inspection and cache check; verify regional SKU before any hardware swap.",
    ),
    MockFixture(
        fixture_id="phone-02",
        category="Smartphones",
        brand="Fairphone",
        model="Fairphone 5",
        symptom="Not charging after drop",
        source_name="Official Fairphone Support Portal",
        source_url="https://support.fairphone.com/",
        verified=True,
        last_checked="2027-01-01T00:00:00Z",
        notes="Modular design; link user to official repair guide only.",
    ),
    # Laptops/PCs (2)
    MockFixture(
        fixture_id="laptop-01",
        category="Laptops/PCs",
        brand="ASUS",
        model="TUF Gaming A15",
        symptom="Wi-Fi adapter vanishes after sleep",
        source_name="Official ASUS Support Portal",
        source_url="https://www.asus.com/support/",
        verified=True,
        last_checked="2027-01-01T00:00:00Z",
        notes="EC reset and WLAN driver check; verify exact sub-model on bottom sticker.",
    ),
    MockFixture(
        fixture_id="laptop-02",
        category="Laptops/PCs",
        brand="Lenovo",
        model="Legion 5",
        symptom="Laptop won't boot past black screen",
        source_name="Lenovo PSREF",
        source_url="https://psref.lenovo.com/",
        verified=True,
        last_checked="2027-01-01T00:00:00Z",
        notes="Static discharge & Novo button BIOS check; verify 10-char MTM.",
    ),
    # Chips/OS (2)
    MockFixture(
        fixture_id="chip-01",
        category="Chips/OS",
        brand="NVIDIA",
        model="GeForce RTX Series",
        symptom="Display driver nvlddmkm timeout crash",
        source_name="NVIDIA Driver Support",
        source_url="https://www.nvidia.com/en-us/drivers/",
        verified=True,
        last_checked="2027-01-01T00:00:00Z",
        notes="Clean driver reinstall and temperature check.",
    ),
    MockFixture(
        fixture_id="chip-02",
        category="Chips/OS",
        brand="AMD",
        model="Ryzen / Radeon",
        symptom="Adrenalin driver timeout after Windows Update",
        source_name="AMD Support",
        source_url="https://www.amd.com/en/support/",
        verified=True,
        last_checked="2027-01-01T00:00:00Z",
        notes="Reinstall official chipset and Adrenalin drivers directly.",
    ),
    # Gaming Errors (2)
    MockFixture(
        fixture_id="game-01",
        category="Gaming Errors",
        brand="Windows",
        model="Valorant / Vanguard",
        symptom="VAN 9001 Secure Boot / TPM 2.0 required",
        source_name="Microsoft Windows Support",
        source_url="https://support.microsoft.com/windows",
        verified=True,
        last_checked="2027-01-01T00:00:00Z",
        notes="Verify UEFI mode, TPM 2.0, and BitLocker recovery key backup first.",
    ),
    MockFixture(
        fixture_id="game-02",
        category="Gaming Errors",
        brand="Windows",
        model="Steam Client",
        symptom="Disk Write Error while updating game",
        source_name="Microsoft Windows Support",
        source_url="https://support.microsoft.com/windows",
        verified=True,
        last_checked="2027-01-01T00:00:00Z",
        notes="Check disk free space, folder permissions, and drive SMART status.",
    ),
    # Software/OS (2)
    MockFixture(
        fixture_id="sw-01",
        category="Software/OS",
        brand="Microsoft",
        model="Windows 11",
        symptom="Task Manager stuck at 100% Disk usage",
        source_name="Microsoft Windows Support",
        source_url="https://support.microsoft.com/windows",
        verified=True,
        last_checked="2027-01-01T00:00:00Z",
        notes="Inspect Resource Monitor queue length and SMART health.",
    ),
    MockFixture(
        fixture_id="sw-02",
        category="Software/OS",
        brand="Microsoft",
        model="Windows 10/11",
        symptom="BSOD CRITICAL_PROCESS_DIED",
        source_name="Microsoft Windows Support",
        source_url="https://support.microsoft.com/windows",
        verified=True,
        last_checked="2027-01-01T00:00:00Z",
        notes="Run SFC/DISM from WinRE and inspect Event Viewer BugCheck log.",
    ),
    # Audio/TVs (2)
    MockFixture(
        fixture_id="av-01",
        category="Audio/TVs",
        brand="LG",
        model="Smart TV (HDMI)",
        symptom="No signal on HDMI 2.1 input",
        source_name="Official LG Support Portal",
        source_url="https://www.lg.com/support/",
        verified=True,
        last_checked="2027-01-01T00:00:00Z",
        notes="Test certified cable directly bypassing splitters; never open SMPS enclosure.",
    ),
    MockFixture(
        fixture_id="av-02",
        category="Audio/TVs",
        brand="Windows",
        model="Bluetooth Headset",
        symptom="Muffled audio stuck in Hands-Free Telephony",
        source_name="Microsoft Windows Support",
        source_url="https://support.microsoft.com/windows",
        verified=True,
        last_checked="2027-01-01T00:00:00Z",
        notes="Disable HFP AG Audio profile to restore A2DP stereo.",
    ),
    # Home Appliances (2)
    MockFixture(
        fixture_id="app-01",
        category="Home Appliances",
        brand="LG",
        model="Front-Load Washer",
        symptom="OE drainage error",
        source_name="Official LG Support Portal",
        source_url="https://www.lg.com/support/",
        verified=True,
        last_checked="2027-01-01T00:00:00Z",
        notes="External checks only when unplugged: clean bottom-LEFT drain filter and check hose kink.",
    ),
    MockFixture(
        fixture_id="app-02",
        category="Home Appliances",
        brand="Samsung",
        model="EcoBubble Washer",
        symptom="5E / 5C drainage error",
        source_name="Official Samsung Support Portal",
        source_url="https://www.samsung.com/support/",
        verified=True,
        last_checked="2027-01-01T00:00:00Z",
        notes="External checks only when unplugged: clear bottom-RIGHT debris filter; verify nameplate on OEM portal.",
    ),
]


def get_fixtures_by_category(category: str) -> List[Dict[str, Any]]:
    return [f.to_dict() for f in MOCK_FIXTURES if f.category == category]
