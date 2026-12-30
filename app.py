import streamlit as st
import joblib

model = joblib.load("model.pkl")

st.title("Iris Flower Prediction App")

f1 = st.number_input("Sepal Length")
f2 = st.number_input("Sepal Width")
f3 = st.number_input("Petal Length")
f4 = st.number_input("Petal Width")

if st.button("Predict"):

    result = model.predict([[f1, f2, f3, f4]])

    names = ["Setosa", "Versicolor", "Virginica"]

    st.success("Prediction: " + names[result[0]])