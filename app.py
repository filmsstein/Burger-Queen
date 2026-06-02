import pandas as pd
import dash
from dash import dcc, html
import plotly.express as px

# Load data
sales = pd.read_csv('data/sales_data.csv', parse_dates=['Date'])
inventory = pd.read_csv('data/inventory_data.csv')
menu = pd.read_csv('data/menu_items.csv')

# Merge sales with menu info
sales = sales.merge(menu[['Item', 'Category']], on='Item', how='left')

# Aggregate metrics
sales['Revenue'] = sales['Quantity'] * sales['Price']
daily_sales = sales.groupby('Date').agg({'Revenue': 'sum'}).reset_index()
category_sales = sales.groupby('Category').agg({'Revenue': 'sum'}).reset_index()
top_items = sales.groupby('Item').agg({'Quantity': 'sum'}).sort_values(by='Quantity', ascending=False).head(5).reset_index()

# Dash app
app = dash.Dash(__name__)
app.title = 'BurgerQueen Sales Dashboard'

app.layout = html.Div([
    html.H1('🍔 BurgerQueen Sales & Inventory Dashboard', style={'textAlign': 'center'}),

    dcc.Graph(
        id='daily-sales-chart',
        figure=px.line(daily_sales, x='Date', y='Revenue', title='Daily Sales Revenue')
    ),

    dcc.Graph(
        id='category-sales-chart',
        figure=px.pie(category_sales, names='Category', values='Revenue', title='Revenue by Category')
    ),

    dcc.Graph(
        id='top-items-chart',
        figure=px.bar(top_items, x='Item', y='Quantity', title='Top 5 Selling Items', color='Item')
    ),

    dcc.Graph(
        id='inventory-chart',
        figure=px.bar(inventory, x='Ingredient', y='Remaining_Stock',
                      title='Current Inventory Levels',
                      color=inventory['Remaining_Stock'] < 50,
                      labels={'color': 'Low Stock'})
    ),
])

if __name__ == '__main__':
    app.run_server(debug=True)
