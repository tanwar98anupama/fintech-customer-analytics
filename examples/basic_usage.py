"""Example usage of viz_library's plotting functions on generated data.

Run with: python examples/basic_usage.py
Output is written to examples/generated-output/ (ignored by Git).
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # headless-safe; no interactive display required

import matplotlib.pyplot as plt
import numpy as np

from viz_library import bar_plot, histogram, line_plot, scatter_plot, use_style

OUTPUT_DIR = Path(__file__).parent / "generated-output"


def main() -> None:
    OUTPUT_DIR.mkdir(exist_ok=True)
    rng = np.random.default_rng(seed=42)

    months = np.arange(1, 13)
    revenue = np.cumsum(rng.normal(loc=500, scale=80, size=12)) + 2000
    segments = ["Champions", "At-Risk", "New", "Lost"]
    segment_counts = [420, 180, 260, 140]
    clv = rng.gamma(shape=2.0, scale=300.0, size=500)
    tenure = rng.uniform(1, 36, size=200)
    spend = tenure * rng.uniform(15, 45) + rng.normal(0, 200, size=200)

    with use_style():
        fig, axes = plt.subplots(2, 2, figsize=(11, 8))

        line_plot(months, revenue, ax=axes[0, 0], title="Monthly Revenue",
                  xlabel="Month", ylabel="Revenue (USD)")
        bar_plot(segments, segment_counts, ax=axes[0, 1], title="Customer Segments",
                 xlabel="Segment", ylabel="Customers")
        scatter_plot(tenure, spend, ax=axes[1, 0], title="Tenure vs. Spend",
                     xlabel="Tenure (months)", ylabel="Total Spend (USD)")
        histogram(clv, bins=25, ax=axes[1, 1], title="Customer Lifetime Value",
                  xlabel="CLV (USD)", ylabel="Frequency")

        fig.tight_layout()
        output_path = OUTPUT_DIR / "basic_usage.png"
        fig.savefig(output_path)
        plt.close(fig)

    print(f"Saved example figure to {output_path}")


if __name__ == "__main__":
    main()
