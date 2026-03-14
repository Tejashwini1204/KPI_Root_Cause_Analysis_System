import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(layout="wide")

# ---------- DARK PROFESSIONAL DASHBOARD STYLE ----------

st.markdown("""
<style>

.stApp{
background: linear-gradient(135deg,#141e30,#243b55);
background-size: cover;
}

h1{
text-align:center;
color:white;
font-size:40px;
}

h3{
color:#e5e7eb;
}

.kpi-card{
padding:25px;
border-radius:15px;
color:white;
font-size:22px;
text-align:center;
font-weight:bold;
box-shadow:0px 6px 25px rgba(0,0,0,0.4);
}

.sales{
background: linear-gradient(45deg,#ff512f,#dd2476);
}

.avg{
background: linear-gradient(45deg,#00c6ff,#0072ff);
}

.trans{
background: linear-gradient(45deg,#11998e,#38ef7d);
}

section[data-testid="stSidebar"]{
background-color:#111827;
color:white;
}

</style>
""",unsafe_allow_html=True)

st.title("📊 KPI Root Cause Analysis System")

file = st.file_uploader("Upload Business Dataset CSV", type=["csv"])

# ---------- ROBUST LOADER ----------

def load_dataset(file):

    encodings = ["utf-8","latin1","ISO-8859-1","cp1252"]

    for enc in encodings:
        try:

            df = pd.read_csv(file,encoding=enc)

            if "Sales" not in df.columns:
                df = pd.read_csv(file,encoding=enc,header=1)

            if "Sales" not in df.columns:
                df = pd.read_csv(file,encoding=enc,header=2)

            return df

        except:
            continue

    st.error("Dataset could not be read")
    st.stop()

# ---------- MAIN ----------

if file:

    df = load_dataset(file)

    st.success("Dataset Loaded")
    st.write("Detected Columns:",list(df.columns))

    # ---------- SALES COLUMN ----------

    sales_col = None

    for c in df.columns:
        if any(x in c.lower() for x in ["sales","revenue","amount"]):
            sales_col = c
            break

    if sales_col is None:
        st.error("Sales column not found")
        st.stop()

    # ---------- FILTERS ----------

    st.sidebar.header("Filters")

    if "Region" in df.columns:
        regions = st.sidebar.multiselect(
            "Select Region",
            df["Region"].unique(),
            default=df["Region"].unique()
        )
        df = df[df["Region"].isin(regions)]

    if "Category" in df.columns:
        categories = st.sidebar.multiselect(
            "Select Category",
            df["Category"].unique(),
            default=df["Category"].unique()
        )
        df = df[df["Category"].isin(categories)]

    # ---------- KPI METRICS ----------

    total_sales = df[sales_col].sum()
    avg_sales = df[sales_col].mean()
    transactions = len(df)

    st.subheader("📌 Key Metrics")

    col1,col2,col3 = st.columns(3)

    with col1:
        st.markdown(f"""
        <div class="kpi-card sales">
        Total Sales<br>{round(total_sales,2)}
        </div>
        """,unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="kpi-card avg">
        Average Sales<br>{round(avg_sales,2)}
        </div>
        """,unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="kpi-card trans">
        Transactions<br>{transactions}
        </div>
        """,unsafe_allow_html=True)

    # ---------- DATE COLUMN ----------

    date_col = None

    for c in df.columns:
        if "date" in c.lower():
            date_col = c
            break

    # ---------- SALES TREND ----------

    if date_col:

        df["Date"] = pd.to_datetime(df[date_col],errors="coerce")

        trend = df.groupby("Date")[sales_col].sum().reset_index()

        st.subheader("📈 Sales Trend")

        fig = px.line(
            trend,
            x="Date",
            y=sales_col,
            markers=True,
            color_discrete_sequence=["#ff512f"]
        )

        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )

        st.plotly_chart(fig,use_container_width=True)

    # ---------- CATEGORY CONTRIBUTION ----------

    if "Category" in df.columns:

        st.subheader("📊 Category Contribution")

        cat = df.groupby("Category")[sales_col].sum().reset_index()

        fig2 = px.pie(
            cat,
            names="Category",
            values=sales_col,
            hole=0.4,
            color="Category",
            color_discrete_sequence=px.colors.qualitative.Vivid
        )

        fig2.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )

        st.plotly_chart(fig2,use_container_width=True)

    # ---------- SUB CATEGORY CONTRIBUTION ----------

    if "Sub-Category" in df.columns:

        st.subheader("🧩 Sub-Category Contribution")

        subcat = df.groupby("Sub-Category")[sales_col].sum().reset_index()

        fig_sub = px.pie(
            subcat,
            names="Sub-Category",
            values=sales_col,
            hole=0.45,
            color="Sub-Category",
            color_discrete_sequence=px.colors.qualitative.Dark24
        )

        fig_sub.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )

        st.plotly_chart(fig_sub,use_container_width=True)

    # ---------- SUB CATEGORY BAR CHART ----------

    if "Sub-Category" in df.columns:

        st.subheader("📂 Sub-Category Sales Performance")

        sub_bar = df.groupby("Sub-Category")[sales_col].sum().reset_index()

        fig_sub_bar = px.bar(
            sub_bar,
            x="Sub-Category",
            y=sales_col,
            color="Sub-Category",
            color_discrete_sequence=px.colors.qualitative.Prism
        )

        fig_sub_bar.update_layout(
            xaxis_tickangle=-40,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )

        st.plotly_chart(fig_sub_bar,use_container_width=True)

    # ---------- REGION PERFORMANCE ----------

    if "Region" in df.columns:

        st.subheader("🌍 Region Sales Performance")

        region_chart = df.groupby("Region")[sales_col].sum().reset_index()

        fig3 = px.bar(
            region_chart,
            x="Region",
            y=sales_col,
            color="Region",
            color_discrete_sequence=px.colors.qualitative.Bold
        )

        fig3.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )

        st.plotly_chart(fig3,use_container_width=True)

    # ---------- CORRELATION HEATMAP ----------

    numeric = df.select_dtypes(include=["number"])

    if len(numeric.columns) > 2:

        st.subheader("🔥 KPI Correlation Heatmap")

        corr = numeric.corr()

        fig4 = px.imshow(
            corr,
            text_auto=True,
            color_continuous_scale="RdBu"
        )

        fig4.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )

        st.plotly_chart(fig4,use_container_width=True)

    # ---------- ROOT CAUSE ANALYSIS ----------

    st.subheader("⚠️ Root Cause Analysis")

    if "Category" in df.columns:

        cat = df.groupby("Category")[sales_col].sum()
        benchmark = cat.mean()

        for c,v in cat.items():

            if v < benchmark:

                drop = (benchmark - v) / benchmark * 100

                with st.expander(f"Category: {c}"):

                    st.write("Sales:",round(v,2))
                    st.write("Drop %:",round(drop,2))

                    if drop > 30:
                        st.error("Major drop — possible demand issue")
                    else:
                        st.warning("Moderate performance decline")

    # ---------- SUB CATEGORY ROOT CAUSE ----------

    if "Sub-Category" in df.columns:

        st.subheader("🔍 Sub-Category Root Cause Analysis")

        sub_sales = df.groupby("Sub-Category")[sales_col].sum()
        benchmark = sub_sales.mean()

        for s,v in sub_sales.items():

            if v < benchmark:

                drop = (benchmark - v) / benchmark * 100

                with st.expander(f"Sub-Category: {s}"):

                    st.write("Sales:",round(v,2))
                    st.write("Drop %:",round(drop,2))

                    if drop > 30:
                        st.error("Major performance drop")
                    else:
                        st.warning("Moderate performance decline")

    # ---------- TOP REGIONS ----------

    if "Region" in df.columns:

        st.subheader("🏆 Top Regions")

        top_regions = df.groupby("Region")[sales_col].sum().sort_values(ascending=False)

        st.dataframe(top_regions)

