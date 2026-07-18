import plotly.express as px
import pandas as pd
from load_data import *
from clean_data import *

def chloroleptic_map(df: pd.DataFrame):
    df_long = pd.melt(
    df,
    id_vars=['Country Name', 'Country Code'],
    var_name='Year',
    value_name='Change Rate GDP'
    )

    df_long['Year'] = df_long['Year'].astype(str)
    df_long = df_long.sort_values(by='Year')

    fig = px.choropleth(
        df_long,
        locations='Country Code',
        locationmode='ISO-3',
        hover_name='Country Name',
        color='Change Rate GDP',
        animation_frame='Year',
        color_continuous_scale=px.colors.sequential.Viridis,
        range_color=(df_long['Change Rate GDP'].min(), df_long['Change Rate GDP'].max()),
    )
    title='Historical GDP Change Rate'

    fig.update_layout(
        geo=dict(
            showframe=False,
            showcoastlines=True,
            projection_type='natural earth'
        )
    )

    fig.write_html('GDP_temporalmap.html')
    
    return fig
    
if __name__=='__main__':
    data = clean_nan_countries(load_data('./Data/Historic_PIB_*.csv'))
    metadata = load_country_metadata('./Data/Metadata_Country_*.csv')
    fig = chloroleptic_map(filter_aggregates(data, metadata))
    fig.show()