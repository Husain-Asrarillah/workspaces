import streamlit as st
import pandas as pd
import numpy as np
from PIL import Image

# =========================
# TITLE
# =========================
st.title("📊 Live Dashboard Streamlit")

# =========================
# USER INPUT SECTION
# =========================
st.header("🧑 User Input")

st.text_input("Your name", key="name")
st.write("Welcome to you,", st.session_state.name)

st.number_input("Your age", min_value=0, max_value=150, value=25, step=1)

st.button("Submit", key="submit_button")

if st.session_state.submit_button:
    st.success('You have submitted!')
else:
    st.warning('Please submit!')

# Checkbox
st.subheader("Agreement")
st.checkbox('I agree', value=False, key="agree_checkbox")
st.checkbox('I disagree', value=False, key="disagree_checkbox")

if st.session_state.agree_checkbox and not st.session_state.disagree_checkbox:
    st.write('Great!')

# =========================
# SELECT & SLIDER
# =========================
st.header("🎯 Selection")

st.selectbox('Select an option', ['Option 1', 'Option 2', 'Option 3'], key="selectbox")

skill_option = st.selectbox(
    'Which skill do you most want to learn?',
    ('Java', 'Python', 'C', 'PHP', 'C++', 'Javascript', 'HTML', 'Other')
)
st.write('You selected:', skill_option)

score = st.slider('What is your score?', 0.0, 100.0, 80.0)
st.write('Score:', score)

# Sidebar
st.sidebar.title("Sidebar Menu")
add_selectbox = st.sidebar.selectbox(
    "Which number do you like?", (10, 20, 30, 40)
)

# =========================
# CHART SECTION
# =========================
st.header("📈 Charts")

df = pd.DataFrame(np.random.randn(10, 3),
                  columns=[f'column {i}' for i in range(3)])

col1, col2 = st.columns(2)

with col1:
    st.line_chart(df)

with col2:
    st.dataframe(df)

# More charts
dataframe = pd.DataFrame(np.random.randn(10, 5),
                         columns=[f'col {i}' for i in range(5)])

st.write('This is a line_chart.')
st.line_chart(dataframe)

st.write('This is an area_chart.')
st.area_chart(dataframe)

st.write('This is a bar_chart.')
st.bar_chart(dataframe)

# =========================
# MAP
# =========================
st.header("🗺️ Map")

data_of_map = pd.DataFrame(
    np.random.randn(1000, 2) / [60, 60] + [-6.2, 106.8],  # lokasi Indonesia (biar lebih relevan)
    columns=['latitude', 'longitude']
)

st.map(data_of_map)

# =========================
# IMAGE
# =========================
st.header("🖼️ Image")

try:
    image = Image.open('picture.jpg')
    st.image(image, caption='This is a picture', use_column_width=True)
except:
    st.warning("Image 'picture.jpg' not found. Please add it to your folder.")
