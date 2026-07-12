import streamlit as st
import joblib
import sklearn
import pandas as pd

model = joblib.load("AdaBoostClassifier.pkl")
scaler = joblib.load("Scaler.pkl")

st.title("Ticket Detection")
st.text("This project detects and expects price of tickets")

stop = st.number_input("Stop: ", min_value=0, max_value=10)
type = st.radio("Type: ", ["economy", "business"])
day = st.number_input("Day: ", min_value=0, max_value=31)
month = st.number_input("Month: ", min_value=0, max_value=12)

airline = st.radio("Airline: ", ["Vistara", "Air India","Indigo","GO FIRST","AirAsia","SpiceJet"])

dep_hour = st.number_input("Dep_hour: ", min_value=0, max_value=24)

dep_minute = st.number_input("Dep_minute: ", min_value=0, max_value=60)

taken_hour = st.number_input("Taken_hour: ", min_value=0, max_value=24)

taken_minute = st.number_input("Taken_minute: ", min_value=0, max_value=60)

arr_hour = st.number_input("Arr_hour: ", min_value=0, max_value=24)

arr_minute = st.number_input("Arr_minute: ", min_value=0, max_value=60)

source = st.radio("Source: ", ["Delhi", "Mumbai","Bangalore","Kolkata","Hyderabad","Chennai"])

destination = st.radio("Destination: ", ["Delhi", "Mumbai","Bangalore","Kolkata","Hyderabad","Chennai"])



if st.button("Predict Price"):
    input_data = {
        'stop': stop,
        'day': day,
        'month': month,
        'Vistara': 1 if airline == "Vistara" else 0,
        'Air India': 1 if airline == "Air India" else 0,
        'Indigo': 1 if airline == "Indigo" else 0,
        'GO FIRST': 1 if airline == "GO FIRST" else 0,
        'AirAsia': 1 if airline == "AirAsia" else 0,
        'SpiceJet': 1 if airline == "SpiceJet" else 0,
        'dep_hour': dep_hour,
        'dep_minute': dep_minute,
        'taken_hour': taken_hour,
        'taken_minute': taken_minute,
        'arr_hour': arr_hour,
        'arr_minute': arr_minute,
        'economy': 0 if type == "economy" else 1,
        'source_Delhi': 1 if source == "Delhi" else 0,
        'source_Mumbai': 1 if source == "Mumbai" else 0,
        'source_Bangalore': 1 if source == "Bangalore" else 0,
        'source_Kolkata': 1 if source == "Kolkata" else 0,
        'source_Hyderabad': 1 if source == "Hyderabad" else 0,
        'destination_Delhi': 1 if destination == "Delhi" else 0,
        'destination_Mumbai': 1 if destination == "Mumbai" else 0,
        'destination_Bangalore': 1 if destination == "Bangalore" else 0,
        'destination_Kolkata': 1 if destination == "Kolkata" else 0,
        'destination_Hyderabad': 1 if destination == "Hyderabad" else 0,
    }

    X = pd.DataFrame([input_data])

    st.write(X)

    X = scaler.transform(X)

    y_pred = model.predict(X)

    st.write(y_pred)

    if y_pred[0] == 0:
        st.write("Cheap")
    elif y_pred[0] == 1:
        st.write("Moderate")
    elif y_pred[0] == 2:
        st.write("Expensive")
    elif y_pred[0] == 3:
        st.write("Very Expensive")
    else:
        st.write("Unknown Category")