import streamlit as st
import requests

show_data = []

st.title("Theatre Management Window")

if "show_form" not in st.session_state:
    st.session_state.show_form = False

if st.button("Add Movie"):
    st.session_state.show_form = True

if st.session_state.show_form:

    if st.button("Back"):
        st.session_state.show_form = False
        st.rerun()

    with st.form("Add Movie"):

        name = st.text_input("Name of Movie")
        Gnerea = st.selectbox("Select Genre",["Funny","Horror","Action","Romantic",
                                          "Thriller","Mystrey","Sci-Fi","Super-Hero"])
        
        shows = st.slider("Select number of shows",1,5,2)

        for i in range(shows):

            start = st.text_input("Show start time", key=f"start_{i}")
            end = st.text_input("Show ending time", key=f"end_{i}")
            seats = st.number_input("Show seats", min_value=1,step=1,key = f"seats_{i}")

            show_data.append({
                "start": start,
                "end": end,
                "total_seats": seats
                })

        submitted = st.form_submit_button("Add Movie")

        if submitted:
            if not name.strip():
                st.error("Movie name is required")

            elif any(not s["start"].strip() or not s["end"].strip() for s in show_data):
                st.error("Please fill all show timings")

            else:
               st.success("Movie details added successfully!")
               st.write(show_data)

               payload = {
                   "Movie": name,
                   "genre": Gnerea,
                   "Shows":show_data
               }

               response = requests.post(
                   "http://127.0.0.1:8000/entry",
                   json=payload
               )

               if response.status_code == 200:
                   st.success("Movie added successfully...")

               else :
                   st.error(response.text)

if "view_form" not in st.session_state:
    st.session_state.view_form = False

if st.button("View Movie"):
    st.session_state.view_form = True

if st.session_state.view_form:

    if st.button("Back"):
        st.session_state.view_form = False
        st.rerun()

    with st.form("Add Movie"):
        movie_id = st.number_input(
            "Enter Movie ID",
            min_value=1,
            step=1
        )
            
        submitted = st.form_submit_button("View Shows")

        if submitted:
       
            response = requests.get(
                f"http://127.0.0.1:8000/shows/{movie_id}"
            )

            data = response.json()

            st.dataframe(data, hide_index=True, use_container_width=True)

if "book_form" not in st.session_state:
    st.session_state.book_form = False

if st.button("Book Movie"):
    st.session_state.book_form = True

if st.session_state.book_form:

    if st.button("Back"):
        st.session_state.book_form = False
        st.rerun()

    with st.form("Add Movie"):

        show_id = st.number_input(
            "Enter Show ID",
            min_value=1,
            step=1
        )

        book = st.number_input("Enter how many seat have to booked",min_value=1,step=1,max_value=100)
        
        submitted = st.form_submit_button("Book Show")

        Items = {
            "booked_seats":book,
            "show_id": show_id
        }
        
        if submitted:
       
            response = requests.post(
                f"http://127.0.0.1:8000/booking",
                   json=Items
               )

            if response.status_code == 200:
                st.success("Movie added successfully...")

            else :
                st.error(response.text)
