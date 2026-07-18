"""Generación del mapa choropleth animado de tasa de crecimiento del PIB."""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from src.gdp_pipeline.config import OUTPUT_HTML_PATH


def chloroleptic_map(df_long: pd.DataFrame) -> go.Figure:
    """Genera y guarda en disco el choropleth animado a partir del formato largo."""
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

    fig.update_layout(
        geo=dict(
            showframe=False,
            showcoastlines=True,
            projection_type='natural earth'
        )
    )

    fig.write_html(OUTPUT_HTML_PATH)

    return fig
