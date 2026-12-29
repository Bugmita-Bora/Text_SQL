
from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os
import sqlite3

from google import genai

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

## Function to load Gemini model and provide query as response

def get_gemini_response(question, prompt):
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=[prompt[0], question]
    )

    return response.text


## Function to retrieve query from the SQL database

def read_sql_query(sql, db):
    conn = sqlite3.connect(db)
    try:
        cur = conn.cursor()
        cur.execute(sql)
        rows = cur.fetchall()
        return rows
    finally:
        conn.close()


## Define your prompt

prompt = [
    """
    You are an expert in converting English questions to SQL query!

    The SQL database has the name STUDENT and has the following columns -
    NAME, CLASS, SECTION, MARKS

    For example,
    Example 1 - How many entries of records are present?
    The SQL command will be something like this SELECT COUNT(*) FROM STUDENT;

    Example 2 - Tell me all the students studying in Data Science class?
    The SQL command will be something like this SELECT * FROM STUDENT
    where CLASS="Data Science";

    Also the SQL code should not have ``` in beginning or end
    and SQL word in output.

    Generate only SELECT queries.
    """
]


## Streamlit app

st.set_page_config(page_title="I can Retrieve Any SQL query")
st.header("Gemini App to Retrieve SQL Data")

question = st.text_input("Input: ", key="input")
submit = st.button("Ask the question")

if submit:
    if not question.strip():
        st.warning("Please enter a question!")
    else:
        try:
            response = get_gemini_response(question, prompt)

            # Display generated SQL query
            st.subheader("The SQL Query is:")
            st.code(response, language="sql")

            # Basic SELECT-only check
            sql = response.strip().rstrip(";")

            if not sql.upper().startswith("SELECT"):
                st.error("Only SELECT queries are allowed!")
            else:
                data = read_sql_query(sql, "student.db")

                st.subheader("The Retrieved Data is:")
                st.write(data)

        except Exception as e:
            st.error(f"An error occurred: {e}")
