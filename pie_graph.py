from nicegui import ui
import colors

def create_pie_graph(name, data, text_style, animation_speed):
    """
    Renders a pie chart with the provided data.
    """
    ui.echart({
        'animationDuration': animation_speed,
        'animationDurationUpdate': animation_speed,
        'animationEasing': 'cubicOut',
        'backgroundColor': 'transparent',
        'tooltip': {'trigger': 'item'},
        'legend': {'orient': 'vertical', 'left': 'left', 'textStyle': text_style},
        
        # Dynamic Data inserted here
        'series': [{
            'name': name, 
            'type': 'pie', 
            'radius': ['30%', '70%'], 
            'data': data,
            'itemStyle': {'borderRadius': 5, 'borderColor': colors.SECONDARY, 'borderWidth': 1},
            'label': {'show': True, 'color': colors.WHITE, 'formatter': '{b}\n {d}%'}
        }]
    })