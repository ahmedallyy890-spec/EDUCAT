

#---------------Main modules------------


import streamlit as st
from groq import Groq
import pandas as  pd
from functions import *


#------------Tab settings------------


st.set_page_config(
    page_icon="🐈‍⬛",
    page_title="EDUCAT"
)


#-----------Main variables-----------


page_sidebar = st.sidebar

identities = ["Student", "Professor"]

edu_levels = ["Beginner", "Junior", "Intermediate", "Senior"]

themes = [
    "Dark and modern",
    "Light and modern",
    "Brown and ancient",
    "Dark and ancient",
    "Light and ancient"
]

diff_levels = [
    "Easy",
    "Intermediate", 
    "Hard "
]

details_levels = [
    "Simple",
    "Medium",
    "Detailed"
]

subjects = [
    "Mathematics", 
    "Ethics", 
    "Logic & Philosophy", 
    "Physics", 
    "Biology", 
    "Chemistry",
    "Geology",
    "Zoology",
    "Botany",
    "Microbiology",
    "Mycology",
    "Phycology",
    "Linguistics",
    "Computer Science"]


#---------The sidebar---------


with page_sidebar:

    st.title("Your Data")

    name = st.text_input(label="Enter your name:", value="John Doe")
    personal_identity = st.selectbox(label="Enter your identity:", options=identities)
    edu_level = st.selectbox(label="Enter your level:", options=edu_levels)
    subject = st.selectbox(label="Your subject 📐:", options=subjects)
    key = st.text_input(label="Enter your Groq API key:", placeholder="gsk_.........................", type="password")


st.title("EDUCAT 🐈‍⬛")
st.write("The magical cat that studies with you and checks your work without footprints.")


tab1, tab2, tab3 = st.tabs([
    "Statistics 📊",
    "Explain Sessions 📰",
    "CAT Assistant 🐈‍⬛"
])


#-----------Statistics tab------------


with tab1:

    
    #-----------Professor case---------------

    
    if personal_identity == "Professor":

        st.subheader(f"Hello, Dr. {name} ! 👨‍🏫")

        number_of_students_jun = st.number_input(label="Number of junior students :", min_value=100, max_value=5000, step=25)
        number_of_students_sen = st.number_input(label="Number of senior students :", min_value=100, max_value=5000, step=25)

        success_students_jun = st.number_input(label="Number of students they got more than 80% (Junior) :",
                                        min_value=0, max_value=5000)

        normal_students_jun = st.number_input(label="Number of students they got more than 50% (Junior) :",
                                        min_value=0, max_value=5000)

        fail_students_jun = st.number_input(label="Number of students they got less than 50% (Junior) :",
                                        min_value=0, max_value=5000)

        success_students_sen = st.number_input(label="Number of students they got more than 80% (Senior) :",
                                        min_value=0, max_value=5000)
        
        normal_students_sen = st.number_input(label="Number of students they got more than 50% (Senior) :",
                                        min_value=0, max_value=5000)
        
        fail_students_sen = st.number_input(label="Number of students they got less than 50% (Senior) :",
                                        min_value=0, max_value=5000)

        
        if st.button("Analyze Data 📊"):

            analyze_prof(number_of_students_jun, number_of_students_sen, success_students_jun, success_students_sen
                , normal_students_jun, normal_students_sen, fail_students_jun, fail_students_sen,
                name)

            if (fail_students_jun > 0) or (fail_students_sen > 0):
                answer(number_of_students_jun, number_of_students_sen, success_students_jun, success_students_sen
                , normal_students_jun, normal_students_sen, fail_students_jun, fail_students_sen,
                personal_identity, name, key, subject, edu_level, 0, 0, 0, 0, 0)

    
    #-----------Student case---------------

    
    elif personal_identity == "Student":

        st.subheader(f"Hello, {name} ! 🧑‍🎓")
        
        mark1 = st.number_input(label="Enter your mark in first term (hundred percentage) :", min_value=0, max_value=100)
        mark2 = st.number_input(label="Enter your mark in second term (hundred percentage) :", min_value=0, max_value=100)
        sessions_files = st.number_input(label="Enter the number of sessions files :", min_value=0)
        study_files = st.number_input(label="Enter the number of study files :", min_value=0)
        study_method = st.text_area(label="How do you study ? 📚:")

        
        if st.button("Analyze Data 📊"):
        
            analyze_stud(name, mark1, mark2, sessions_files, study_files, key)
            answer(0, 0, 0, 0
                , 0, 0, 0, 0,
                personal_identity, name, key, subject, mark1, mark2, sessions_files, study_files, edu_level, study_method)


#----------Explain sessions tab----------


with tab2:

    st.subheader("Explain your sessions ! 📰")
    col1, col2 = st.columns(2)


    #-------column 1-------


    with col1:

        session_topic = st.text_input(label="Enter the main topic :", placeholder="e. g, The force of wind")
        theme = st.selectbox(label="Enter the main theme of session :", options=themes)

    with col2:

        diff_level = st.selectbox(label="Enter the difficult of the session :", options=diff_levels)
        details_level = st.selectbox(label="Enter details level :",options=details_levels)


    #-------column 2-------

    
    session_describe = st.text_area(label="Describe the session content 💭:", placeholder="type here...")

    
    if st.button("Explain session 📰"):

        explain_session(personal_identity, name, key, subject, session_topic, theme,
                    diff_level, details_level, session_describe)


#-----------Cat Assistant tab---------------


with tab3:

    st.subheader("Cat Assistant 🐈‍⬛")

    col1, col2 = st.columns(2)


    #-------column 1-------

    
    with col1:

        ques_topic = st.text_input(label="Enter the main topic of your question :",
                                    placeholder="e. g, The relativity")
        

    #-------column 2-------
    with col2:

        details_level_ques = st.selectbox(label="Enter details level of answer :",options=details_levels)

    user_question = st.text_area(label="Enter the question 📄:", placeholder="ask here...")

    
    if st.button("Answer ↳"):

        answer_ques(name, key, subject, edu_level, ques_topic, details_level_ques, user_question)


#_____________________________________________________________________________________________

