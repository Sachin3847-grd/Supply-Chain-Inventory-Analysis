
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Supply Chain Analytics",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Dashboard styling
st.markdown("""
<style>
.main {
    background-color: #F4F7FB;
}
[data-testid="stMetric"] {
    background-color: white;
    border: 1px solid #DCE4EF;
    padding: 16px;
    border-radius: 12px;
}
[data-testid="stSidebar"] {
    background-color: #EAF0F8;
}
h1, h2, h3 {
    color: #163A5F;
}
</style>
""", unsafe_allow_html=True)

sns.set_theme(style="whitegrid")

# =====================================================
# 2. LOAD DATASET
# =====================================================

@st.cache_data
def load_data():

    paths = [
        Path("Cleaned_Data/cleaned_supply_chain.csv"),
        Path("cleaned_supply_chain.csv"),
        Path("Python/cleaned_supply_chain.csv"),
        Path(__file__).resolve().parent.parent /
        "Cleaned_Data/cleaned_supply_chain.csv",
        Path(__file__).resolve().parent /
        "cleaned_supply_chain.csv"
    ]

    file = next((p for p in paths if p.exists()), None)

    if file is None:
        raise FileNotFoundError(
            "cleaned_supply_chain.csv not found. "
            "Check your Cleaned_Data folder."
        )

    data = pd.read_csv(file)

    data.columns = (
        data.columns.astype(str)
        .str.strip()
        .str.lower()
        .str.replace(r"[^a-z0-9]+", "_", regex=True)
        .str.strip("_")
    )

    # Alternative column names
    aliases = {
        "date": ["transaction_date", "order_date"],
        "sku_id": ["sku", "product_id", "product"],
        "warehouse_id": ["warehouse", "warehouse_name"],
        "supplier_id": ["supplier", "supplier_name"],
        "region": ["sales_region"],
        "units_sold": ["quantity_sold", "sales_quantity"],
        "inventory_level": ["stock_level", "inventory"],
        "supplier_lead_time_days": [
            "lead_time", "lead_time_days", "supplier_lead_time"
        ],
        "reorder_point": ["reorder_level", "minimum_stock"],
        "unit_cost": ["cost_per_unit", "purchase_price"],
        "unit_price": ["selling_price", "price"],
        "demand_forecast": ["forecast_demand", "predicted_demand"],
        "order_quantity": ["quantity_ordered"],
        "promotion_flag": ["promotion"]
    }

    for standard, alternatives in aliases.items():
        if standard not in data.columns:
            for alternative in alternatives:
                if alternative in data.columns:
                    data.rename(
                        columns={alternative: standard},
                        inplace=True
                    )
                    break

    numeric_columns = [
        "units_sold", "inventory_level",
        "supplier_lead_time_days", "reorder_point",
        "unit_cost", "unit_price",
        "demand_forecast", "order_quantity"
    ]

    for col in numeric_columns:
        if col in data.columns:
            data[col] = pd.to_numeric(
                data[col], errors="coerce"
            )

    if "date" in data.columns:
        data["date"] = pd.to_datetime(
            data["date"], errors="coerce"
        )

    return data


try:
    df = load_data()

    if df.empty:
        st.error("Your CSV file has no records.")
        st.stop()

except Exception as e:
    st.error(f"Dataset loading error: {e}")
    st.stop()


# =====================================================
# 3. HELPER FUNCTIONS
# =====================================================

def has(*columns):
    return all(col in df.columns for col in columns)


def money(value):
    if pd.isna(value):
        return "N/A"
    return f"₹{value:,.0f}"


def number(value):
    if pd.isna(value):
        return "N/A"
    return f"{value:,.0f}"


def chart_empty(message):
    st.info(message)


def show_chart(fig):
    fig.tight_layout()
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)


def get_inventory_snapshot(data):
    """Use the latest dated inventory snapshot when possible."""
    if "inventory_level" not in data.columns:
        return data.iloc[0:0]

    if "date" not in data.columns:
        return data

    dated = data.dropna(subset=["date"])

    if dated.empty:
        return data

    latest_date = dated["date"].max()

    return dated[dated["date"] == latest_date]


# =====================================================
# 4. SIDEBAR FILTERS
# =====================================================

st.sidebar.title("📦 Supply Chain Control")
st.sidebar.caption("Dashboard filters")

filtered = df.copy()

# Date filter
if has("date") and df["date"].notna().any():

    min_date = df["date"].min().date()
    max_date = df["date"].max().date()

    date_range = st.sidebar.date_input(
        "Select Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )

    if isinstance(date_range, (tuple, list)) and len(date_range) == 2:

        start_date, end_date = date_range

        filtered = filtered[
            filtered["date"].between(
                pd.Timestamp(start_date),
                pd.Timestamp(end_date) + pd.Timedelta(days=1)
                - pd.Timedelta(microseconds=1)
            )
        ]

# Category filters
filter_columns = [
    "region", "warehouse_id", "supplier_id", "sku_id"
]

for col in filter_columns:

    if col in filtered.columns:

        options = sorted(
            filtered[col].dropna().astype(str).unique().tolist()
        )

        selected = st.sidebar.multiselect(
            col.replace("_", " ").title(),
            options,
            default=options
        )

        if selected:
            filtered = filtered[
                filtered[col].astype(str).isin(selected)
            ]
        else:
            filtered = filtered.iloc[0:0]

if filtered.empty:
    st.warning("No records match your selected filters.")
    st.stop()

st.sidebar.divider()

if st.sidebar.button("Reset all filters"):
    st.rerun()

st.sidebar.caption(f"Showing {len(filtered):,} records")


# =====================================================
# 5. HEADER
# =====================================================

st.title("📦 Supply Chain & Inventory Analytics")

st.markdown(
    "### Business Performance | Inventory Monitoring | Supplier Analysis"
)

st.caption(
    "Interactive business intelligence dashboard "
    "for supply chain operations."
)

st.divider()


# =====================================================
# 6. KPI CALCULATIONS
# =====================================================

sales = (
    filtered["units_sold"].sum()
    if has("units_sold") else np.nan
)

revenue = (
    (filtered["units_sold"] * filtered["unit_price"]).sum()
    if has("units_sold", "unit_price") else np.nan
)

profit = (
    (
        filtered["units_sold"] *
        (filtered["unit_price"] - filtered["unit_cost"])
    ).sum()
    if has("units_sold", "unit_price", "unit_cost")
    else np.nan
)

snapshot = get_inventory_snapshot(filtered)

inventory = (
    snapshot["inventory_level"].sum()
    if "inventory_level" in snapshot.columns
    else np.nan
)

inventory_value = (
    (snapshot["inventory_level"] * snapshot["unit_cost"]).sum()
    if has("inventory_level", "unit_cost")
    and "unit_cost" in snapshot.columns
    else np.nan
)

avg_lead = (
    filtered["supplier_lead_time_days"].mean()
    if has("supplier_lead_time_days") else np.nan
)

if has("inventory_level", "reorder_point"):
    low_stock = (
        snapshot["inventory_level"] <= snapshot["reorder_point"]
    ).sum()
else:
    low_stock = np.nan

total_products = (
    filtered["sku_id"].nunique()
    if "sku_id" in filtered.columns else np.nan
)

total_suppliers = (
    filtered["supplier_id"].nunique()
    if "supplier_id" in filtered.columns else np.nan
)


# =====================================================
# 7. KPI CARDS
# =====================================================

st.subheader("📊 Business Overview")

k1, k2, k3, k4 = st.columns(4)

k1.metric("Total Revenue", money(revenue))
k2.metric("Units Sold", number(sales))
k3.metric("Current Inventory", number(inventory))
k4.metric("Inventory Value", money(inventory_value))

k5, k6, k7, k8 = st.columns(4)

k5.metric(
    "Average Lead Time",
    f"{avg_lead:.1f} Days" if pd.notna(avg_lead) else "N/A"
)

k6.metric("Low Stock Records", number(low_stock))
k7.metric("Unique Products", number(total_products))
k8.metric("Total Suppliers", number(total_suppliers))

st.divider()


# =====================================================
# 8. TABS
# =====================================================

overview, inventory_tab, supplier_tab, demand_tab, raw_tab = st.tabs([
    "📊 Overview",
    "📦 Inventory Analysis",
    "🚚 Supplier Analysis",
    "📈 Demand & Sales",
    "📋 Data Explorer"
])


# =====================================================
# 9. OVERVIEW TAB
# =====================================================

with overview:

    st.subheader("Sales and Business Performance")

    c1, c2 = st.columns(2)

    with c1:

        if has("date", "units_sold"):

            monthly = (
                filtered.dropna(subset=["date"])
                .groupby(filtered["date"].dt.to_period("M"))[
                    "units_sold"
                ].sum()
            )

            if not monthly.empty:

                fig, ax = plt.subplots(figsize=(8, 4))

                ax.plot(
                    monthly.index.astype(str),
                    monthly.values,
                    marker="o",
                    linewidth=2
                )

                ax.set_title("Monthly Sales Trend")
                ax.set_xlabel("Month")
                ax.set_ylabel("Units Sold")
                ax.tick_params(axis="x", rotation=45)

                show_chart(fig)

            else:
                chart_empty("No valid date data available.")

        else:
            chart_empty("Date or units_sold column unavailable.")

    with c2:

        if has("region", "units_sold"):

            regional = (
                filtered.groupby("region")["units_sold"]
                .sum().sort_values(ascending=False)
            )

            fig, ax = plt.subplots(figsize=(8, 4))

            regional.plot(
                kind="bar", ax=ax
            )

            ax.set_title("Regional Sales Performance")
            ax.set_xlabel("Region")
            ax.set_ylabel("Units Sold")
            ax.tick_params(axis="x", rotation=30)

            show_chart(fig)

        else:
            chart_empty("Region or sales column unavailable.")

    c3, c4 = st.columns(2)

    with c3:

        if has("sku_id", "units_sold"):

            top = (
                filtered.groupby("sku_id")["units_sold"]
                .sum().nlargest(10).sort_values()
            )

            fig, ax = plt.subplots(figsize=(8, 4))

            top.plot(kind="barh", ax=ax)

            ax.set_title("Top 10 Selling Products")
            ax.set_xlabel("Units Sold")

            show_chart(fig)

        else:
            chart_empty("Product or sales data unavailable.")

    with c4:

        if has("warehouse_id", "inventory_level"):

            stock = (
                snapshot.groupby("warehouse_id")[
                    "inventory_level"
                ].sum().sort_values(ascending=False)
            )

            fig, ax = plt.subplots(figsize=(8, 4))

            stock.plot(kind="bar", ax=ax)

            ax.set_title("Latest Inventory by Warehouse")
            ax.set_ylabel("Inventory")
            ax.tick_params(axis="x", rotation=30)

            show_chart(fig)

        else:
            chart_empty("Warehouse or inventory data unavailable.")

    if has("unit_cost", "unit_price", "units_sold"):

        st.subheader("Financial Performance")

        st.write(
            f"**Estimated Gross Profit:** {money(profit)}"
        )

        st.caption(
            "Calculated as units sold × (selling price − unit cost). "
            "This assumes unit_cost represents the cost of goods sold."
        )


# =====================================================
# 10. INVENTORY ANALYSIS TAB
# =====================================================

with inventory_tab:

    st.subheader("Inventory Monitoring")

    if has("sku_id", "inventory_level", "reorder_point"):

        stock_data = snapshot.copy()

        stock_data["stock_status"] = np.where(
            stock_data["inventory_level"] <= stock_data["reorder_point"],
            "Low Stock",
            "Sufficient Stock"
        )

        status_counts = stock_data["stock_status"].value_counts()

        c1, c2 = st.columns(2)

        with c1:

            fig, ax = plt.subplots(figsize=(7, 4))

            status_counts.plot(
                kind="bar", ax=ax
            )

            ax.set_title("Inventory Stock Status")
            ax.set_ylabel("Number of Records")
            ax.tick_params(axis="x", rotation=0)

            show_chart(fig)

        with c2:

            low_products = (
                stock_data[stock_data["stock_status"] == "Low Stock"]
                .groupby("sku_id")["inventory_level"]
                .sum().sort_values()
            )

            if not low_products.empty:

                fig, ax = plt.subplots(figsize=(7, 4))

                low_products.head(10).plot(
                    kind="barh", ax=ax
                )

                ax.set_title("Low Stock Products")
                ax.set_xlabel("Inventory Level")

                show_chart(fig)

            else:
                chart_empty("No low-stock products found.")

        st.subheader("Stock Reorder Report")

        reorder_report = stock_data[
            stock_data["stock_status"] == "Low Stock"
        ].copy()

        if not reorder_report.empty:

            reorder_report["suggested_reorder_quantity"] = (
                reorder_report["reorder_point"] -
                reorder_report["inventory_level"]
            ).clip(lower=0)

            st.dataframe(
                reorder_report.head(100),
                use_container_width=True
            )

        else:
            st.success("No products are below their reorder points.")

    else:
        chart_empty(
            "SKU_ID, inventory_level or reorder_point column unavailable."
        )

    if has("sku_id", "inventory_level"):

        st.subheader("Product Inventory Report")

        product_stock = (
            snapshot.groupby("sku_id")["inventory_level"]
            .sum().sort_values(ascending=False)
            .reset_index()
        )

        st.dataframe(
            product_stock,
            use_container_width=True
        )


# =====================================================
# 11. SUPPLIER ANALYSIS TAB
# =====================================================

with supplier_tab:

    st.subheader("Supplier Performance")

    if has("supplier_id", "supplier_lead_time_days"):

        supplier = (
            filtered.groupby("supplier_id")[
                "supplier_lead_time_days"
            ].mean().sort_values(ascending=False)
        )

        c1, c2 = st.columns(2)

        with c1:

            fig, ax = plt.subplots(figsize=(8, 5))

            supplier.sort_values().plot(
                kind="barh", ax=ax
            )

            ax.set_title("Average Supplier Lead Time")
            ax.set_xlabel("Days")

            show_chart(fig)

        with c2:

            fig, ax = plt.subplots(figsize=(8, 5))

            sns.histplot(
                filtered["supplier_lead_time_days"].dropna(),
                kde=True, ax=ax
            )

            ax.set_title("Lead Time Distribution")
            ax.set_xlabel("Lead Time (Days)")

            show_chart(fig)

        st.subheader("Supplier Ranking")

        supplier_table = supplier.reset_index()
        supplier_table.columns = [
            "Supplier ID", "Average Lead Time"
        ]

        supplier_table["Performance Rank"] = (
            supplier_table["Average Lead Time"]
            .rank(method="dense", ascending=True)
            .astype(int)
        )

        st.dataframe(
            supplier_table.sort_values("Performance Rank"),
            use_container_width=True
        )

    else:
        chart_empty(
            "Supplier ID or supplier lead time column unavailable."
        )

    if has("supplier_id", "units_sold"):

        st.subheader("Supplier-associated Sales Volume")

        supplier_sales = (
            filtered.groupby("supplier_id")["units_sold"]
            .sum().sort_values(ascending=False)
        )

        fig, ax = plt.subplots(figsize=(9, 4))

        supplier_sales.plot(
            kind="bar", ax=ax
        )

        ax.set_title("Sales Volume by Associated Supplier")
        ax.set_ylabel("Units Sold")
        ax.tick_params(axis="x", rotation=30)

        show_chart(fig)

        st.caption(
            "This shows sales on records associated with each supplier; "
            "it does not independently measure supplier quality."
        )


# =====================================================
# 12. DEMAND AND SALES ANALYSIS TAB
# =====================================================

with demand_tab:

    st.subheader("Demand and Sales Analysis")

    if has("demand_forecast", "units_sold"):

        demand = filtered[
            ["demand_forecast", "units_sold"]
        ].dropna()

        c1, c2 = st.columns(2)

        if not demand.empty:

            actual = demand["units_sold"].sum()
            forecast = demand["demand_forecast"].sum()

            with c1:

                fig, ax = plt.subplots(figsize=(7, 4))

                ax.bar(
                    ["Actual Sales", "Forecast Demand"],
                    [actual, forecast]
                )

                ax.set_title("Actual vs Forecast Demand")
                ax.set_ylabel("Units")

                show_chart(fig)

            with c2:

                if actual != 0:

                    difference = actual - forecast

                    ax_data = pd.Series({
                        "Actual Sales": actual,
                        "Forecast": forecast
                    })

                    fig, ax = plt.subplots(figsize=(7, 4))

                    ax_data.plot(
                        kind="bar", ax=ax
                    )

                    ax.set_title("Demand Comparison")
                    ax.set_ylabel("Units")
                    ax.tick_params(axis="x", rotation=0)

                    show_chart(fig)

                    st.metric(
                        "Forecast Difference",
                        f"{difference:,.0f} units"
                    )

                else:
                    chart_empty(
                        "Actual sales total is zero; comparison unavailable."
                    )

            # WAPE: weighted absolute percentage error
            denominator = demand["units_sold"].abs().sum()

            if denominator > 0:

                wape = (
                    (
                        demand["units_sold"] -
                        demand["demand_forecast"]
                    ).abs().sum() / denominator
                ) * 100

                st.metric(
                    "Weighted Absolute Percentage Error (WAPE)",
                    f"{wape:.2f}%"
                )

                st.caption(
                    "Lower WAPE indicates closer forecast performance. "
                    "This calculation assumes actual and forecast values "
                    "refer to matching records."
                )

        else:
            chart_empty("No matching demand and sales records.")

    else:
        chart_empty(
            "Demand forecast or units sold column unavailable."
        )

    if has("units_sold", "unit_price"):

        st.subheader("Revenue Analysis")

        revenue_data = filtered.copy()

        revenue_data["revenue"] = (
            revenue_data["units_sold"] *
            revenue_data["unit_price"]
        )

        if "date" in revenue_data.columns:

            monthly_revenue = (
                revenue_data.dropna(subset=["date"])
                .groupby(
                    revenue_data["date"].dt.to_period("M")
                )["revenue"].sum()
            )

            if not monthly_revenue.empty:

                fig, ax = plt.subplots(figsize=(10, 4))

                monthly_revenue.plot(
                    marker="o", ax=ax
                )

                ax.set_title("Monthly Revenue Trend")
                ax.set_xlabel("Month")
                ax.set_ylabel("Revenue")
                ax.tick_params(axis="x", rotation=45)

                show_chart(fig)

            else:
                chart_empty("No valid dates for revenue analysis.")


# =====================================================
# 13. DATA EXPLORER TAB
# =====================================================

with raw_tab:

    st.subheader("Filtered Dataset")

    st.write("Rows:", len(filtered))
    st.write("Columns:", len(filtered.columns))

    st.dataframe(
        filtered.head(1000),
        use_container_width=True,
        height=450
    )

    st.subheader("Data Quality Summary")

    quality = pd.DataFrame({
        "Data Type": filtered.dtypes.astype(str),
        "Missing Values": filtered.isnull().sum(),
        "Missing Percentage": (
            filtered.isnull().mean() * 100
        ).round(2),
        "Unique Values": filtered.nunique()
    })

    st.dataframe(
        quality,
        use_container_width=True
    )

    st.metric(
        "Duplicate Rows",
        f"{filtered.duplicated().sum():,}"
    )

    st.download_button(
        "⬇ Download Filtered CSV",
        data=filtered.to_csv(index=False).encode("utf-8"),
        file_name="filtered_supply_chain.csv",
        mime="text/csv"
    )


# =====================================================
# 14. FOOTER
# =====================================================

st.divider()

st.markdown("""
<center>
    <h4>Supply Chain & Inventory Analytics</h4>
    <p>Developed using Python, Pandas, Streamlit,
    Matplotlib and Seaborn</p>
    <p>Data Analytics Portfolio Project</p>
</center>
""", unsafe_allow_html=True)