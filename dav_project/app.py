import pandas as pd
import dash
from dash import dcc, html
from dash.dependencies import Input, Output
import plotly.express as px
import plotly.graph_objects as go
import dash_bootstrap_components as dbc

# ------------------------------------
# 1️⃣ Data
# ------------------------------------
gdp = pd.DataFrame({
    "Year": [2020, 2021, 2022, 2023, 2024],
    "GDP_Growth_%": [3.5, 8.7, 7.0, 6.3, 6.8],
    "IT_Contribution_%": [7.1, 7.6, 8.0, 8.4, 8.8],
    "Manufacturing_%": [15.0, 16.5, 17.0, 17.8, 18.3],
    "Services_%": [53.0, 54.2, 55.5, 56.1, 56.8]
})

it = pd.DataFrame({
    "Company": ["TCS", "Infosys", "Wipro", "HCL", "Tech Mahindra"],
    "Revenue_INR_Cr": [250000, 180000, 150000, 145000, 120000]
})

skills = pd.DataFrame({
    "Year": [2020, 2021, 2022, 2023, 2024],
    "Total_Trained_IT_ITes": [50000, 75000, 100000, 120000, 150000],
    "Total_Placed_IT_ITes": [25000, 50000, 80000, 95000, 120000],
    "IT_Sector_Contribution_to_GDP_pct": [7.1, 7.6, 8.0, 8.4, 8.8],
    "Average_Salary_IT_Freshers_lpa": [3.5, 3.8, 4.2, 4.5, 5.0]
})

women = pd.DataFrame({
    "Year": [2020, 2021, 2022, 2023, 2024],
    "Women_Workforce_Million": [105, 112, 120, 128, 135],
    "Women_in_Tech_%": [25, 27, 30, 33, 35],
    "Women_in_Leadership_%": [8, 9, 11, 13, 15]
})

# ------------------------------------
# 2️⃣ Initialize
# ------------------------------------
app = dash.Dash(__name__, external_stylesheets=[dbc.themes.CYBORG])
app.title = "India IT & Skill Development Dashboard"

# ------------------------------------
# 3️⃣ Layout
# ------------------------------------
app.layout = dbc.Container([
    dbc.Row([
        dbc.Col(html.H2("India’s IT & Skill Development (2020–2024)",
                        className="text-center text-info mb-4"), width=12)
    ], className="mb-4"),

    dbc.Row([
        dbc.Col([
            html.Label("Select Visualization Dataset:"),
            dcc.Dropdown(
                id='dataset-selector',
                options=[
                    {'label': 'India Growth (GDP Trends)', 'value': 'gdp'},
                    {'label': 'IT Companies Revenue', 'value': 'it'},
                    {'label': 'Skill Development (2020–2024)', 'value': 'skills'},
                    {'label': 'Women in Workforce', 'value': 'women'}
                ],
                value='gdp',
                clearable=False,
                style={'color': 'black'}
            )
        ], width=4)
    ], className="mb-4"),

    dbc.Row([dbc.Col(dcc.Graph(id='main-graph'), width=12)]),
    dbc.Row([dbc.Col(dcc.Graph(id='sub-graph'), width=12)])
], fluid=True)

# ------------------------------------
# 4️⃣ Callback
# ------------------------------------
@app.callback(
    [Output('main-graph', 'figure'),
     Output('sub-graph', 'figure')],
    [Input('dataset-selector', 'value')]
)
def update_dashboard(selected):
    if selected == 'gdp':
        fig1 = go.Figure()
        colors = ["#FF6F61", "#FFD166", "#06D6A0", "#118AB2"]
        cols = gdp.columns[1:]
        for c, color in zip(cols, colors):
            fig1.add_trace(go.Scatter(
                x=gdp['Year'], y=gdp[c],
                mode='lines+markers',
                name=c,
                line=dict(color=color, width=3),
                marker=dict(size=8)
            ))
        fig1.update_layout(title='Economic Growth Indicators (2020–2024)',
                           template='plotly_dark')

        corr = gdp.corr(numeric_only=True)
        fig2 = px.imshow(
            corr.values,
            labels=dict(x="Indicators", y="Indicators", color="Correlation"),
            x=corr.columns,
            y=corr.index,
            text_auto=True,
            title="Correlation of Growth Indicators",
            color_continuous_scale='Turbo'
        )
        fig2.update_layout(template='plotly_dark')

    elif selected == 'it':
        company_colors = {
            "TCS": "#FF6F61",
            "Infosys": "#6A4C93",
            "Wipro": "#FFD166",
            "HCL": "#06D6A0",
            "Tech Mahindra": "#118AB2"
        }

        fig1 = px.bar(
            it,
            x='Company',
            y='Revenue_INR_Cr',
            color='Company',
            color_discrete_map=company_colors,
            title='Top IT Companies Revenue (FY23–FY25)',
            text_auto='.2s'
        )
        fig1.update_layout(template='plotly_dark')

        fig2 = px.pie(
            it,
            names='Company',
            values='Revenue_INR_Cr',
            title='Revenue Share by Company',
            hole=0.4,
            color='Company',
            color_discrete_map=company_colors
        )
        fig2.update_layout(template='plotly_dark')

    elif selected == 'skills':
        fig1 = go.Figure()
        fig1.add_trace(go.Scatter(
            x=skills['Year'], y=skills['Total_Trained_IT_ITes'],
            name='Trained',
            mode='lines+markers',
            line=dict(color="#FFD166", width=3)
        ))
        fig1.add_trace(go.Scatter(
            x=skills['Year'], y=skills['Total_Placed_IT_ITes'],
            name='Placed',
            mode='lines+markers',
            line=dict(color="#06D6A0", width=3)
        ))
        fig1.update_layout(
            title='Skill Development: Training vs Placement (2020–2024)',
                           template='plotly_dark')

        fig2 = go.Figure()
        fig2.add_trace(go.Bar(
            x=skills['Year'],
            y=skills['IT_Sector_Contribution_to_GDP_pct'],
            name='IT GDP Contribution (%)',
            marker_color='#118AB2'
        ))

        fig2.add_trace(go.Scatter(
            x=skills['Year'],
            y=skills['Average_Salary_IT_Freshers_lpa'],
            name='Average Fresher Salary (LPA)',
            mode='lines+markers',
            line=dict(color='#FF6F61', width=3),
            yaxis='y2'
        ))
        fig2.update_layout(
            title='IT Sector GDP Contribution vs Average Fresher Salary',
            yaxis=dict(title='IT GDP Contribution (%)'),
            yaxis2=dict(title='Salary (LPA)', overlaying='y', side='right'),
            template='plotly_dark'
        )

    elif selected == 'women':
        fig1 = go.Figure()
        colors = ["#F72585", "#7209B7", "#3A0CA3"]
        cols = women.columns[1:]
        for c, color in zip(cols, colors):
            fig1.add_trace(go.Scatter(
                x=women['Year'], y=women[c],
                mode='lines+markers',
                name=c,
                line=dict(color=color, width=3)
            ))
        fig1.update_layout(title='Women in Workforce & Tech Participation',
                           template='plotly_dark')

        last_row = women.iloc[-1]
        fig2 = px.pie(
            names=women.columns[1:],
            values=last_row[1:],
            title=f'Women Workforce Distribution in {last_row["Year"]}',
            hole=0.5,
            color_discrete_sequence=["#F72585", "#7209B7", "#3A0CA3"]
        )
        fig2.update_layout(template='plotly_dark')

    else:
        fig1, fig2 = go.Figure(), go.Figure()

    return fig1, fig2


# ------------------------------------
# 5️⃣ Run
# ------------------------------------
if __name__ == "__main__":
    app.run(debug=True)
