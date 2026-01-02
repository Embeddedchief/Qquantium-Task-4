import pandas as pd
from dash import Dash, dcc, html
import plotly.express as px

df = pd.read_csv("formatted_sales.csv")

# converting date to datetime
df['Date'] = pd.to_datetime(df['Date'])

# aggregate sales per date
df_daily = df.groupby('Date')['Sales'].sum().reset_index()

# dashapp setup
app = Dash(__name__)
app.title = "Pink Morsel Sales Visualiser"

# layout setup
app.layout = html.Div([
    html.H1("Pink Morsel Sales Over Time", style={'textAlign': 'center'}),

    dcc.Graph(
        id='sales-line-chart',
        figure=px.line(
            df_daily,
            x='Date',
            y='Sales',
            title="Daily Sales of Pink Morsels",
            labels={'Sales': 'Sales ($)', 'Date': 'Date'},
        )
    ),

    html.P(
        "Observe the chart to see sales before and after the Pink Morsel price increase on 15th Jan 2021.",
        style={'textAlign': 'center', 'fontStyle': 'italic'}
    )
])


if __name__ == '__main__':
    app.run(debug=True, port=8050)

