import streamlit as st
import content_generator as cg  # your generate_content.py

st.title("Generate Menu for your Restaurant")

cuisine = st.text_input("Enter cuisine type (e.g., Indian, Italian):")

if cuisine:
    # Call the function from your content_generator.py
    response = cg.generate_restaurant_name_and_menu(cuisine)

    # Display restaurant name
    st.header(response["restaurant_name"])

    # Display menu items as a list
    st.subheader("Menu")
    menu_items = [item.strip() for item in response["menu"].split(",")]
    for item in menu_items:
        st.write("-", item)