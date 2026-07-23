"""Tests for viz_library.standards."""
import matplotlib.pyplot as plt

from viz_library import STANDARDS, VizStandards, use_style


def test_standards_have_sensible_defaults():
    assert STANDARDS.figsize == (8.0, 5.0)
    assert STANDARDS.dpi > 0
    assert STANDARDS.title_fontsize > STANDARDS.tick_fontsize
    assert STANDARDS.line_width > 0
    assert STANDARDS.marker_size > 0
    assert STANDARDS.grid is True
    assert 0 < STANDARDS.grid_alpha <= 1
    assert len(STANDARDS.palette) >= 4
    assert STANDARDS.tight_layout is True


def test_importing_package_does_not_mutate_global_rcparams():
    original_dpi = plt.rcParams["figure.dpi"]
    original_grid = plt.rcParams["axes.grid"]
    with use_style():
        assert plt.rcParams["figure.dpi"] == STANDARDS.dpi
        assert plt.rcParams["axes.grid"] == STANDARDS.grid
    assert plt.rcParams["figure.dpi"] == original_dpi
    assert plt.rcParams["axes.grid"] == original_grid


def test_use_style_accepts_custom_standards():
    custom = VizStandards(dpi=123, title_fontsize=20)
    with use_style(custom):
        assert plt.rcParams["figure.dpi"] == 123
        assert plt.rcParams["axes.titlesize"] == 20
