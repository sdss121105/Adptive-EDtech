import streamlit as st
import requests

st.title("AI-Powered Adaptive Learning")
page=st.sidebar.selectbox("Go to",["Dashboard","Content","Quiz","Feedback"])
# Dashboard Page
if page == "Dashboard":
    st.subheader("Dashboard")
    user_id = st.text_input("Enter user ID")
    if st.button("Fetch profile"):
        try:
            res = requests.get(f"http://localhost:8000/learner/profile/{user_id}")
            res.raise_for_status()
            st.json(res.json())
        except Exception as e:
            st.error(f"Error fetching profile: {e}")

elif page=="Content":
    st.subheader("Content Recommendation")
    user_id=st.text_input("User ID for content")
    if st.button("Recommend"):
        res=requests.get(f"http://localhost:8000/content/recommend/{user_id}")
        st.json(res.json())
elif page=="Quiz":
    st.subheader("Adaptive Quiz")
    user_id=st.text_input("User ID for Quiz")
    topic=st.text_input("Topic")
    if st.button("Generate Quiz"):
        res=requests.post("http://localhost:8000/quiz/generate",json={"user_id":user_id,"topic":topic})
        st.json(res.json())
elif page=="Feedback":
    st.subheader("Feedback Analysis")
    user_id=st.text_input("User ID for feedback")
    text=st.text_area("Enter feedback")
    if st.button("Analyze"):
       res=requests.post("http://localhost:8000/feedback/analyze", json={"user_id": user_id,"text":text})
       st.json(res.json()) 