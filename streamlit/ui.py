import streamlit as st
import requests
import pymongo
import pandas as pd

client=pymongo.MongoClient("mongodb://localhost:27017/")
db=client["first_project"]
collection=db["first"]
st.title("Score Predictor ✔")
name=st.text_input("Enter name:")
age=st.text_input("Enter age:")
roll=st.text_input("Enter roll:")
phn=st.text_input("Enter phn:")
address=st.text_input("Enter Address:")
study=st.sidebar.slider("Study Time",0,10)
atd=st.sidebar.slider("Attended Days",0,80)
gen=st.sidebar.selectbox("Gender",["Male","Female"])
gender=1 if(gen=="Male") else 0
if (st.sidebar.button("Predict Score")):
    data={
        "name":name,
        "age":age,
        "roll":roll,
        "phn":phn,
        "address":address,
        "study_time":study,
        "attendance":atd,
        "gender_Male":gender
    }
    res=requests.post("https://score-xc08.onrender.com/predict",json=data)
    result=res.json()
    st.write("The Predicted Score is: ",result["Predicted_score"])
    collection.insert_one({
        "name":name,
        "age":age,
        "roll":roll,
        "phn":phn,
        "address":address,
        "study_time":study,
        "attendance":atd,
        "gender_Male":gender,
        "predicted_score":result["Predicted_score"]
    })

out = list(collection.find())  

for i in out:
    print(f"{i['name']}, {i['age']}, {i['roll']}, {i['phn']}, {i['address']}, {i['study_time']}, {i['attendance']}, {i['gender_Male']}, {i['predicted_score']}")
