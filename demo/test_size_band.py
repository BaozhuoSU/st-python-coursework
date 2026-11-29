import os

import pytest

from demo.size_band import size_band


@pytest.mark.parametrize(("quantity", "expected"), [(4, "small"), (5, "large")])
def test_boundary(quantity, expected):
    assert size_band(quantity) == expected


@pytest.mark.skipif(
    os.environ.get("ST_DEMO_FAIL") != "1",
    reason="failure demonstration is off",
)
def test_demo_failure():
    # Deliberately false expectation to demonstrate failure recording.
    assert size_band(5) == "small"
