import streamlit as st
import pandas as pd
import altair as alt

alt.data_transformers.disable_max_rows()

st.title("Illinois Professional Licenses (HW6)")
st.write(
    "This app looks at the Illinois professional licenses dataset (`licenses_fall2022.csv`). "
    "I used a different dataset and new plots here compared to my Homework #5 submission, so there is no overlap in data or charts."
)

# read data from github
url = "https://github.com/UIUC-iSchool-DataViz/is445_data/raw/main/licenses_fall2022.csv"
df = pd.read_csv(url, low_memory=False)
df['Original Issue Date'] = pd.to_datetime(df['Original Issue Date'], errors='coerce')
df['year'] = df['Original Issue Date'].dt.year

# plot 1: top 10 license types with dropdown filter
st.subheader("Top 10 License Types by Status")

status_choice = st.selectbox("Choose a license status:", ['ACTIVE', 'NOT RENEWED', 'INACTIVE'])
sub_df = df[df['License Status'] == status_choice]

top10 = sub_df['License Type'].value_counts().head(10).reset_index()
top10.columns = ['License Type', 'Count']

chart1 = alt.Chart(top10).mark_bar().encode(
    x=alt.X('Count:Q', title='Number of Licenses'),
    y=alt.Y('License Type:N', sort='-x', title='License Type'),
    color=alt.Color('Count:Q', scale=alt.Scale(scheme='blues'), legend=None),
    tooltip=['License Type:N', 'Count:Q']
).properties(
    width=650,
    height=350
)

st.altair_chart(chart1)

st.write(
    "This bar chart shows the top 10 most common license types in Illinois for whichever status you pick in the dropdown. "
    "I used a horizontal bar mark with a quantitative x-axis for the counts and a nominal y-axis sorted from highest to lowest so the biggest categories are easy to read at the top, plus a simple blue color scale to match the count size. "
    "If I had more time, I would also add a filter by city or zip code so users could compare Chicago with other parts of the state."
)

# plot 2: yearly trend line chart
st.subheader("Licenses Issued per Year (1985 - 2022)")

clean_df = df.dropna(subset=['year', 'License Status']).copy()
clean_df['year'] = clean_df['year'].astype(int)
clean_df = clean_df[(clean_df['year'] >= 1985) & (clean_df['year'] <= 2022)]
clean_df = clean_df[clean_df['License Status'].isin(['ACTIVE', 'NOT RENEWED', 'INACTIVE'])]

yearly = clean_df.groupby(['year', 'License Status']).size().reset_index(name='Total')

chart2 = alt.Chart(yearly).mark_line(point=True).encode(
    x=alt.X('year:O', title='Original Issue Year'),
    y=alt.Y('Total:Q', title='Licenses Issued'),
    color=alt.Color('License Status:N', title='Status', scale=alt.Scale(scheme='set2')),
    tooltip=['year:O', 'License Status:N', 'Total:Q']
).properties(
    width=650,
    height=350
)

st.altair_chart(chart2)

st.write(
    "This line chart shows how many licenses were originally issued each year from 1985 to 2022 across the three main license statuses. "
    "I used a line mark with points, an ordinal year scale on the x-axis, a quantitative scale on the y-axis, and the `set2` color scheme so the three status lines are easy to tell apart and show how older licenses are mostly not renewed while recent ones are still active. "
    "If I had more time, I would plot the percentage of active vs. not renewed licenses for each year instead of raw counts so it is easier to see renewal rates over time."
)
