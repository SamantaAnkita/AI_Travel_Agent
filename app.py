import streamlit as st

from Agents.travel_agent import run_travel_agent


st.title("✈️ Agentic AI Travel Assistant")

st.write("Ask anything about travel planning.")


# User Inputs
source = st.text_input(
    "Enter Source City",
    "Kolkata"
)

destination = st.text_input(
    "Enter Destination City",
    "Goa"
)

days = st.number_input(
    "Enter Number of Days",
    min_value=1,
    max_value=30,
    value=3
)


# Button
if st.button("Plan My Trip"):

    response = run_travel_agent(
        source,
        destination,
        days
    )

    st.subheader("Flights")
    st.write(response["flights"])

    st.subheader("Hotels")
    st.write(response["hotels"])

    st.subheader("Places")
    st.write(response["places"])

    st.subheader("Budget")
    st.write(response["budget"])