import streamlit as st
import pandas as pd

st.title("EduPro - Student Segmentation Dashboard")

df = pd.read_csv("cleaned_data.csv")

st.sidebar.header("Filters")
gender = st.sidebar.multiselect("Gender", df["Gender"].unique(), default=df["Gender"].unique())
category = st.sidebar.multiselect("Course Category", df["CourseCategory"].unique(), default=df["CourseCategory"].unique())
ctype = st.sidebar.multiselect("Course Type", df["CourseType"].unique(), default=df["CourseType"].unique())

filtered = df[df["Gender"].isin(gender) & df["CourseCategory"].isin(category) & df["CourseType"].isin(ctype)]

col1, col2, col3 = st.columns(3)
col1.metric("Total Students", len(filtered))
col2.metric("Total Revenue", int(filtered["Amount"].sum()))
col3.metric("Paid %", round(filtered["IsPaid"].mean() * 100, 1) if len(filtered) > 0 else 0)

st.subheader("Revenue by Course Category")
st.bar_chart(filtered.groupby("CourseCategory")["Amount"].sum())

st.subheader("Monthly Revenue")
st.line_chart(filtered.groupby("Month")["Amount"].sum())

st.subheader("Students by Gender")
st.bar_chart(filtered["Gender"].value_counts())

st.subheader("Free vs Paid")
st.bar_chart(filtered["CourseType"].value_counts())

st.subheader("Data Preview")
st.dataframe(filtered.head(20))