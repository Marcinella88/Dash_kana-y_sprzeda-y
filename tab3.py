from dash import dcc, html
import plotly.graph_objects as go

def render_tab(df):

    day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    df_dayname = df.copy()
    df_dayname['day_name'] = df_dayname['tran_date'].dt.day_name()

    grouped = (df_dayname[df_dayname['total_amt'] > 0].pivot_table(index='day_name', columns='Store_type', values='total_amt', aggfunc='sum').round(2))
    grouped = grouped.reindex(day_order)

    data_bar = []
    for col in grouped.columns:
        data_bar.append(go.Bar(
            x=grouped.index,
            y=grouped[col],
            name=col,
            hoverinfo='text',
            hovertext=[f'{y/1e3:.2f}k' for y in grouped[col].values]
        ))

    fig = go.Figure(data=data_bar,layout=go.Layout(title='Sprzedaż wg typów kanałów z podziałem na dni tygodnia',barmode='group'))


    layout =    html.Div([html.H1('Kanały sprzedaży', style={'text-align': 'center'}),
                html.Div([
                            html.Div([dcc.Graph(id='bar-store-weekday', figure=fig, style={'height': '500px'})], style={'width': '50%', 'padding': '0 10px'}),
                            html.Div([
                                    dcc.Dropdown(id='store-type-list',
                                                options=[{'label': Store_type, 'value': Store_type} for Store_type in df['Store_type'].unique()],
                                                value=df['Store_type'].unique()[0]
                                                ),
                                    dcc.Graph(id='hist-store-type-age')], 
                                    style={'width': '50%', 'padding': '0 10px'})
                        ], style={'display': 'flex', 'align-items': 'flex-start'})
                        ])
    
    return layout