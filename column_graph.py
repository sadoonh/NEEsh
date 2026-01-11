from nicegui import ui
import colors 

def create_column_graph(name, categories, data, text_style, axis_style, split_style, animation_speed):
    """
    Renders a column graph.
    :param name: The name of the data series (e.g. 'Sales', 'Revenue')
    """
    ui.echart({
        'animationDuration': animation_speed,
        'animationDurationUpdate': animation_speed,
        'animationEasing': 'cubicOut',
        'backgroundColor': 'transparent',
        'tooltip': {'trigger': 'axis'},
        'grid': {'left': '3%', 'right': '4%', 'bottom': '3%', 'containLabel': True},
        'xAxis': {
            'data': categories, 
            'axisLabel': text_style, 
            'axisLine': axis_style
        },
        'yAxis': {
            'axisLabel': text_style, 
            'splitLine': split_style
        },
        'series': [{
            'name': name, 
            'type': 'bar', 
            'data': data, 
            'itemStyle': {'color': colors.ACCENT, 'borderRadius': [4, 4, 0, 0]},
            'label': {'show': True, 'position': 'top', 'color': '#fff'}
        }]
    }).classes('w-full lg:w-3/5 h-96')