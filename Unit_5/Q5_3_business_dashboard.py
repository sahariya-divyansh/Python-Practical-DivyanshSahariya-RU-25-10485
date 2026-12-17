# Name    : Divyansh Sahariya
# Roll No : RU-25-10485
# Unit    : 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question: 5.3 - Executive Business Analytics Dashboard

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

BASE = os.path.dirname(os.path.abspath(__file__))


def lakhs(x, pos):
    return f"₹{x / 100000:.1f}L"


def thousands(x, pos):
    return f"₹{x / 1000:.0f}K"


def build_data():
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
              "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    ad_spend = np.array([42, 38, 45, 50, 48, 55, 60, 58, 52, 70, 85, 90]) * 1000
    revenue = np.array([5.2, 4.9, 5.6, 6.1, 5.9, 6.6, 7.2, 7.0, 6.4, 8.1, 9.6, 10.3]) * 100000
    expenses = np.array([4.1, 4.0, 4.3, 4.6, 4.5, 4.9, 5.2, 5.1, 4.9, 5.8, 6.7, 7.1]) * 100000
    monthly = pd.DataFrame({
        "Month": months,
        "Revenue": revenue,
        "Expenses": expenses,
        "Ad_Spend": ad_spend,
    })
    monthly["Profit"] = monthly["Revenue"] - monthly["Expenses"]

    category = pd.Series({
        "Electronics": 2850000,
        "Clothing": 1920000,
        "Home & Kitchen": 1460000,
        "Books": 640000,
        "Sports": 980000,
    })

    rng = np.random.default_rng(10485)
    order_values = rng.lognormal(mean=7.3, sigma=0.55, size=1500)   # ~1500 order values in Rs
    return monthly, category, order_values


def main():
    monthly, category, orders = build_data()
    print(monthly.to_string(index=False))
    print(f"\nTotal revenue : Rs {monthly['Revenue'].sum():,.0f}")
    print(f"Total profit  : Rs {monthly['Profit'].sum():,.0f}")
    print(f"Best month    : {monthly.loc[monthly['Profit'].idxmax(), 'Month']}")
    print(f"Corr(ad spend, profit) = {monthly['Ad_Spend'].corr(monthly['Profit']):.3f}")
    monthly.to_csv(os.path.join(BASE, "monthly_business_data.csv"), index=False)

    plt.rcParams.update({"font.family": "DejaVu Sans", "axes.titleweight": "bold",
                         "axes.titlesize": 12, "axes.spines.top": False,
                         "axes.spines.right": False})

    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle("Executive Business Analytics Dashboard - FY 2026",
                 fontsize=18, fontweight="bold", color="#1b2a49")

    # (1) line plot - revenue vs expenses
    ax = axes[0, 0]
    ax.plot(monthly["Month"], monthly["Revenue"], marker="o", color="#2e86de", lw=2.5, label="Revenue")
    ax.plot(monthly["Month"], monthly["Expenses"], marker="s", color="#ee5253", lw=2.5, label="Expenses")
    ax.fill_between(monthly["Month"], monthly["Expenses"], monthly["Revenue"],
                    color="#10ac84", alpha=0.15, label="Profit margin")
    ax.set_title("Monthly Revenue vs Expenses")
    ax.set_xlabel("Month")
    ax.set_ylabel("Amount")
    ax.yaxis.set_major_formatter(FuncFormatter(lakhs))
    ax.legend(loc="upper left")
    ax.grid(alpha=0.4)

    # (2) scatter plot - ad spend vs profit
    ax = axes[0, 1]
    sc = ax.scatter(monthly["Ad_Spend"], monthly["Profit"], s=monthly["Revenue"] / 4000,
                    c=range(12), cmap="viridis", edgecolor="black", alpha=0.85, label="Month")
    m, c = np.polyfit(monthly["Ad_Spend"], monthly["Profit"], 1)
    xs = np.linspace(monthly["Ad_Spend"].min(), monthly["Ad_Spend"].max(), 50)
    ax.plot(xs, m * xs + c, "--", color="#ee5253", label="Trend line")
    for _, row in monthly.iterrows():
        ax.annotate(row["Month"], (row["Ad_Spend"], row["Profit"]),
                    textcoords="offset points", xytext=(6, 6), fontsize=8)
    ax.set_title("Advertising Spend vs Profit")
    ax.set_xlabel("Ad Spend")
    ax.set_ylabel("Profit")
    ax.xaxis.set_major_formatter(FuncFormatter(thousands))
    ax.yaxis.set_major_formatter(FuncFormatter(lakhs))
    ax.legend(loc="upper left")
    ax.grid(alpha=0.4)
    fig.colorbar(sc, ax=ax, label="Month number (0 = Jan)")

    # (3) bar chart - category-wise sales
    ax = axes[1, 0]
    cat = category.sort_values()
    bars = ax.barh(cat.index, cat.values, color=plt.cm.Blues(np.linspace(0.4, 0.9, len(cat))),
                   edgecolor="black", label="Annual sales")
    for b in bars:
        ax.text(b.get_width() + 30000, b.get_y() + b.get_height() / 2,
                f"₹{b.get_width() / 100000:.1f}L", va="center", fontsize=9)
    ax.set_title("Category-wise Sales")
    ax.set_xlabel("Sales")
    ax.xaxis.set_major_formatter(FuncFormatter(lakhs))
    ax.set_xlim(0, cat.max() * 1.18)
    ax.legend(loc="lower right")
    ax.grid(axis="x", alpha=0.4)

    # (4) histogram - order values
    ax = axes[1, 1]
    ax.hist(orders, bins=40, color="#feca57", edgecolor="#5f4b00", alpha=0.9, label="Orders")
    ax.axvline(np.mean(orders), color="#ee5253", ls="--", lw=2, label=f"Mean ₹{np.mean(orders):,.0f}")
    ax.axvline(np.median(orders), color="#2e86de", ls=":", lw=2, label=f"Median ₹{np.median(orders):,.0f}")
    ax.set_title("Order Value Distribution")
    ax.set_xlabel("Order Value (₹)")
    ax.set_ylabel("Number of Orders")
    ax.xaxis.set_major_formatter(FuncFormatter(lambda x, p: f"₹{x:,.0f}"))
    ax.legend()
    ax.grid(alpha=0.4)

    fig.tight_layout(rect=[0, 0, 1, 0.95])
    fig.savefig(os.path.join(BASE, "dashboard.png"), dpi=200)
    plt.close(fig)
    print("\nDashboard saved as dashboard.png")


if __name__ == "__main__":
    main()
