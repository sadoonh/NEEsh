from nicegui import ui

# 1. Enable Dark Mode
ui.dark_mode().enable()

# ---------------------------------------------------------
# FIX: REMOVE DEFAULT PAGE PADDING
# ---------------------------------------------------------
ui.query('.nicegui-content').classes('p-0')

# ---------------------------------------------------------
# CUSTOM CSS
# ---------------------------------------------------------
ui.add_head_html('''
<style>
    .q-splitter__separator {
        background-color: #334155 !important;
        width: 1px !important;
    }

    /* --- MASKED TEXT EFFECT --- */
    .masked-text {
        font-size: 3rem;a
        font-weight: 900;
        font-family: 'Inter', system-ui, -apple-system, sans-serif;
        letter-spacing: -0.05em;
        line-height: 1;
        color: transparent;
        background-image: url('https://images.unsplash.com/photo-1700411360745-a499f4adf127?q=80&w=1740&auto=format&fit=crop&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop'); 
        background-size: 200%; 
        background-position: 0 50%;
        background-clip: text;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: animate-background 7s infinite alternate linear;
        user-select: none;
        cursor: default;
    }

    @keyframes animate-background {
        0% { background-position: 0% 50%; }
        100% { background-position: 100% 50%; }
    }

    /* --- TABLE HEADER FIX --- */
    .distinct-header thead tr th {
        background-color: #0f172a !important; 
        color: #fff !important;             
        font-weight: 800 !important;           
        letter-spacing: 0.05em;
        text-transform: uppercase;
        border-bottom: 2px solid #334155 !important;
        text-align: center !important; 
        vertical-align: middle !important;
    }
    
    .distinct-header thead th {
        position: sticky;
        z-index: 1;
        top: 0;
    }
</style>
''')

# ---------------------------------------------------------
# DATA & CONFIG
# ---------------------------------------------------------
ANIMATION_SPEED = 2000 
TEXT_STYLE = {'color': '#e5e7eb'}
AXIS_STYLE = {'lineStyle': {'color': '#666'}}
SPLIT_STYLE = {'lineStyle': {'color': '#333'}}

base_chart_config = {
    'animationDuration': ANIMATION_SPEED,
    'animationDurationUpdate': ANIMATION_SPEED,
    'animationEasing': 'cubicOut',
    'backgroundColor': 'transparent',
}

# --- Data ---
categories = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
bar_data = [120, 200, 150, 80, 70, 110]
pie_data = [
    {'name': 'Direct', 'value': 335},
    {'name': 'Email', 'value': 310},
    {'name': 'Ad Network', 'value': 234},
    {'name': 'Affiliate', 'value': 135},
]

# --- Tables ---
bar_table_rows = [{'month': m, 'sales': v} for m, v in zip(categories, bar_data)]
bar_cols = [
    {'name': 'month', 'label': 'MONTH', 'field': 'month', 'align': 'center', 'sortable': True},
    {'name': 'sales', 'label': 'REVENUE ($)', 'field': 'sales', 'align': 'center', 'sortable': True},
]
pie_cols = [
    {'name': 'source', 'label': 'SOURCE', 'field': 'name', 'align': 'center', 'sortable': True},
    {'name': 'value', 'label': 'VISITORS', 'field': 'value', 'align': 'center', 'sortable': True},
]

# ---------------------------------------------------------
# REFRESHABLE FUNCTIONS
# ---------------------------------------------------------
@ui.refreshable
def show_sales_content():
    with ui.card().classes('w-full bg-slate-900 border border-slate-700').props('flat'):
        with ui.row().classes('w-full items-center'):
            ui.echart({
                **base_chart_config,
                'tooltip': {'trigger': 'axis'},
                'grid': {'left': '3%', 'right': '4%', 'bottom': '3%', 'containLabel': True},
                'xAxis': {'data': categories, 'axisLabel': TEXT_STYLE, 'axisLine': AXIS_STYLE},
                'yAxis': {'axisLabel': TEXT_STYLE, 'splitLine': SPLIT_STYLE},
                'series': [{'name': 'Sales', 'type': 'bar', 'data': bar_data, 
                            'itemStyle': {'color': '#4a90e2', 'borderRadius': [4, 4, 0, 0]},
                            'label': {'show': True, 'position': 'top', 'color': '#fff'}}]
            }).classes('w-full lg:w-3/5 h-96')
            
            with ui.column().classes('w-full lg:w-2/5 p-4'):
                ui.table(columns=bar_cols, rows=bar_table_rows) \
                    .classes('w-full bg-[#1D293D] text-slate-200 distinct-header') \
                    .props('flat bordered density="comfortable" separator="cell"')

@ui.refreshable
def show_traffic_content():
    with ui.card().classes('w-full bg-slate-900 border border-slate-700').props('flat'):
        with ui.row().classes('w-full items-center'):
            ui.echart({
                **base_chart_config,
                'tooltip': {'trigger': 'item'},
                'legend': {'orient': 'vertical', 'left': 'left', 'textStyle': TEXT_STYLE},
                'series': [{'name': 'Access', 'type': 'pie', 'radius': ['30%', '70%'], 'data': pie_data,
                            'itemStyle': {'borderRadius': 5, 'borderColor': '#1a202c', 'borderWidth': 2},
                            'label': {'show': True, 'color': '#fff', 'formatter': '{b}\n{c} ({d}%)'}}]
            }).classes('w-full lg:w-3/5 h-96')

            with ui.column().classes('w-full lg:w-2/5 p-4'):
                ui.table(columns=pie_cols, rows=pie_data) \
                    .classes('w-full bg-[#1D293D] text-slate-200 distinct-header') \
                    .props('flat bordered density="comfortable" separator="cell"')

# ---------------------------------------------------------
# UI LAYOUT
# ---------------------------------------------------------
with ui.column().classes('w-full h-screen p-0 gap-2 bg-[#1D293D]'):
    
    # 1. HEADER
    with ui.row().classes('w-full items-center p-0 pl-6 border-b-2 border-slate-300 bg-slate-900'):
        with ui.row().classes('items-baseline gap-2 pl-2'):
            ui.html('<div class="masked-text">NEE.sh</div>')
            ui.label('Pipeline Analytics').classes('text-xs text-slate-400 font-mono tracking-widest uppercase mb-1')
        ui.space()

    # 2. SPLITTER
    with ui.splitter(value=8).classes('w-full flex-grow') as splitter:
        
        # --- LEFT: SIDEBAR ---
        with splitter.before:
            with ui.tabs() \
                .props('vertical active-class="text-blue-400 bg-slate-800" indicator-color="orange"') \
                .classes('w-full h-full bg-slate-900 text-white') as tabs:
                
                sales_tab = ui.tab('Sales', icon='trending_up').classes('h-16 justify-center')
                traffic_tab = ui.tab('Traffic', icon='donut_large').classes('h-16 justify-center')

        # --- RIGHT: CONTENT ---
        with splitter.after:
            with ui.tab_panels(tabs, value=sales_tab).props('vertical').classes('w-full h-full bg-slate-800 p-2'):
                
                with ui.tab_panel(sales_tab).classes('w-full h-full p-0 gap-4'):                    
                    show_sales_content()

                with ui.tab_panel(traffic_tab).classes('w-full h-full p-0 gap-2'):                    
                    show_traffic_content()

# ---------------------------------------------------------
# LOGIC
# ---------------------------------------------------------
def on_tab_changed(e):
    if e.value == 'Sales':
        show_sales_content.refresh()
    elif e.value == 'Traffic':
        show_traffic_content.refresh()

tabs.on_value_change(on_tab_changed)

ui.run(title='NEE.sh', reload=True)