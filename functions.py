

#----------Main Modules---------


import streamlit as st
from groq import Groq
import pandas as  pd


#-------Analyze professor data function-------


def analyze_prof(number_of_students_jun, number_of_students_sen, success_students_jun, success_students_sen
                , normal_students_jun, normal_students_sen, fail_students_jun, fail_students_sen,
                name):

    #----------Fix empty name bug------------

                  
    if (name == ""):

        st.error("Please Enter your name")
    

    elif (name == "John Doe") or (name == "Jane Doe"):
      
        st.error("Please Enter your name")

    
    else:
    
        st.divider()


        #-------Main data--------

      
        data = {
        "Number of students": [number_of_students_jun, number_of_students_sen],
        "Students Successed": [success_students_jun, success_students_sen],
        "Normal Students": [normal_students_jun, normal_students_sen],
        "Failed Students": [fail_students_jun, fail_students_sen],
        }

      
        analyzed_data = pd.DataFrame(data)
        st.write(analyzed_data.describe())

      
        total1 = success_students_jun + normal_students_jun + fail_students_jun
        total2 = success_students_sen + normal_students_sen + fail_students_sen
        total = total1 + total2


        #--------------Fix illogical numbers bug-------------
        
      
        if (total1 != number_of_students_jun) and (total2 != number_of_students_sen):
    
            st.warning("There are incorrect values in number of students")
        
        elif total1 != number_of_students_jun:

            st.warning("There are incorrect values in number of junior students")

        elif total2 != number_of_students_sen:
        
            st.warning("There are incorrect values in number of senior students")


#-------Analyze student data function-------


def analyze_stud(name, mark1, mark2, sessions_files, study_files, key):

    if name == "":

        st.error("Please Enter your name")

    elif (name == "John Doe") or (name == "Jane Doe"):

        st.error("Please Enter your name")


    else:

        st.divider()

        data = {
                "Marks": [mark1, mark2],
                "Files": [sessions_files, study_files]
        }

        analyzed_data = pd.DataFrame(data)
        st.write(analyzed_data.describe())


#----------Making an eduactional plan function------------


def answer(number_of_students_jun, number_of_students_sen, success_students_jun, success_students_sen
                , normal_students_jun, normal_students_sen, fail_students_jun, fail_students_sen,
                personal_identity, name, key, subject, mark1, mark2, sessions_files, study_files, edu_level, study_method):


    #-------------Professor case--------------

                  
    if personal_identity == "Professor":

        data = {
            "Number of students": [number_of_students_jun, number_of_students_sen],
            "Students Successed": [success_students_jun, success_students_sen],
            "Normal Students": [normal_students_jun, normal_students_sen],
            "Failed Students": [fail_students_jun, fail_students_sen],
        }

    
        analyzed_data = pd.DataFrame(data)

            
        if not name:
            st.error("Please enter your name.")


        elif name == "John Doe" or name == "Jane Doe":
            st.error("Please enter your name.")

            
        elif not key:

            
            st.error("Please enter the API Key.")

            
        else:

            client = Groq(api_key=key)
            model = "openai/gpt-oss-120b"

            system_conditions = (f"This is from educational website EDUCAT 🐈‍⬛."
                        f"There are students got less than 50% in {subject}, "
                        f"Dr. {name} who teach them, He is in {edu_level} level, "
                        f"make an educational plan for them and design it and write the plan content only "
                        f"and make a steps the professor should does it to treat with them."
                        f"There is the data:\n\n{analyzed_data.describe()}\n"
                        f"Successed students : {success_students_jun + success_students_sen}\n"
                        f"Normal students : {normal_students_jun + normal_students_sen}\n"
                        f"Failed Students : {fail_students_jun + fail_students_sen}")
                
            try:
                
                    response = client.chat.completions.create(
                                model=model,
                                messages=[{"role": "system", "content": system_conditions}]
                    )
                
                
                    st.header("Educational Plan:")
                    st.write(response.choices[0].message.content)
                    st.download_button(label="Downalod Plan", data=response.choices[0].message.content
                                      , file_name="Edu_plan.md")

            except Exception as error:
                    st.error(f"Error: {error}")

    #-------------Student case--------------
                  

    elif personal_identity == "Student":

        data = {
                        "Marks": [mark1, mark2],
                        "Files": [sessions_files, study_files]
        }

        analyzed_data = pd.DataFrame(data)
                    
        if not name:
            st.error("Please enter your name.")
        
        elif name == "John Doe" or name == "Jane Doe":
            st.error("Please enter your name.")
                    
        elif not key:
                    
            st.error("Please enter the API Key.")
                    
        else:
        
            client = Groq(api_key=key)
            model = "openai/gpt-oss-120b"

            if mark2 < 50:
                system_conditions = (f"This is from educational website EDUCAT 🐈‍⬛."
                            f"Thisstudents got less than 50% in {subject}, "
                            f"Make an educational plan for him and send it in PDF file "
                            f"There is the data:\n\n{analyzed_data.describe()}")
                            
                try:
                            
                        response = client.chat.completions.create(
                                    model=model,
                                    messages=[{"role": "system", "content": system_conditions}]
                        )
                            
                            
                        st.header("Educational Plan:")
                        st.write(response.choices[0].message.content)
            
                except Exception as error:
                        st.error(f"Error: {error}")

            else:

                system_conditions = (f"This is from educational website EDUCAT 🐈‍⬛.\n"
                                    f"This is from {name}, he is in {edu_level} level, "
                                    f"He's main subject in college is {subject}, "
                                    f"he is marks: term 1: {mark1}, term 2: {mark2}, "
                                    f"and his study method is:\n{study_method}\n"
                                    f"And here is his data:\n{analyzed_data.describe()}\n"
                                    f"IMPORTANT ROLE: if study method doesn't relate to"
                                    "the subject don't answer and let a warning message"
                                    " to him that's not a joke.")
                                            
                try:
                                            
                        response = client.chat.completions.create(
                                    model=model,
                                    messages=[{"role": "system", "content": system_conditions}]
                        )
                                            
                                            
                        st.header("Analyze to your study method and data:")
                        st.write(response.choices[0].message.content)
                            
                except Exception as error:
                        st.error(f"Error: {error}")


#---------Explain session function-----------


def explain_session(personal_identity, name, key, subject, topic, theme,
                    diff_level, details_level, session_describe):

    if not name:
        st.error("Please enter your name.")
    
    
    elif name == "John Doe" or name == "Jane Doe":
        st.error("Please enter your name.")
    
                
    elif not key:
    
        
        st.error("Please enter the API Key.")


    elif not topic:

        st.error("Please enter the topic.")
    
            
    else:
    
        client = Groq(api_key=key)
        model = "openai/gpt-oss-120b"
    
        system_conditions = (f"This is from educational website EDUCAT 🐈‍⬛."
                            f"This is from {name}, he is a {personal_identity}, "
                            f"The session in {subject} subject in {topic} topic, "
                            "- Design the text and type the session content only, "
                            " don't type even one more sentence out the session don't type it -"
                            "\n\nIMPORTANT ROLE: if the topic or session describe doesn't "
                            f"relate to {subject} let a warning message say in that this not a joke.")


        user_content_message = (f"The describe of the session:\n\n{session_describe}\n"
                                f"The details level: {details_level}\n"
                                f"The difficulty level: {diff_level}\n"
                                f"The session in theme: {theme}")

                    
        try:
                    
            response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": user_content_message},
                        {"role": "system", "content": system_conditions}]
            )
                    
                    
            st.header("Session:")
            st.write(response.choices[0].message.content)

            st.download_button(label="Download Session",
                            data=response.choices[0].message.content, file_name="session.md")

                
        except Exception as error:
                    st.error(f"Error: {error}")


#---------Cat Assistant function-----------


def answer_ques(name, key, subject, edu_level, ques_topic, details_level_ques, user_question):

    if not name:
        st.error("Please enter your name.")
    
    
    elif name == "John Doe" or name == "Jane Doe":
        st.error("Please enter your name.")
    
                
    elif not key:
    
        
        st.error("Please enter the API Key.")


    elif not ques_topic:

        st.error("Please enter the topic.")
    
            
    else:
    
        client = Groq(api_key=key)
        model = "openai/gpt-oss-120b"
    
        system_conditions = (f"This is from EDUCAT App 🐈‍⬛.\n"
                            f"This question from {name} in {edu_level} level, "
                            f"the main topic is: ''{ques_topic}'', "
                            f"he is in {edu_level} level, "
                            f"answer with {details_level_ques} details level."
                            f"\n\n---------------------------------"
                            f"\n\nIMPORTANT ROLE: if the topic or question doesn't "
                            f"relate to {subject} let a warning message say in that this not a joke.")


        user_content_message = (f"The question: \n\n{user_question}")

                    
        try:
                    
            response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": user_content_message},
                        {"role": "system", "content": system_conditions}]
            )
                    
                    
            st.header("Answer:")
            st.write(response.choices[0].message.content)

                
        except Exception as error:
                    st.error(f"Error: {error}")


#____________________________________________________________________________________

