import plotly.express as px

def plot_ticket_priority(df):
    fig = px.histogram(df, x='priority', title='Ticket Priority Distribution')
    return fig

def plot_ticket_category(df):
    fig = px.pie(df, names='category', title='Ticket Category Breakdown')
    return fig
