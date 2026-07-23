"""Reusable matplotlib plotting functions built on viz_library standards."""
from __future__ import annotations

from typing import Optional, Sequence

import matplotlib.pyplot as plt
from matplotlib.axes import Axes

from .standards import STANDARDS, use_style


def _validate_lengths(x: Sequence, y: Sequence) -> None:
    try:
        lx, ly = len(x), len(y)
    except TypeError as exc:
        raise TypeError("x and y must be sequences (list, array, or Series)") from exc
    if lx != ly:
        raise ValueError(f"x and y must have the same length, got {lx} and {ly}")


def _validate_non_empty(data: Sequence, name: str) -> None:
    try:
        length = len(data)
    except TypeError as exc:
        raise TypeError(f"{name} must be a sequence (list, array, or Series)") from exc
    if length == 0:
        raise ValueError(f"{name} must not be empty")


def _resolve_axes(ax: Optional[Axes]) -> Axes:
    if ax is not None and not isinstance(ax, Axes):
        raise TypeError(f"ax must be a matplotlib Axes or None, got {type(ax).__name__}")
    if ax is None:
        with use_style():
            _, ax = plt.subplots(figsize=STANDARDS.figsize, dpi=STANDARDS.dpi)
    return ax


def _finalize(ax: Axes, title: Optional[str], xlabel: Optional[str], ylabel: Optional[str]) -> Axes:
    if title:
        ax.set_title(title, fontsize=STANDARDS.title_fontsize)
    if xlabel:
        ax.set_xlabel(xlabel, fontsize=STANDARDS.label_fontsize)
    if ylabel:
        ax.set_ylabel(ylabel, fontsize=STANDARDS.label_fontsize)
    ax.grid(STANDARDS.grid, alpha=STANDARDS.grid_alpha)
    return ax


def line_plot(x: Sequence, y: Sequence, *, ax: Optional[Axes] = None, title: Optional[str] = None,
              xlabel: Optional[str] = None, ylabel: Optional[str] = None,
              color: Optional[str] = None, linewidth: Optional[float] = None) -> Axes:
    """Plot ``y`` against ``x`` as a line and return the Axes used."""
    _validate_lengths(x, y)
    ax = _resolve_axes(ax)
    ax.plot(x, y, color=color or STANDARDS.palette[0], linewidth=linewidth or STANDARDS.line_width)
    return _finalize(ax, title, xlabel, ylabel)


def bar_plot(categories: Sequence, values: Sequence, *, ax: Optional[Axes] = None, title: Optional[str] = None,
             xlabel: Optional[str] = None, ylabel: Optional[str] = None, color: Optional[str] = None) -> Axes:
    """Plot ``values`` as bars for each of ``categories`` and return the Axes used."""
    _validate_lengths(categories, values)
    ax = _resolve_axes(ax)
    ax.bar(categories, values, color=color or STANDARDS.palette[1])
    return _finalize(ax, title, xlabel, ylabel)


def scatter_plot(x: Sequence, y: Sequence, *, ax: Optional[Axes] = None, title: Optional[str] = None,
                  xlabel: Optional[str] = None, ylabel: Optional[str] = None,
                  color: Optional[str] = None, size: Optional[float] = None) -> Axes:
    """Plot ``y`` against ``x`` as points and return the Axes used."""
    _validate_lengths(x, y)
    ax = _resolve_axes(ax)
    ax.scatter(x, y, color=color or STANDARDS.palette[2], s=size or STANDARDS.marker_size ** 2)
    return _finalize(ax, title, xlabel, ylabel)


def histogram(data: Sequence, *, bins: int = 10, ax: Optional[Axes] = None, title: Optional[str] = None,
              xlabel: Optional[str] = None, ylabel: Optional[str] = None, color: Optional[str] = None) -> Axes:
    """Plot a histogram of ``data`` using ``bins`` buckets and return the Axes used."""
    _validate_non_empty(data, "data")
    if not isinstance(bins, int) or isinstance(bins, bool) or bins <= 0:
        raise ValueError(f"bins must be a positive integer, got {bins!r}")
    ax = _resolve_axes(ax)
    ax.hist(data, bins=bins, color=color or STANDARDS.palette[3])
    return _finalize(ax, title, xlabel, ylabel)
