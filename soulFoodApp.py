import pandas as pd
from dash import Dash, dcc, html
from dash.dependencies import Input, Output
import plotly.express as px

df = pd.read_csv("formatted_sales.csv")

# Converting date to datetime for proper plotting
df['Date'] = pd.to_datetime(df['Date'])

# List of regions and option for filtering
regions = df['Region'].unique().tolist()
regions.sort() 
regions.insert(0, 'all')  

# app setup
app = Dash(__name__)
app.title = "Pink Morsel Sales Visualiser"

# creating layout for the app
app.layout = html.Div([
    # Header
    html.H1(
        "Pink Morsel Sales Over Time",
        style={'textAlign': 'center', 'color': '#4B0082', 'marginBottom': '30px'}
    ),

    # Radio button for selecting region
    html.Div([
        html.Label("Select Region:", style={'fontWeight': 'bold', 'marginRight': '10px'}),
        dcc.RadioItems(
            id='region-selector',
            options=[{'label': r.capitalize(), 'value': r} for r in regions],
            value='all',
            inline=True,
            inputStyle={"margin-right": "5px", "margin-left": "15px"}
        )
    ], style={'textAlign': 'center', 'marginBottom': '30px'}),

    # Line chart placeholder to update based on region selection
    dcc.Graph(id='sales-line-chart'),

    # adding footer notes to guide user for ease of use
    html.P(
        "Hover over the points to see exact daily sales. Use the region selector to focus on specific areas.",
        style={'textAlign': 'center', 'fontStyle': 'italic', 'marginTop': '20px'}
    )
], style={'fontFamily': 'Arial, sans-serif', 'backgroundColor': '#F0F8FF', 'padding': '20px'})


# Callback to update chart when region changes
@app.callback(
    Output('sales-line-chart', 'figure'),
    Input('region-selector', 'value')
)
def update_chart(selected_region):
    # Filter the data based on the selected region
    if selected_region == 'all':
        df_filtered = df.groupby('Date')['Sales'].sum().reset_index()
    else:
        df_filtered = df[df['Region'] == selected_region].groupby('Date')['Sales'].sum().reset_index()

    # Creating the line chart
    fig = px.line(
        df_filtered,
        x='Date',
        y='Sales',
        title=f"Daily Sales of Pink Morsels ({selected_region.capitalize()})",
        labels={'Sales': 'Sales ($)', 'Date': 'Date'},
    )

    # Styling for a clean and professional look
    fig.update_layout(
        plot_bgcolor='#FFFFFF',
        paper_bgcolor='#F0F8FF',
        title_font_size=22,
        title_font_color='#4B0082',
        xaxis=dict(showgrid=True, gridcolor='#E5ECF6'),
        yaxis=dict(showgrid=True, gridcolor='#E5ECF6')
    )

    return fig

if __name__ == '__main__':
    app.run(debug=True, port=8050)
