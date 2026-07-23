"""Tests for viz_library.plots."""
import numpy as np
import pandas as pd
import pytest
from matplotlib.axes import Axes

from viz_library import bar_plot, histogram, line_plot, scatter_plot

X = [1, 2, 3, 4]
Y = [10, 20, 15, 25]
CATEGORIES = ["A", "B", "C", "D"]


@pytest.fixture(autouse=True)
def _close_figures():
    yield
    import matplotlib.pyplot as plt

    plt.close("all")


@pytest.mark.parametrize(
    "func, args",
    [(line_plot, (X, Y)), (bar_plot, (CATEGORIES, Y)), (scatter_plot, (X, Y)), (histogram, (Y,))],
)
def test_creates_axes_when_none_supplied(func, args):
    ax = func(*args)
    assert isinstance(ax, Axes)


@pytest.mark.parametrize(
    "func, args",
    [(line_plot, (X, Y)), (bar_plot, (CATEGORIES, Y)), (scatter_plot, (X, Y)), (histogram, (Y,))],
)
def test_reuses_caller_provided_axes(func, args):
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots()
    result = func(*args, ax=ax)
    assert result is ax


def test_line_plot_sets_title_and_labels():
    ax = line_plot(X, Y, title="Revenue", xlabel="Month", ylabel="USD")
    assert ax.get_title() == "Revenue"
    assert ax.get_xlabel() == "Month"
    assert ax.get_ylabel() == "USD"
    np.testing.assert_array_equal(ax.lines[0].get_xdata(), X)
    np.testing.assert_array_equal(ax.lines[0].get_ydata(), Y)


def test_bar_plot_accepts_pandas_series():
    values = pd.Series(Y)
    ax = bar_plot(CATEGORIES, values, title="Segments")
    assert ax.get_title() == "Segments"
    assert len(ax.patches) == len(CATEGORIES)


def test_scatter_plot_mismatched_lengths_raises_value_error():
    with pytest.raises(ValueError):
        scatter_plot([1, 2, 3], [1, 2])


def test_line_plot_invalid_type_raises_type_error():
    with pytest.raises(TypeError):
        line_plot(5, [1, 2, 3])


def test_histogram_invalid_bins_raises_value_error():
    with pytest.raises(ValueError):
        histogram(Y, bins=0)
    with pytest.raises(ValueError):
        histogram(Y, bins=-3)
    with pytest.raises(ValueError):
        histogram(Y, bins="10")


def test_histogram_empty_data_raises_value_error():
    with pytest.raises(ValueError):
        histogram([])


def test_invalid_ax_type_raises_type_error():
    with pytest.raises(TypeError):
        line_plot(X, Y, ax="not-an-axes")


def test_plots_never_call_show(monkeypatch):
    import matplotlib.pyplot as plt

    called = {"show": False}

    def fake_show(*args, **kwargs):
        called["show"] = True

    monkeypatch.setattr(plt, "show", fake_show)
    line_plot(X, Y)
    bar_plot(CATEGORIES, Y)
    scatter_plot(X, Y)
    histogram(Y)
    assert called["show"] is False
