"""Tests for Shareable Design Deep Links (v2.8.0).

Pins the ?preset=&shape=&radius=&...&metal= contract between the URL
serializer, the one-shot applier, and the real control IDs in
public/index.html — plus the 2.8.0 release version pins.
"""

from __future__ import annotations

import re
from pathlib import Path

from badge3d_coin_generator import __version__

REPO = Path(__file__).resolve().parent.parent
HTML = (REPO / "public" / "index.html").read_text()


def test_release_version_pinned() -> None:
    assert __version__ == "2.8.0"
    assert '"version": "2.8.0"' in (REPO / "package.json").read_text()
    assert "version = \"2.8.0\"" in (REPO / "pyproject.toml").read_text()
    assert "Badge3D Coin Studio v2.8.0" in HTML


def test_design_link_controls_wired() -> None:
    assert 'id="btn-copy-design-link"' in HTML
    assert "onclick=\"copyDesignLink()\"" in HTML
    assert "function copyDesignLink()" in HTML
    assert "function applyDesignFromURL()" in HTML
    assert "__designLinkConsumed" in HTML
    # Applier runs once after engine init on every load.
    assert "applyDesignFromURL();" in HTML


def test_serialized_keys_map_to_real_controls() -> None:
    num_map = re.search(r"DESIGN_LINK_NUM_KEYS = \{(.*?)\};", HTML, re.S).group(1)
    text_map = re.search(r"DESIGN_LINK_TEXT_KEYS = \{(.*?)\};", HTML, re.S).group(1)
    pairs = re.findall(r"(\w+):\s*'([^']+)'", num_map + text_map)
    assert len(pairs) >= 10, f"expected >=10 serialized keys, got {len(pairs)}"
    for _key, control_id in pairs:
        assert f'id="{control_id}"' in HTML, f"missing control #{control_id}"
    assert "param-shape" in HTML and "setMaterial" in HTML


def test_no_new_innerhtml_sinks() -> None:
    # Deep-link code must use value/textContent only; the file's 3
    # pre-existing innerHTML uses are grandfathered, not added to.
    assert HTML.count("innerHTML") == 3


def test_invalid_params_degrade_safely() -> None:
    # Unknown preset/shape/metal must be ignored, numerics clamped.
    assert "PRESETS[preset]" in HTML
    assert "PBR_MATERIALS[metal]" in HTML
    assert "clampToControlRange" in HTML
    assert ".slice(0, 120)" in HTML
