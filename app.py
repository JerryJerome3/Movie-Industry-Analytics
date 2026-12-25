
import streamlit as st
import prediction_engine as pe

st.set_page_config(
    page_title="Movie Revenue Predictor",
    page_icon="🎬",
    layout="wide"
)

st.title("Movie Revenue Predictor")

st.subheader("Film Industry Predictive Analytics")

st.write(
    "Estimate potential box-office revenue "
    "using a trained machine learning model."
)

st.sidebar.header("Movie Information")

title = st.sidebar.text_input(
    "Movie Title", "Blind Eyes"
)

budget = st.sidebar.number_input(
    "Production Budget ($)",
    min_value=10000,
    value=3500000,
    step=100000
)

runtime = st.sidebar.number_input(
    "Runtime (minutes)",
    min_value=1,
    value=100
)

release_year = st.sidebar.number_input(
    "Release Year",
    min_value=1900,
    max_value=2100,
    value=2027
)

genres = st.sidebar.multiselect(
    "Genres",
    options=list(pe.model_features)[3:22],
    default=["Crime", "Thriller", "Drama"]
)

cast_size = st.sidebar.number_input(
    "Cast Size", min_value=1, value=15
)

crew_size = st.sidebar.number_input(
    "Crew Size", min_value=1, value=30
)

director_count = st.sidebar.number_input(
    "Number of Directors",
    min_value=1,
    value=1
)


st.sidebar.subheader("Financial Assumptions")

marketing_cost = st.sidebar.number_input(
    "Marketing and Distribution Costs ($)",
    min_value=0,
    value=1000000,
    step=100000
)

retention_pct = st.sidebar.slider(
    "Revenue Retention (%)",
    min_value=1,
    max_value=100,
    value=50
)

if st.sidebar.button("Predict Revenue"):

    if not genres:
        st.error("Select at least one genre.")
        st.stop()

    movie_input = pe.prepare_movie_input(
        budget=budget,
        runtime=runtime,
        release_year=release_year,
        genres=genres,
        cast_size=cast_size,
        crew_size=crew_size,
        director_count=director_count
    )

    revenue = pe.predict_movie_revenue(
        movie_input
    )

    st.header(title)

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Production Budget",
        f"${budget:,.0f}"
    )

    col2.metric(
        "Predicted Revenue",
        f"${revenue:,.0f}"
    )

    col3.metric(
        "Revenue-to-Budget Ratio",
        f"{revenue / budget:.2f}x"
    )

    st.caption(
        "Historical cast and director features "
        "use saved training defaults."
    )

    st.warning(
        "Predictions are estimates, not guarantees "
        "of financial performance."
    )

    st.divider()
    st.subheader("Financial Analysis")

    retention_rate = retention_pct / 100
    total_cost = budget + marketing_cost
    retained_revenue = revenue * retention_rate
    net_profit = retained_revenue - total_cost
    roi = (net_profit / total_cost) * 100
    break_even = total_cost / retention_rate

    f1, f2, f3 = st.columns(3)

    f1.metric(
        "Total Investment",
        f"${total_cost:,.0f}"
    )

    f2.metric(
        "Retained Revenue",
        f"${retained_revenue:,.0f}"
    )

    f3.metric(
        "Estimated Profit / Loss",
        f"${net_profit:,.0f}"
    )

    f4, f5 = st.columns(2)

    f4.metric(
        "Estimated ROI",
        f"{roi:.2f}%"
    )

    f5.metric(
        "Break-Even Revenue",
        f"${break_even:,.0f}"
    )

    st.caption(
        "Financial estimates depend on the "
        "selected assumptions and exclude taxes "
        "and other unmodeled expenses."
    )

    st.divider()
    st.subheader("Revenue Scenario Analysis")

    import pandas as pd

    scenarios = {
        "Conservative": 0.70,
        "Base Case": 1.00,
        "Optimistic": 1.30
    }

    scenario_results = []

    for name, multiplier in scenarios.items():

        gross = revenue * multiplier
        retained = gross * retention_rate
        profit = retained - total_cost
        scenario_roi = profit / total_cost * 100

        scenario_results.append({
            "Scenario": name,
            "Gross Revenue": gross,
            "Retained Revenue": retained,
            "Profit / Loss": profit,
            "ROI (%)": scenario_roi
        })

    scenario_df = pd.DataFrame(scenario_results)

    st.subheader("Projected Revenue by Scenario")

    st.bar_chart(
        scenario_df,
        x="Scenario",
        y="Gross Revenue",
        x_label="Scenario",
        y_label="Gross Revenue ($)"
    )

    st.subheader("Estimated ROI by Scenario")

    st.bar_chart(
        scenario_df,
        x="Scenario",
        y="ROI (%)",
        x_label="Scenario",
        y_label="Return on Investment (%)"
    )

    st.dataframe(
        scenario_df.style.format({
            "Gross Revenue": "${:,.0f}",
            "Retained Revenue": "${:,.0f}",
            "Profit / Loss": "${:,.0f}",
            "ROI (%)": "{:.2f}%"
        }),
        hide_index=True
    )

    st.caption(
        "Scenarios are illustrative assumptions, "
        "not statistical confidence intervals."
    )
