import dash
from dash import dcc, html
from dash.dependencies import Input, Output
import plotly.express as px
import pandas as pd
import os

# THis is the the directory where churn_dash.py is located 
base_dir = os.path.dirname(os.path.abspath(__file__))

data_path = os.path.join(base_dir, '..', 'data', 'cleaned_churn_data.csv')

# load data
df = pd.read_csv(data_path)

# initialize the dash 
app = dash.Dash(__name__)

#layout
app.layout = html.Div(style={'fontFamily': 'Arial, sans-serif', 'padding': '20px'}, children=[
    html.H1("Customer Churn Interactive Dashboard", style={'textAlign': 'center', 'color': '#2c3e50'}),
    
    html.Div([
        html.Label("Select Contract Type:"),
        dcc.Dropdown(
            id='contract-dropdown',
            options=[{'label': i, 'value': i} for i in df['Contract'].unique()],
            value=df['Contract'].unique()[0],
            clearable=False,
            style={'width': '50%'}
        ),
    ], style={'marginBottom': '30px'}),

    html.Div([
        html.Div([
            dcc.Graph(id='churn-pie-chart')
        ], style={'width': '48%', 'display': 'inline-block'}),
        
        html.Div([
            dcc.Graph(id='monthly-charges-hist')
        ], style={'width': '48%', 'display': 'inline-block'}),
    ])
])

#callback
@app.callback(
    [Output('churn-pie-chart', 'figure'),
     Output('monthly-charges-hist', 'figure')],
    [Input('contract-dropdown', 'value')]
)
def update_graphs(selected_contract):
    filtered_df = df[df['Contract'] == selected_contract]
    
    pie_fig = px.pie(
        filtered_df, 
        names='Churn', 
        title=f'Churn Proportion for {selected_contract}',
        color_discrete_sequence=px.colors.sequential.RdBu
    )
    
    hist_fig = px.histogram(
        filtered_df, 
        x='MonthlyCharges', 
        color='Churn',
        title=f'Monthly Charges Distribution ({selected_contract})',
        barmode='overlay'
    )
    
    return pie_fig, hist_fig

# run the server
if __name__ == '__main__':
    print("Dashboard starting... Open http://127.0.0.1:8050 in your browser.")
    app.run(debug=True)