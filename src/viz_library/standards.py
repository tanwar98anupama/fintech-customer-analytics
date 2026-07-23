"""Visualization standards for viz_library."""
from __future__ import annotations

from contextlib import contextmanager
from dataclasses import dataclass
from typing import Iterator

import matplotlib.pyplot as plt


@dataclass(frozen=True)
class VizStandards:
    """Default visual constants applied by :func:`use_style`."""

    figsize: tuple[float, float] = (8.0, 5.0)
    dpi: int = 100
    title_fontsize: int = 14
    label_fontsize: int = 12
    tick_fontsize: int = 10
    line_width: float = 2.0
    marker_size: float = 6.0
    grid: bool = True
    grid_alpha: float = 0.3
    palette: tuple[str, ...] = (
        "#4C72B0", "#DD8452", "#55A868", "#C44E52", "#8172B2", "#937860",
    )
    tight_layout: bool = True


STANDARDS = VizStandards()


@contextmanager
def use_style(standards: VizStandards = STANDARDS) -> Iterator[None]:
    """Temporarily apply package plotting standards via matplotlib ``rcParams``.

    Settings revert automatically on exit, so importing or using this
    package never permanently mutates global matplotlib state.
    """
    rc = {
        "figure.figsize": standards.figsize,
        "figure.dpi": standards.dpi,
        "axes.titlesize": standards.title_fontsize,
        "axes.labelsize": standards.label_fontsize,
        "xtick.labelsize": standards.tick_fontsize,
        "ytick.labelsize": standards.tick_fontsize,
        "lines.linewidth": standards.line_width,
        "lines.markersize": standards.marker_size,
        "axes.grid": standards.grid,
        "grid.alpha": standards.grid_alpha,
        "axes.prop_cycle": plt.cycler(color=list(standards.palette)),
        "figure.autolayout": standards.tight_layout,
    }
    with plt.rc_context(rc=rc):
        yield
