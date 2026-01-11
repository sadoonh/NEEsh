# ---------------------------------------------------------
# CONFIG & STYLES
# ---------------------------------------------------------
ANIMATION_SPEED = 2000 
TEXT_STYLE = {'color': '#e5e7eb'}
AXIS_STYLE = {'lineStyle': {'color': '#666'}}
SPLIT_STYLE = {'lineStyle': {'color': '#333'}}

BASE_CHART_CONFIG = {
    'animationDuration': ANIMATION_SPEED,
    'animationDurationUpdate': ANIMATION_SPEED,
    'animationEasing': 'cubicOut',
    'backgroundColor': 'transparent',
}

# ---------------------------------------------------------
# DATA
# ---------------------------------------------------------
categories = ['solar', 'battery', 'wind', 'tline', 'substation']
bar_data = [15, 11, 8, 6, 6]

pie_data = [
    {'name': 'solar', 'value': 15},
    {'name': 'battery', 'value': 11},
    {'name': 'wind', 'value': 8},
    {'name': 'tline', 'value': 6},
    {'name': 'substation', 'value': 6},
]

# ---------------------------------------------------------
# TABLE CONFIG
# ---------------------------------------------------------
# We update the keys here to match the new column names
bar_table_rows = [{'technology': t, 'file_count': v} for t, v in zip(categories, bar_data)]

bar_cols = [
    {'name': 'technology', 'label': 'TECHNOLOGY', 'field': 'technology', 'align': 'left', 'sortable': True},
    {'name': 'file_count', 'label': 'FILE COUNT', 'field': 'file_count', 'align': 'center', 'sortable': True},
]

# Optional: If you still need pie_cols for the same data
pie_cols = [
    {'name': 'technology', 'label': 'TECHNOLOGY', 'field': 'name', 'align': 'center', 'sortable': True},
    {'name': 'value', 'label': 'FILE COUNT', 'field': 'value', 'align': 'center', 'sortable': True},
]