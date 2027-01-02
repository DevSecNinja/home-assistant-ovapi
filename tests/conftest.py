"""Deterministic synthetic Home Assistant fixtures."""

import pytest

# A failing test prints its ID in full, and pytest 9.0 (the minimum fixture's
# pin) doesn't shorten large parameter values. A megabyte-long ID stalls the
# GitHub Actions log stream until the job times out.
MAX_NODEID_LENGTH = 1000


def pytest_collection_modifyitems(items: list[pytest.Item]) -> None:
    """Fail collection when a parameter value leaks into an oversized test ID."""
    oversized = [item for item in items if len(item.nodeid) > MAX_NODEID_LENGTH]
    if oversized:
        names = ", ".join(f"{item.nodeid[:80]}..." for item in oversized)
        raise pytest.UsageError(
            f"Test IDs longer than {MAX_NODEID_LENGTH} characters; "
            f"give these parametrize cases explicit ids: {names}"
        )


@pytest.fixture(autouse=True)
def custom_integrations(enable_custom_integrations: None) -> None:
    """Enable the custom integration without replacing HA interfaces."""


@pytest.fixture
def api(aioclient_mock):
    """Intercept upstream HTTP; unmatched network requests fail."""
    return aioclient_mock


@pytest.fixture
def payload() -> dict:
    """Synthetic source shape; never capture real OVAPI responses."""
    return {
        "01234567": {
            "Passes": {
                "SYNTHETIC_TRIP": {
                    "TransportType": "TRAM",
                    "LinePublicNumber": "X1",
                    "DestinationName50": "Synthetic destination",
                    "TargetDepartureTime": "2030-01-15T13:10:00",
                    "ExpectedDepartureTime": "2030-01-15T13:12:00",
                    "TripStopStatus": "DRIVING",
                    "JourneyStopType": "INTERMEDIATE",
                }
            }
        }
    }
