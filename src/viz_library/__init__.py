"""viz_library: reusable matplotlib visualization helpers with shared standards."""
from .plots import bar_plot, histogram, line_plot, scatter_plot
from .standards import STANDARDS, VizStandards, use_style

__all__ = [
    "line_plot",
    "bar_plot",
    "scatter_plot",
    "histogram",
    "STANDARDS",
    "VizStandards",
    "use_style",
]
