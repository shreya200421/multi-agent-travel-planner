import streamlit as st

from agents.itinerary_agent import create_itinerary

st.set_page_config(
    page_title="AI Multi-Agent Travel Planner",
    page_icon="✈️",
    layout="wide"
)

# =========================
# HEADER
# =========================

st.title("✈️ AI Multi-Agent Travel Planner")
st.header("💬 Travel Chat Assistant")

query = st.text_input(
    "Ask anything about your trip"
)
st.markdown(
    """
    Plan complete trips using a Multi-Agent AI System.

    Agents Used:
    - Flight Agent
    - Hotel Agent
    - Weather Agent
    - Attraction Agent
    """
)

# =========================
# SIDEBAR
# =========================

with st.sidebar:

    st.header("⚙️ Trip Configuration")

    source = st.text_input(
        "Source City",
        "Delhi"
    )

    destination = st.text_input(
        "Destination City",
        "Goa"
    )

    nights = st.slider(
        "Number of Nights",
        min_value=1,
        max_value=15,
        value=3
    )

    days = st.slider(
        "Number of Days",
        min_value=1,
        max_value=15,
        value=3
    )

    generate_trip = st.button(
        "🚀 Generate Travel Plan"
    )

# =========================
# MAIN
# =========================

if generate_trip:

    trip = create_itinerary(
        source,
        destination,
        nights,
        days
    )

    # =========================
    # SUMMARY DASHBOARD
    # =========================

    st.header("📊 Expense Dashboard")

    expenses = trip["expenses"]

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Flight Cost",
            f"₹{expenses['flight_cost']}"
        )

    with col2:
        st.metric(
            "Hotel Cost",
            f"₹{expenses['hotel_cost']}"
        )

    with col3:
        st.metric(
            "Attraction Cost",
            f"₹{expenses['attraction_cost']}"
        )

    with col4:
        st.metric(
            "Total Cost",
            f"₹{expenses['total_cost']}"
        )

    st.divider()

    # =========================
    # TABS
    # =========================

    tab1, tab2, tab3, tab4 = st.tabs(
        [
            "✈️ Flight",
            "🏨 Hotel",
            "🌤 Weather",
            "🎯 Attractions"
        ]
    )

    # =========================
    # FLIGHT TAB
    # =========================

    with tab1:

        flight = trip["flight"]

        st.subheader(flight["airline"])

        c1, c2 = st.columns(2)

        with c1:
            st.write(
                f"Departure: {flight['departure']}"
            )

            st.write(
                f"Duration: {flight['duration']}"
            )

        with c2:
            st.write(
                f"Arrival: {flight['arrival']}"
            )

            st.write(
                f"Price: ₹{flight['price']}"
            )

    # =========================
    # HOTEL TAB
    # =========================

    with tab2:

        hotel = trip["hotel"]

        st.subheader(
            hotel["hotel_name"]
        )

        st.write(
            f"Rating: ⭐ {hotel['rating']}"
        )

        st.write(
            f"Price/Night: ₹{hotel['price_per_night']}"
        )

    # =========================
    # WEATHER TAB
    # =========================

    with tab3:

        weather = trip["weather"]

        st.success(
            f"Best Day: {weather['best_day']['day']}"
        )

        st.write(
            f"Temperature: {weather['best_day']['temperature']}"
        )

        st.write(
            f"Condition: {weather['best_day']['condition']}"
        )

        st.subheader("Rainy Days")

        if weather["rainy_days"]:

            for day in weather["rainy_days"]:

                st.warning(
                    f"{day['day']} - {day['condition']}"
                )

        else:

            st.success(
                "No rainy days found."
            )

    # =========================
    # ATTRACTIONS TAB
    # =========================

    with tab4:

        for attraction in trip["attractions"]:

            st.info(
                f"{attraction['name']} | "
                f"{attraction['type']} | "
                f"Entry Fee: ₹{attraction['entry_fee']}"
            )

    st.divider()

    # =========================
    # DAY PLAN
    # =========================

    st.header("🗓 Day-wise Itinerary")

    for day, activities in trip["day_plan"].items():

        with st.expander(day):

            for activity in activities:

                st.write(
                    f"✅ {activity}"
                )

    st.divider()

    # =========================
    # AGENT WORKFLOW
    # =========================

    st.header("🤖 Multi-Agent Workflow")

    st.code(
        """
User
 ↓
Itinerary Agent
 ↓

Flight Agent
Hotel Agent
Weather Agent
Attraction Agent

 ↓

Travel MCP
Weather MCP
Maps MCP

 ↓

Flights
Hotels
Weather
Attractions
        """
    )

    st.divider()

    # =========================
    # PROJECT FEATURES
    # =========================

    st.header("✨ Features")

    st.markdown(
        """
- Multi-Agent Architecture
- MCP Integration
- Flight Recommendation System
- Hotel Recommendation System
- Weather Analysis
- Attraction Recommendation
- Expense Dashboard
- Day-wise Itinerary Generation
- Streamlit Interactive UI
        """
    )
