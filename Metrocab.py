import streamlit as st

st.title("Metrocab")

stations = [
    "JNTUH",
    "MGBS",
    "KPHB",
    "LBNagar"
]

from_station = st.selectbox("From Station", stations)
to_station = st.selectbox("To Station", stations)
tickets=st.number_input("Number of Tickets", min_value=1, max_value=10, value=1)
need_cab = st.radio("Do You Need a Cab?", ["Yes", "No"],index=None)
if need_cab == "Yes":
    cab_destination = st.text("Cab Destination")
    cab_fare = 130
    if st.button("Book Now"):
        if from_station == to_station:
            st.error("From and To stations cannot be the same.")
        else:
            metrocab_fare = 20 * tickets
            total_fare = metrocab_fare + cab_fare
            st.success("Booking Confirmed!")
            st.subheader("***Bill Details:***")
            st.write("From:", from_station)
            st.write("To:", to_station)
            st.write("Number of Tickets:", tickets)
            st.write("Metrocab Fare:", metrocab_fare)
            st.write("Cab Fare:", cab_fare)
            st.write("Total Fare:", total_fare)
st.write("From:", from_station)
st.write("To:", to_station)