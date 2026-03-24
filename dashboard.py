import streamlit as st
import json
import os

st.set_page_config(layout="wide")

DATA_FILE = "data/bookings.json"

# create folder/file if not exist
if not os.path.exists("data"):
    os.makedirs("data")

if not os.path.exists(DATA_FILE):
    with open(DATA_FILE,"w") as f:
        json.dump([],f)

# ------------------ CUSTOM CSS ------------------
st.markdown("""
<style>

body {
    background-color: #0b1220;
}

section[data-testid="stSidebar"] {
    background-color: #0a0f1c;
}

.card {
    background: linear-gradient(145deg, #111827, #0b1220);
    padding: 20px;
    border-radius: 15px;
}

.metric {
    font-size: 28px;
    color: white;
    font-weight: bold;
}

.label {
    color: #9ca3af;
}

.big-card {
    background: linear-gradient(145deg, #111827, #0b1220);
    padding: 30px;
    border-radius: 20px;
}

</style>
""", unsafe_allow_html=True)

# ------------------ SIDEBAR ------------------

with st.sidebar:
    st.title("✈ TravelAI")
    menu = st.radio("",["Dashboard","Predict","Alerts","Bookings","Analytics"])

# ------------------ DASHBOARD ------------------

st.title("Ticket Cancellation Prediction System")

col1,col2,col3,col4 = st.columns(4)

with col1:
    st.metric("Total Bookings",8)

with col2:
    st.metric("At Risk",3)

with col3:
    st.metric("High Risk",3)

with col4:
    st.metric("Model Accuracy","94.2%")

# ------------------ BOOKING FORM ------------------

st.subheader("Add Booking")

col1,col2 = st.columns(2)

with col1:
    name = st.text_input("Passenger Name")
    airline = st.text_input("Airline")
    departure = st.date_input("Departure Date")

with col2:
    route = st.text_input("Route")
    price = st.number_input("Price")
    booking = st.date_input("Booking Date")

travel_class = st.selectbox("Class",["Economy","Business","First"])
traffic = st.selectbox("Traffic",["Low","Normal","High"])

if st.button("Add Booking"):

    booking_data = {
        "name":name,
        "airline":airline,
        "route":route,
        "price":price,
        "class":travel_class,
        "traffic":traffic
    }

    with open(DATA_FILE,"r") as f:
        data = json.load(f)

    data.append(booking_data)

    with open(DATA_FILE,"w") as f:
        json.dump(data,f,indent=4)

    st.success("Booking Saved Successfully 🚀")