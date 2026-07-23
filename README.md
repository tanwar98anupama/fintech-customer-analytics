# Fintech Customer Analytics Dashboard

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/tanwar98anupama/fintech-customer-analytics/blob/main/fintech_customer_analytics.ipynb)

A comprehensive customer analytics system for fintech companies using Python. This project analyzes transaction patterns, segments customers, predicts churn, and calculates lifetime value to drive data-driven business decisions.

##  Project Overview

This project demonstrates key business analyst skills for the fintech industry:
- **RFM Analysis** - Segment customers by Recency, Frequency, and Monetary value
- **Customer Segmentation** - Identify Champions, At-Risk, and Lost customers
- **CLV Calculation** - Predict customer lifetime value over 12 months
- **Churn Prediction** - Identify customers at risk of leaving
- **Cohort Analysis** - Track retention rates over time

##  Key Insights

From analyzing 1,000 customers and 50,000+ transactions:

- **Customer Segmentation**: Identified 6 distinct customer segments including Champions (15%) and At-Risk customers (10%)
- **Revenue Concentration**: Top 20% of customers generate 60%+ of revenue
- **Churn Risk**: Detected high-value customers at risk, representing significant potential revenue loss
- **Retention Patterns**: Month-3 retention analysis reveals critical onboarding period

##  Technologies Used

- **Python** - Core programming language
- **Pandas** - Data manipulation and analysis
- **NumPy** - Numerical computations
- **Plotly** - Interactive data visualizations
- **Faker** - Synthetic data generation

##  Business Applications

This analysis enables:
- **Targeted Marketing**: Customized campaigns for each customer segment
- **Retention Strategy**: Win-back campaigns for At-Risk high-value customers
- **Resource Allocation**: Focus efforts on high-CLV customers
- **Product Development**: Identify and fix onboarding issues based on cohort drop-offs
- **Revenue Forecasting**: Project future revenue based on CLV calculations

##  Sample Visualizations

### Customer Segmentation Distribution
![Customer Segments](Segment_Chart.png)

### Customer Lifetime Value by Segment
![CLV Analysis](clv_chart.png)

### Cohort Retention Heatmap
![Cohort Analysis](cohort_heatmap.png)

##  How to Run

### Option 1: Google Colab (Recommended for Beginners)
1. Click on the `.ipynb` file above
2. Click "Open in Colab" badge
3. Run all cells in order (Cell > Run All)

### Option 2: Local Environment
```bash
# Install required packages
pip install pandas numpy plotly faker

# Open Jupyter Notebook
jupyter notebook fintech_customer_analytics.ipynb
```

##  Project Structure
```
fintech-customer-analytics/
├── CLAUDE.md                                   # Project rules for AI-assisted development
├── pyproject.toml                              # viz_library packaging config
├── fintech_customer_analytics_updated.ipynb    # Main analysis notebook
├── README.md                                   # Project documentation
├── *.png                                       # Project visualizations
├── src/viz_library/                             # Reusable matplotlib plotting package
│   ├── __init__.py
│   ├── standards.py                             # Visualization standards + use_style()
│   └── plots.py                                 # line_plot, bar_plot, scatter_plot, histogram
├── tests/                                       # pytest test suite for viz_library
└── examples/basic_usage.py                      # viz_library usage example
```

##  `viz_library` — Reusable Visualization Package

`viz_library` is a small, self-contained matplotlib package (`src/viz_library/`, capped at 200 lines of source)
that provides consistent, reusable plotting functions and visual standards for this project's charts.

### Installation (editable)
```bash
python -m pip install -e ".[dev]"
```

### Dependencies
Runtime: `matplotlib`, `pandas`, `numpy` (Python >= 3.9). Dev/test: `pytest`.

### Quick start
```python
from viz_library import line_plot, bar_plot, scatter_plot, histogram, use_style

months = [1, 2, 3, 4]
revenue = [1000, 1200, 1150, 1400]

# Each function creates its own figure/Axes if ax is not supplied, and returns the Axes.
ax = line_plot(months, revenue, title="Monthly Revenue", xlabel="Month", ylabel="USD")

segments = ["Champions", "At-Risk", "New", "Lost"]
counts = [420, 180, 260, 140]
ax = bar_plot(segments, counts, title="Customer Segments", xlabel="Segment", ylabel="Customers")

ax = scatter_plot(months, revenue, title="Tenure vs. Spend")

data = [10, 12, 9, 15, 20, 18, 11, 14]
ax = histogram(data, bins=5, title="CLV Distribution")

# Apply package-wide visual standards explicitly around any matplotlib code:
with use_style():
    ...
```

### Supplying an existing Axes
Every public function accepts `ax=None` by default (creating a new figure/Axes), or an existing
`matplotlib.axes.Axes` to draw into and return unchanged — useful for building subplot grids:
```python
import matplotlib.pyplot as plt
fig, axes = plt.subplots(1, 2)
line_plot(months, revenue, ax=axes[0])
bar_plot(segments, counts, ax=axes[1])
```

### Visualization standards
`viz_library.standards.STANDARDS` defines sensible defaults (figure size, DPI, title/axis/tick font
sizes, line width, marker size, grid visibility/transparency, color palette, and tight-layout
behavior). Importing the package never mutates global matplotlib `rcParams`; call
`use_style()` (a context manager) to apply the standards explicitly and have them revert on exit.

### Run tests
```bash
pytest -q
```

### Run the example
```bash
python examples/basic_usage.py
```
Generated figures are written to `examples/generated-output/`, which is excluded from Git.

##  Key Learnings

### Technical Skills
- Data manipulation with pandas (groupby, merge, pivot)
- Statistical analysis (percentiles, aggregations)
- Data visualization with Plotly
- Working with datetime data

### Business Skills
- Understanding customer behavior patterns
- Translating data into actionable insights
- Creating business-focused metrics (RFM, CLV, retention)
- Presenting findings for stakeholder decision-making

##  Future Enhancements

Potential improvements:
- [ ] Add machine learning for churn prediction
- [ ] Build interactive Streamlit dashboard
- [ ] Integrate real transaction data via API
- [ ] Add A/B test simulation framework
- [ ] Create automated reporting system

##  About Me

I'm a data analyst specializing in fintech analytics with a focus on customer behavior and business intelligence. This project demonstrates my ability to:
- Transform raw transaction data into actionable insights
- Build customer segmentation frameworks
- Calculate and interpret key business metrics
- Present complex analyses in clear, business-friendly terms

##  Contact

- **LinkedIn**: [linkedin.com/in/anupama-rathod](https://www.linkedin.com/in/anupama-rathod/)
- **Email**: tanwar98anupama@gmail.com
- **Portfolio**: https://github.com/tanwar98anupama

---

⭐ If you found this project helpful, please give it a star!
