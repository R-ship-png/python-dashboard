from dash import Dash, html, dcc, callback, Output, Input
import plotly.express as px
import pandas as pd

# Sample sales data
df = pd.DataFrame({
    "Region": ["North", "South", "East", "West"] * 2,
    "Category": ["Tech", "Tech", "Furniture", "Furniture"] * 2,
    "Revenue": [12000, 15000, 8000, 9500, 14000, 16500, 7200, 11000]
})

app = Dash(__name__)

# HTML Layout structure
app.layout = html.Div(style={"fontFamily": "Arial", "padding": "20px"}, children=[
    html.H1("Sales Performance Dashboard", style={"textAlign": "center"}),
    
    # Filter section
    html.Div([
        html.Label("Select Product Category:"),
        dcc.Dropdown(
            id="cat-filter",
            options=[{"label": c, "value": c} for c in df["Category"].unique()],
            value="Tech",
            clearable=False
        )
    ], style={"width": "40%", "marginBottom": "20px"}),

    # Dynamic KPI & Chart section
    html.Div(id="kpi-banner", style={"fontSize": "20px", "fontWeight": "bold", "marginBottom": "15px"}),
    dcc.Graph(id="sales-bar-chart")
])

# Callback to link dropdown input to KPI text and chart
@callback(
    Output("kpi-banner", "children"),
    Output("sales-bar-chart", "figure"),
    Input("cat-filter", "value")
)
def update_view(selected_cat):
    filtered = df[df["Category"] == selected_cat]
    total_rev = filtered["Revenue"].sum()
    fig = px.bar(filtered, x="Region", y="Revenue", title=f"{selected_cat} Revenue by Region")
    return f"Total {selected_cat} Revenue: ${total_rev:,}", fig

if __name__ == "__main__":
    app.run(debug=True)