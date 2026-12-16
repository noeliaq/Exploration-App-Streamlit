import streamlit as st
from datetime import datetime

st.title ("Welcome to the Dance Collective")

if "total_registered" not in st.session_state:
    st.session_state.total_registered = 0  # Initialize the total registered students

#this run on Every re-run so the time stamp changes everytime
st.write (f"Script ran at: **{datetime.now().strftime('%H:%M:%S')} ")

st.divider() #Visual separator line

st.header ("💃 Weekly Dance Class Registration ")

#each widget returns its current value
name = st.text_input("What is your name?", placeholder="Type here")

#display current values 
st.write (f"My name is **{name or '(empty)'}**")

st.divider()

#STUDENT REGISTERATION
st.header("Choose Your Dance Class")

#Dance style
rhythm = st.selectbox(
    "Choose a Dance Style",
    ["Salsa", "Cha-Cha", "Tango", "Samba", "Jive"], 
    index=None,  # No pre-selected option
    placeholder="Select a dance style"  # Placeholder text
)
#Class level
level = st.radio(
    "Choose Your Level",
    ["Beginner", "Intermediate", "Advanced"],
    index=None,  # No pre-selected option
    horizontal=True  # Display options horizontally
)
#Class days
day = st.selectbox(
    "Choose Class Days ",
    ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
    index=None,  # No pre-selected option
    placeholder="Select a day"  # Placeholder text
)
#Class time
time = st.selectbox(
    "Choose Class Time",
    ["4:00 PM", "5:00 PM", "6:00 PM", "7:00 PM"],
    index=None,  # No pre-selected option
    placeholder="Select a time"  # Placeholder text
)
#Number of students
students = st.number_input(
    "Number of Students",
    min_value=1,
    max_value=20,
    value=1
)

agree = st.checkbox("I agree to the terms and conditions of the Dance Collective.")

if st.button("Register"):
    if not name.strip():
        st.error("Please enter your name before registering.")

    elif not agree:
        st.warning("You must agree to the terms and conditions before registering.")

    elif st.session_state.total_registered + students > 20:  #add the number of students to the existing registration count and check if it exceeds the total spots available
        st.error("Not enough spots available for the number of students you want to register.")
    else:
        st.session_state.total_registered += students
        st.success(f"Thank you {name}! You have successfully registered for the {rhythm} class on {day} at {time} for {students} student(s).")


#Class Availiability
st.header("Class Availability")

total_spots = 20
total_registered = st.session_state.total_registered

progress = total_registered / total_spots

st.progress(progress)  # Built-in progress bar widget

st.write(f"Registered: **{total_registered}** of **{total_spots}**")

remaining_spots = total_spots - total_registered

st.write(f"Available Spots: **{total_spots - total_registered}**")

if remaining_spots == 0:
    st.error("Class is full! Please choose another class.")
elif progress >= 0.75:
    st.warning("Class is almost full! Hurry up and register.")
else:  
    st.success("Spots available! Register now to secure your place.")





