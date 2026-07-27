import hmac

import streamlit as st

from src.charts import create_region_chart, create_revenue_chart
from src.data_loader import load_sales_data


st.set_page_config(
    page_title=st.secrets["app"]["title"],
    page_icon="📊",
    layout="wide",
)


def credentials_are_valid(username: str, password: str) -> bool:
    """Compare submitted credentials with the configured secrets."""
    expected_username = str(st.secrets["auth"]["username"])
    expected_password = str(st.secrets["auth"]["password"])

    return hmac.compare_digest(
        username,
        expected_username,
    ) and hmac.compare_digest(
        password,
        expected_password,
    )


def show_login() -> None:
    """Render the login form."""
    st.title("Anmeldung")

    with st.form("login_form"):
        username = st.text_input("Benutzername")
        password = st.text_input("Passwort", type="password")
        submitted = st.form_submit_button("Anmelden")

    if submitted:
        if credentials_are_valid(username, password):
            st.session_state["authenticated"] = True
            st.rerun()
        else:
            st.error("Benutzername oder Passwort ist falsch.")


def show_dashboard() -> None:
    """Render the dashboard after successful authentication."""
    st.title(st.secrets["app"]["title"])

    if st.sidebar.button("Abmelden"):
        st.session_state["authenticated"] = False
        st.rerun()

    try:
        data = load_sales_data()
    except (FileNotFoundError, ValueError) as error:
        st.error(str(error))
        st.stop()

    available_regions = sorted(data["region"].dropna().unique())

    selected_regions = st.sidebar.multiselect(
        "Region",
        options=available_regions,
        default=available_regions,
    )

    filtered_data = data[data["region"].isin(selected_regions)].copy()

    total_revenue = filtered_data["revenue"].sum()
    total_orders = filtered_data["orders"].sum()
    total_customers = filtered_data["customers"].sum()

    metric_1, metric_2, metric_3 = st.columns(3)

    metric_1.metric("Umsatz", f"{total_revenue:,.0f} €")
    metric_2.metric("Bestellungen", f"{total_orders:,.0f}")
    metric_3.metric("Kunden", f"{total_customers:,.0f}")

    chart_1, chart_2 = st.columns(2)

    with chart_1:
        st.plotly_chart(
            create_revenue_chart(filtered_data),
            use_container_width=True,
        )

    with chart_2:
        st.plotly_chart(
            create_region_chart(filtered_data),
            use_container_width=True,
        )

    st.subheader("Datengrundlage")
    st.dataframe(filtered_data, use_container_width=True)


if "authenticated" not in st.session_state:
    st.session_state["authenticated"] = False

if st.session_state["authenticated"]:
    show_dashboard()
else:
    show_login()