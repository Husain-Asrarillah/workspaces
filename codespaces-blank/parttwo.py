import streamlit as st
import pandas as pd
import numpy as np

st.text_input("Your name", key = "name")
st.write("Welcome to you,", st.session_state.name)

st.number_input("Your age", min_value = 0, max_value = 150, value = 25, step = 1)

st.button("Submit", key = "submit_button")

if st.session_state.submit_button:
  st.write('You have submitted!')
else:
  st.write('Please submit!')

st.checkbox('I agree', value = False, key = "agree_checkbox")
st.checkbox('I disagree', value = False, key = "disagree_checkbox")

if st.session_state.agree_checkbox and not st.session_state.disagree_checkbox:
  st.write('Great!')

st.selectbox('Select an option', ['Option 1', 'Option 2', 'Option 3'], key = "selectbox")

skill_option = st.selectbox(
  'Which skill do you most want to learn?',
  ('Java', 'Python', 'C', 'PHP', 'C++', 'Javascript', 'HTML', 'Other'))
st.write('You selected:', skill_option)

score = st.slider('What is your score?', 0.0, 100.0, (80.0))
st.write('Score:', score)

add_selectbox = st.sidebar.selectbox("Which number do you like?", (10, 20, 30, 40))

df = pd.DataFrame(np.random.randn(10, 3),
  columns = ('column %d' % col
    for col in range(3)))
column_left, column_right = st.columns(2)
with column_left:
  st.line_chart(data = df)
with column_right:
  df