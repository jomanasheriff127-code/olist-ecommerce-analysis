import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.ticker import FuncFormatter
from pathlib import Path

data_dir = Path("results/csv")
visuals_dir = Path("visuals")
visuals_dir.mkdir(exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 11,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.spines.left": False,
    "axes.spines.bottom": False
})

# Monthly sales trend
monthly = pd.read_csv(
    data_dir / "advanced_analysis_01.csv"
)

monthly["sales_month"] = pd.to_datetime(
    monthly["sales_month"]
)

monthly = monthly.sort_values("sales_month")

fig, ax = plt.subplots(figsize=(12, 6))

ax.plot(
    monthly["sales_month"],
    monthly["total_sales"],
    color="#2563EB",
    linewidth=2.5,
    marker="o",
    markersize=5
)

ax.fill_between(
    monthly["sales_month"],
    monthly["total_sales"],
    alpha=0.08,
    color="#2563EB"
)

peak = monthly.loc[monthly["total_sales"].idxmax()]

ax.annotate(
    f"Peak: R${peak['total_sales']:,.0f}",
    xy=(peak["sales_month"], peak["total_sales"]),
    xytext=(0, 20),
    textcoords="offset points",
    ha="center",
    fontweight="bold",
    color="#1E3A8A"
)

ax.set_title(
    "Monthly Merchandise Sales",
    fontsize=20,
    fontweight="bold",
    loc="left",
    pad=30
)

ax.set_ylabel("Sales (BRL)")
ax.set_ylim(0, monthly["total_sales"].max() * 1.15)

ax.yaxis.set_major_formatter(
    FuncFormatter(lambda x, _: f"R${x / 1000:,.0f}K")
)

ax.xaxis.set_major_locator(
    mdates.MonthLocator(interval=2)
)

ax.xaxis.set_major_formatter(
    mdates.DateFormatter("%b %Y")
)

ax.grid(axis="y", alpha=0.2)
ax.set_axisbelow(True)
ax.tick_params(length=0)

plt.xticks(rotation=30, ha="right")

fig.text(
    0.12, 0.02,
    "Source: Olist E-Commerce Dataset | Delivered orders only",
    fontsize=9,
    color="#64748B"
)

plt.tight_layout(rect=[0, 0.05, 1, 1])

plt.savefig(
    visuals_dir / "01_monthly_sales.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close(fig)

print("01_monthly_sales.png created")

# Year-over-year sales
yoy = pd.read_csv(
    data_dir / "advanced_analysis_03.csv"
).iloc[0]

years = ["Jan-Aug 2017", "Jan-Aug 2018"]
sales = [yoy["previous_sales"], yoy["current_sales"]]

fig, ax = plt.subplots(figsize=(9, 6))

bars = ax.bar(
    years,
    sales,
    color=["#93C5FD", "#2563EB"],
    width=0.5
)

for bar, value in zip(bars, sales):
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        value + max(sales) * 0.025,
        f"R${value / 1000000:.2f}M",
        ha="center",
        fontweight="bold",
        fontsize=13
    )

ax.set_title(
    "Year-over-Year Sales Growth",
    fontsize=20,
    fontweight="bold",
    loc="left",
    pad=30
)

ax.text(
    0.03, 0.92,
    f"+{yoy['sales_growth_pct']:.2f}% growth",
    transform=ax.transAxes,
    fontsize=16,
    fontweight="bold",
    color="#15803D"
)

ax.set_ylabel("Sales (BRL)")
ax.set_ylim(0, max(sales) * 1.25)

ax.yaxis.set_major_formatter(
    FuncFormatter(lambda x, _: f"R${x / 1000000:.0f}M")
)

ax.grid(axis="y", alpha=0.2)
ax.set_axisbelow(True)
ax.tick_params(length=0)

fig.text(
    0.12, 0.02,
    "Source: Olist E-Commerce Dataset | Delivered orders only",
    fontsize=9,
    color="#64748B"
)

plt.tight_layout(rect=[0, 0.05, 1, 1])

plt.savefig(
    visuals_dir / "02_yoy_sales.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close(fig)

print("02_yoy_sales.png created")

# Top product categories
categories = pd.read_csv(
    data_dir / "business_analysis_08.csv"
)

categories = categories.sort_values(
    "total_sales", ascending=True
)

categories["category"] = (
    categories["category"]
    .str.replace("_", " ")
    .str.title()
)

fig, ax = plt.subplots(figsize=(12, 7))

colors = [
    "#2563EB" if value == categories["total_sales"].max()
    else "#93C5FD"
    for value in categories["total_sales"]
]

bars = ax.barh(
    categories["category"],
    categories["total_sales"],
    color=colors,
    height=0.65
)

for bar, value in zip(bars, categories["total_sales"]):
    ax.text(
        value + 20000,
        bar.get_y() + bar.get_height() / 2,
        f"R${value / 1000000:.2f}M",
        va="center",
        fontweight="bold",
        fontsize=10
    )

ax.set_title(
    "Top 10 Product Categories by Sales",
    fontsize=20,
    fontweight="bold",
    loc="left",
    pad=30
)

ax.set_xlabel("Sales (BRL)")
ax.set_xlim(0, categories["total_sales"].max() * 1.25)

ax.xaxis.set_major_formatter(
    FuncFormatter(lambda x, _: f"R${x / 1000000:.1f}M")
)

ax.grid(axis="x", alpha=0.2)
ax.set_axisbelow(True)
ax.tick_params(length=0)

fig.text(
    0.12, 0.02,
    "Source: Olist E-Commerce Dataset | Delivered orders only",
    fontsize=9,
    color="#64748B"
)

plt.tight_layout(rect=[0, 0.05, 1, 1])

plt.savefig(
    visuals_dir / "03_top_categories.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close(fig)

print("03_top_categories.png created")

# Geographic sales
states = pd.read_csv(
    data_dir / "business_analysis_11.csv"
)

state_names = {
    "SP": "São Paulo",
    "RJ": "Rio de Janeiro",
    "MG": "Minas Gerais",
    "RS": "Rio Grande do Sul",
    "PR": "Paraná",
    "SC": "Santa Catarina",
    "BA": "Bahia",
    "DF": "Distrito Federal",
    "GO": "Goiás",
    "ES": "Espírito Santo"
}

total_sales = states["total_sales"].sum()

top_states = states.nlargest(
    10, "total_sales"
).sort_values("total_sales")

top_states["state_name"] = (
    top_states["state"].map(state_names)
    .fillna(top_states["state"])
)

fig, ax = plt.subplots(figsize=(12, 7))

colors = [
    "#2563EB" if state == "SP"
    else "#93C5FD"
    for state in top_states["state"]
]

bars = ax.barh(
    top_states["state_name"],
    top_states["total_sales"],
    color=colors,
    height=0.65
)

for bar, value in zip(bars, top_states["total_sales"]):
    ax.text(
        value + total_sales * 0.008,
        bar.get_y() + bar.get_height() / 2,
        f"R${value / 1000000:.2f}M",
        va="center",
        fontweight="bold",
        fontsize=10
    )

ax.set_title(
    "Top 10 States by Merchandise Sales",
    fontsize=20,
    fontweight="bold",
    loc="left",
    pad=30
)

ax.set_xlabel("Sales (BRL)")
ax.set_xlim(0, top_states["total_sales"].max() * 1.25)

ax.xaxis.set_major_formatter(
    FuncFormatter(lambda x, _: f"R${x / 1000000:.0f}M")
)

ax.grid(axis="x", alpha=0.2)
ax.set_axisbelow(True)
ax.tick_params(length=0)

fig.text(
    0.12, 0.02,
    "Source: Olist E-Commerce Dataset | Delivered orders only",
    fontsize=9,
    color="#64748B"
)

plt.tight_layout(rect=[0, 0.05, 1, 1])

plt.savefig(
    visuals_dir / "04_geographic_sales.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close(fig)

print("04_geographic_sales.png created")
# Customer segmentation
segments = pd.read_csv(
    data_dir / "advanced_analysis_04.csv"
)

fig, ax = plt.subplots(figsize=(11, 7))

colors = [
    "#1D4ED8",
    "#60A5FA",
    "#93C5FD",
    "#DBEAFE"
]

wedges, texts = ax.pie(
    segments["total_sales"],
    colors=colors,
    startangle=90,
    counterclock=False,
    wedgeprops={
        "width": 0.35,
        "edgecolor": "white",
        "linewidth": 2
    }
)

total = segments["total_sales"].sum()

ax.text(
    0, 0.06,
    f"R${total / 1000000:.2f}M",
    ha="center",
    fontsize=23,
    fontweight="bold"
)

ax.text(
    0, -0.10,
    "Total sales",
    ha="center",
    fontsize=12,
    color="#64748B"
)

labels = [
    f"{segment}: {share:.2f}%"
    for segment, share in zip(
        segments["customer_segment"],
        segments["sales_share_pct"]
    )
]

ax.legend(
    wedges,
    labels,
    loc="center left",
    bbox_to_anchor=(1, 0.5),
    frameon=False,
    fontsize=12,
    labelspacing=1.5
)

fig.suptitle(
    "Customer Spending Segmentation",
    fontsize=20,
    fontweight="bold",
    x=0.08,
    ha="left"
)

fig.text(
    0.08, 0.89,
    "Each segment represents approximately 25% of customers",
    fontsize=11,
    color="#64748B"
)

fig.text(
    0.08, 0.02,
    "Source: Olist E-Commerce Dataset | Delivered orders only",
    fontsize=9,
    color="#64748B"
)

plt.tight_layout(rect=[0, 0.05, 1, 0.86])

plt.savefig(
    visuals_dir / "05_customer_segmentation.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close(fig)

print("05_customer_segmentation.png created")
# Customer retention
retention = pd.read_csv(
    data_dir / "business_analysis_14.csv"
).iloc[0]

counts = [
    retention["one_time_customers"],
    retention["repeat_customers"]
]

total_customers = retention["total_customers"]
repeat_rate = retention["repeat_customer_rate"]

fig, ax = plt.subplots(figsize=(11, 7))

wedges, texts = ax.pie(
    counts,
    colors=["#DBEAFE", "#2563EB"],
    startangle=90,
    counterclock=False,
    wedgeprops={
        "width": 0.35,
        "edgecolor": "white",
        "linewidth": 2
    }
)

ax.text(
    0, 0.06,
    f"{repeat_rate:.2f}%",
    ha="center",
    fontsize=30,
    fontweight="bold",
    color="#2563EB"
)

ax.text(
    0, -0.12,
    "Repeat purchase rate",
    ha="center",
    fontsize=11,
    color="#64748B"
)

labels = [
    f"One-time: {counts[0]:,.0f} ({100 - repeat_rate:.2f}%)",
    f"Repeat: {counts[1]:,.0f} ({repeat_rate:.2f}%)"
]

ax.legend(
    wedges,
    labels,
    loc="center left",
    bbox_to_anchor=(1, 0.5),
    frameon=False,
    fontsize=12,
    labelspacing=1.5
)

fig.suptitle(
    "Customer Repeat Purchase Rate",
    fontsize=20,
    fontweight="bold",
    x=0.08,
    ha="left"
)

fig.text(
    0.08, 0.89,
    f"Based on {total_customers:,.0f} purchasing customers",
    fontsize=11,
    color="#64748B"
)

fig.text(
    0.08, 0.02,
    "Source: Olist E-Commerce Dataset | Delivered orders only",
    fontsize=9,
    color="#64748B"
)

plt.tight_layout(rect=[0, 0.05, 1, 0.86])

plt.savefig(
    visuals_dir / "06_customer_retention.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close(fig)

print("06_customer_retention.png created")
# Payment methods
payments = pd.read_csv(
    data_dir / "business_analysis_20.csv"
)

payments = payments.sort_values(
    "total_payment_value", ascending=True
)

payments["payment_type"] = (
    payments["payment_type"]
    .str.replace("_", " ")
    .str.title()
)

total_payment = payments["total_payment_value"].sum()

fig, ax = plt.subplots(figsize=(11, 6))

colors = [
    "#2563EB" if method == "Credit Card"
    else "#93C5FD"
    for method in payments["payment_type"]
]

bars = ax.barh(
    payments["payment_type"],
    payments["total_payment_value"],
    color=colors,
    height=0.55
)

for bar, value in zip(
    bars, payments["total_payment_value"]
):
    share = value * 100 / total_payment

    ax.text(
        value + total_payment * 0.015,
        bar.get_y() + bar.get_height() / 2,
        f"R${value / 1000000:.2f}M ({share:.2f}%)",
        va="center",
        fontweight="bold",
        fontsize=11
    )

ax.set_title(
    "Payment Method Distribution",
    fontsize=20,
    fontweight="bold",
    loc="left",
    pad=30
)

ax.set_xlabel("Recorded Payment Value (BRL)")

ax.set_xlim(
    0, payments["total_payment_value"].max() * 1.35
)

ax.xaxis.set_major_formatter(
    FuncFormatter(lambda x, _: f"R${x / 1000000:.0f}M")
)

ax.grid(axis="x", alpha=0.2)
ax.set_axisbelow(True)
ax.tick_params(length=0)

fig.text(
    0.12, 0.02,
    "Source: Olist E-Commerce Dataset | Delivered orders only",
    fontsize=9,
    color="#64748B"
)

plt.tight_layout(rect=[0, 0.05, 1, 1])

plt.savefig(
    visuals_dir / "07_payment_methods.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close(fig)

print("07_payment_methods.png created")

# Delivery performance
delivery = pd.read_csv(
    data_dir / "business_analysis_23.csv"
).iloc[0]

delays = pd.read_csv(
    data_dir / "business_analysis_24.csv"
).iloc[0]

counts = [
    delivery["on_time_orders"],
    delivery["late_orders"]
]

on_time_rate = delivery["on_time_delivery_rate"]

fig, ax = plt.subplots(figsize=(11, 7))

wedges, texts = ax.pie(
    counts,
    colors=["#2563EB", "#DC2626"],
    startangle=90,
    counterclock=False,
    wedgeprops={
        "width": 0.35,
        "edgecolor": "white",
        "linewidth": 2
    }
)

ax.text(
    0, 0.06,
    f"{on_time_rate:.2f}%",
    ha="center",
    fontsize=28,
    fontweight="bold",
    color="#2563EB"
)

ax.text(
    0, -0.12,
    "On-time delivery rate",
    ha="center",
    fontsize=11,
    color="#64748B"
)

labels = [
    f"On time: {counts[0]:,.0f} ({on_time_rate:.2f}%)",
    f"Late: {counts[1]:,.0f} ({100 - on_time_rate:.2f}%)"
]

ax.legend(
    wedges,
    labels,
    loc="center left",
    bbox_to_anchor=(1, 0.65),
    frameon=False,
    fontsize=12,
    labelspacing=1.5
)

ax.text(
    1.03, 0.30,
    f"Average delivery: {delivery['average_delivery_days']:.2f} days\n"
    f"Average delay: {delays['average_delay_days']:.2f} days",
    transform=ax.transAxes,
    fontsize=11,
    color="#475569",
    linespacing=1.8
)

fig.suptitle(
    "Delivery Performance",
    fontsize=20,
    fontweight="bold",
    x=0.08,
    ha="left"
)

fig.text(
    0.08, 0.89,
    f"Based on {delivery['evaluated_orders']:,.0f} evaluated orders",
    fontsize=11,
    color="#64748B"
)

fig.text(
    0.08, 0.02,
    "Source: Olist E-Commerce Dataset | Delivered orders with valid dates",
    fontsize=9,
    color="#64748B"
)

plt.tight_layout(rect=[0, 0.05, 1, 0.86])

plt.savefig(
    visuals_dir / "08_delivery_performance.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close(fig)

print("08_delivery_performance.png created")

# Delivery punctuality and customer satisfaction
satisfaction = pd.read_csv(
    data_dir / "business_analysis_28.csv"
)

satisfaction = satisfaction.set_index(
    "delivery_status"
).loc[["On time", "Late"]].reset_index()

fig, ax = plt.subplots(figsize=(11, 7))

bars = ax.bar(
    satisfaction["delivery_status"],
    satisfaction["average_review_score"],
    color=["#2563EB", "#DC2626"],
    width=0.45
)

for bar, (_, row) in zip(
    bars, satisfaction.iterrows()
):
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 0.10,
        f"{row['average_review_score']:.2f} / 5",
        ha="center",
        fontsize=16,
        fontweight="bold"
    )

    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() / 2,
        f"{row['positive_review_rate']:.2f}%\n"
        "Positive reviews",
        ha="center",
        va="center",
        fontsize=12,
        fontweight="bold",
        color="white"
    )

score_gap = (
    satisfaction.iloc[0]["average_review_score"]
    - satisfaction.iloc[1]["average_review_score"]
)

ax.set_ylim(0, 5.3)
ax.set_ylabel("Average review score")
ax.set_yticks(range(6))
ax.grid(axis="y", alpha=0.2)
ax.set_axisbelow(True)

for spine in ax.spines.values():
    spine.set_visible(False)

fig.suptitle(
    "Customer Satisfaction by Delivery Punctuality",
    fontsize=20,
    fontweight="bold",
    x=0.08,
    ha="left"
)

fig.text(
    0.08, 0.89,
    f"{score_gap:.2f}-point difference in average review scores",
    fontsize=12,
    color="#64748B"
)

fig.text(
    0.08, 0.02,
    "Source: Olist E-Commerce Dataset | Reviewed delivered orders with valid dates",
    fontsize=9,
    color="#64748B"
)

plt.tight_layout(rect=[0, 0.05, 1, 0.86])

plt.savefig(
    visuals_dir / "09_delivery_satisfaction.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close(fig)

print("09_delivery_satisfaction.png created")

# Executive KPI overview
sales = pd.read_csv(
    data_dir / "business_analysis_02.csv"
).iloc[0]

customers = pd.read_csv(
    data_dir / "business_analysis_03.csv"
).iloc[0]

growth = pd.read_csv(
    data_dir / "advanced_analysis_03.csv"
).iloc[0]

delivery = pd.read_csv(
    data_dir / "business_analysis_23.csv"
).iloc[0]

reviews = pd.read_csv(
    data_dir / "business_analysis_27.csv"
).iloc[0]

retention = pd.read_csv(
    data_dir / "business_analysis_14.csv"
).iloc[0]

kpis = [
    (
        "Merchandise Sales",
        f"R${sales['total_sales']/1e6:.2f}M",
        "#2563EB"
    ),
    (
        "Delivered Orders",
        f"{sales['completed_orders']:,.0f}",
        "#0F172A"
    ),
    (
        "Purchasing Customers",
        f"{customers['unique_customers']:,.0f}",
        "#0F172A"
    ),
    (
        "Average Order Value",
        f"R${sales['average_order_value']:,.2f}",
        "#0F172A"
    ),
    (
        "YoY Sales Growth (Jan-Aug)",
        f"{growth['sales_growth_pct']:+.2f}%",
        "#15803D"
    ),
    (
        "Units Sold",
        f"{sales['units_sold']:,.0f}",
        "#0F172A"
    ),
    (
        "On-Time Delivery",
        f"{delivery['on_time_delivery_rate']:.2f}%",
        "#2563EB"
    ),
    (
        "Average Review Score",
        f"{reviews['average_review_score']:.2f}/5",
        "#0F172A"
    ),
    (
        "Repeat Purchase Rate",
        f"{retention['repeat_customer_rate']:.2f}%",
        "#DC2626"
    )
]

fig, ax = plt.subplots(figsize=(14, 8))
fig.patch.set_facecolor("white")
ax.axis("off")

fig.text(
    0.06, 0.93,
    "Olist E-Commerce | Executive Overview",
    fontsize=24,
    fontweight="bold",
    color="#0F172A"
)

fig.text(
    0.06, 0.88,
    "Historical marketplace performance | 2016-2018",
    fontsize=12,
    color="#64748B"
)

from matplotlib.patches import FancyBboxPatch

for i, (label, value, color) in enumerate(kpis):

    row = i // 3
    col = i % 3

    x = 0.06 + col * 0.30
    y = 0.64 - row * 0.23

    card = FancyBboxPatch(
        (x, y),
        0.27,
        0.19,
        boxstyle="round,pad=0.008",
        facecolor="#F8FAFC",
        edgecolor="#E2E8F0",
        linewidth=1,
        transform=fig.transFigure
    )

    fig.add_artist(card)

    fig.text(
        x + 0.018,
        y + 0.135,
        label,
        fontsize=11,
        color="#64748B"
    )

    fig.text(
        x + 0.018,
        y + 0.055,
        value,
        fontsize=27,
        fontweight="bold",
        color=color
    )

fig.text(
    0.06, 0.09,
    "Sales and customer KPIs: delivered orders | "
    "Delivery KPI: valid dates | Reviews: all review records",
    fontsize=9,
    color="#64748B"
)

fig.text(
    0.06, 0.05,
    "Source: Olist E-Commerce Dataset",
    fontsize=10,
    color="#64748B"
)

plt.savefig(
    visuals_dir / "10_executive_overview.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close(fig)

print("10_executive_overview.png created")