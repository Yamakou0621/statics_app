import streamlit as st

from distributions import binomial, normal

st.set_page_config(page_title="Distribution Explorer", layout="centered")

st.title("Distribution Explorer")
st.write("Pick a distribution from the sidebar.")

# Sidebar: choose which distribution to show
st.sidebar.title("Menu")
dist_name = st.sidebar.radio("Distribution", ["Normal", "Binomial"])

# IMPORTANT:
# Clear the sidebar and rebuild ONLY the controls needed for the selected distribution.
st.sidebar.divider()

if dist_name == "Normal":
    normal.render()
elif dist_name == "Binomial":
    binomial.render()
