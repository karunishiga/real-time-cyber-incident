import pandas as pd
import datetime
from dash import Dash, html, dcc, Output, Input
import plotly.express as px

DATA_PATH = "cyber_incidents_dataset.csv"

def load_latest_india_data():
    # Load and clean data
    df = pd.read_csv(DATA_PATH)
    df.columns = df.columns.str.strip().str.lower()
    df['date'] = pd.to_datetime(df['date'], errors='coerce')
    df = df.dropna(subset=['date'])

    # Filter for India and last 5 minutes
    now = datetime.datetime.now()
    five_min_ago = now - datetime.timedelta(minutes=5)
    india_df = df[df['location'].str.contains("India", case=False, na=False)]
    india_df = india_df[india_df['date'] >= five_min_ago]

    # Add month for plotting
    if not india_df.empty:
        india_df = india_df.copy()
        india_df.loc[:, 'month'] = india_df['date'].dt.to_period('M').astype(str)
    else:
        india_df['month'] = []

    return india_df

app = Dash(__name__)

app.layout = html.Div([
    html.H1("Real-Time Cyber Security Incidents in India (Last 5 Minutes)", style={'textAlign': 'center'}),
    dcc.Interval(id='interval-component', interval=5*60*1000, n_intervals=0),  # 5 minutes
    html.Div(id='dashboard-content')
], style={'backgroundColor': '#0a1a2f', 'color': '#fff', 'padding': '20px', 'fontFamily': 'Arial'})

@app.callback(
    Output('dashboard-content', 'children'),
    Input('interval-component', 'n_intervals')
)
def update_dashboard(n):
    india_df = load_latest_india_data()

    if india_df.empty:
        return html.Div("No incidents in the last 5 minutes.", style={'textAlign': 'center', 'fontSize': 24})

    # Incidents over time (by minute)
    india_df['minute'] = india_df['date'].dt.strftime('%H:%M')
    incidents_per_minute = india_df.groupby('minute').size().reset_index(name='incidents')

    # Incidents by category (top 5)
    category_counts = india_df['category'].value_counts().nlargest(5).reset_index()
    category_counts.columns = ['category', 'count']

    # Incidents by type (pie) - use 'category' as 'type'
    type_counts = india_df['category'].value_counts().nlargest(5).reset_index()
    type_counts.columns = ['type', 'count']

    # Incidents by severity (bar)
    if 'severity' in india_df.columns:
        severity_counts = india_df['severity'].value_counts().reset_index()
        severity_counts.columns = ['severity', 'count']
    else:
        severity_counts = pd.DataFrame({'severity': [], 'count': []})

    return html.Div([
        html.Div([
            html.Div([
                dcc.Graph(
                    figure=px.line(incidents_per_minute, x='minute', y='incidents', title="Incidents per Minute (Last 5 Minutes)")
                )
            ], style={'width': '32%', 'display': 'inline-block', 'verticalAlign': 'top'}),
            html.Div([
                dcc.Graph(
                    figure=px.pie(type_counts, names='type', values='count', title="Incidents by Type")
                )
            ], style={'width': '32%', 'display': 'inline-block', 'verticalAlign': 'top'}),
            html.Div([
                dcc.Graph(
                    figure=px.bar(severity_counts, x='severity', y='count', title="Incidents by Severity")
                )
            ], style={'width': '32%', 'display': 'inline-block', 'verticalAlign': 'top'}),
        ]),
        html.Div([
            html.Div([
                html.H3("Total Incidents (Last 5 Minutes)"),
                html.H2(f"{len(india_df)}")
            ], style={'width': '32%', 'display': 'inline-block', 'textAlign': 'center'}),
            html.Div([
                dcc.Graph(
                    figure=px.bar(category_counts, x='category', y='count', title="Incidents by Category")
                )
            ], style={'width': '65%', 'display': 'inline-block'}),
        ]),
    ])

if __name__ == "__main__":
    app.run(debug=True)