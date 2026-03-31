import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="UFO Sightings Dashboard",
    page_icon="🛸",
    layout="wide"
)

@st.cache_data
def load_data():
    df = pd.read_csv('ufo_cleaned.csv')
    return df

ufo = load_data()

st.title("🛸 UFO Sightings Explorer")
st.markdown("Explore over 70,000 UFO sighting reports from the NUFORC database.")

st.sidebar.header("🔍 Filters")

countries = sorted(ufo['country'].unique().tolist())
selected_countries = st.sidebar.multiselect(
    "Select Country",
    options=countries,
    default=countries
)

min_year = int(ufo['year'].min())
max_year = int(ufo['year'].max())
year_range = st.sidebar.slider(
    "Select Year Range",
    min_value=min_year,
    max_value=max_year,
    value=(1990, max_year)
)

shapes = sorted(ufo['shape'].unique().tolist())
selected_shapes = st.sidebar.multiselect(
    "Select UFO Shape",
    options=shapes,
    default=shapes
)

filtered = ufo[
    (ufo['country'].isin(selected_countries)) &
    (ufo['year'].between(year_range[0], year_range[1])) &
    (ufo['shape'].isin(selected_shapes))
]

st.markdown("---")
col1, col2, col3 = st.columns(3)
col1.metric("Total Sightings", f"{len(filtered):,}")
col2.metric("Countries", filtered['country'].nunique())
col3.metric("Unique Shapes", filtered['shape'].nunique())
st.markdown("---")

country_counts = filtered['country'].value_counts().reset_index()
country_counts.columns = ['country', 'count']
fig1 = px.bar(
    country_counts,
    x='country', y='count',
    color='country',
    title='UFO Sightings Are Overwhelmingly Concentrated in the United States',
    labels={'country': 'Country', 'count': 'Number of Sightings'}
)
st.plotly_chart(fig1, use_container_width=True)

yearly = filtered.groupby('year').size().reset_index(name='count')
fig2 = px.line(
    yearly,
    x='year', y='count',
    title='UFO Sightings Over Time',
    labels={'year': 'Year', 'count': 'Number of Sightings'}
)
st.plotly_chart(fig2, use_container_width=True)

top_shapes = filtered['shape'].value_counts().head(10).reset_index()
top_shapes.columns = ['shape', 'count']
fig3 = px.bar(
    top_shapes,
    x='shape', y='count',
    color='shape',
    title='Top 10 UFO Shapes Reported',
    labels={'shape': 'Shape', 'count': 'Number of Sightings'}
)
st.plotly_chart(fig3, use_container_width=True)

map_df = filtered.sample(min(3000, len(filtered)))
fig4 = px.scatter_geo(
    map_df,
    lat='latitude',
    lon='longitude',
    color='country',
    hover_name='city',
    title='UFO Sightings Are Highly Concentrated in North America',
    opacity=0.4
)
st.plotly_chart(fig4, use_container_width=True)

top5 = filtered['shape'].value_counts().head(5).index.tolist()
shape_time = filtered[filtered['shape'].isin(top5)]
shape_year = shape_time.groupby(
    ['year', 'shape']
).size().reset_index(name='count')
fig5 = px.line(
    shape_year,
    x='year', y='count',
    color='shape',
    title='Light-Shaped UFO Sightings Surge and Dominate After 2000',
    labels={'year': 'Year', 'count': 'Sightings', 'shape': 'UFO Shape'}
)
st.plotly_chart(fig5, use_container_width=True)

st.markdown("---")
st.caption("Data source: National UFO Reporting Center (NUFORC)")