from nicegui import ui
import colors
import backend
import header
import sidebar
import column_graph
import pie_graph
import table
import math

# ---------------------------------------------------------
# CSS & STYLING
# ---------------------------------------------------------

CUSTOM_CSS = f'''
<style>
    /* --- NEW GLASSMORPHISM CSS --- */
    .glass-card {{
        /* Adapted to fit the grid container */
        width: 100%; 
        height: 100%;
        
        /* Dark Mode Adjusted Glass Style */
        background: rgba(255, 255, 255, 0.05); 
        backdrop-filter: blur(15px);
        -webkit-backdrop-filter: blur(15px);
        border-radius: 20px;
        border: 1px solid rgba(255, 255, 255, 0.05);
        
        box-shadow: 
            0 8px 32px rgba(0, 0, 0, 0.2),
            inset 0 1px 0 rgba(255, 255, 255, 0.1),
            inset 0 -1px 0 rgba(255, 255, 255, 0.05),
            inset 0 0 20px 10px rgba(255, 255, 255, 0.02); /* Reduced glow opacity for readability */
            
        position: relative;
        overflow: hidden;
    }}

    .glass-card::before {{
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 1px;
        background: linear-gradient(
            90deg,
            transparent,
            rgba(255, 255, 255, 0.8),
            transparent
        );
        pointer-events: none;
    }}

    .glass-card::after {{
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 1px;
        height: 100%;
        background: linear-gradient(
            180deg,
            rgba(255, 255, 255, 0.8),
            transparent,
            rgba(255, 255, 255, 0.3)
        );
        pointer-events: none;
    }}

    /* --- EXISTING STYLES --- */
    .q-splitter__separator {{
        background-color: transparent !important;
        width: 0px !important;
    }}

    .masked-text {{
        font-size: 3rem;
        font-weight: 900;
        font-family: 'Inter', system-ui;
        line-height: 1;
        color: transparent;
        background-image: url('https://images.unsplash.com/photo-1693389107440-afe980ccbb8d?q=80&w=870&auto=format&fit=crop&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D'); 
        background-size: 200%; 
        background-position: 0 50%;
        background-clip: text;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: animate-background 7s infinite alternate linear;
    }}

    @keyframes animate-background {{
        0% {{ background-position: 0% 50%; }}
        100% {{ background-position: 100% 50%; }}
    }}

    .distinct-header thead tr th {{
        background-color: #2D3442 !important; 
        color: {colors.WHITE} !important;             
        font-weight: 800 !important;           
        letter-spacing: 0.05em;
        text-transform: uppercase;
        border-bottom: 2px solid {colors.GRAY} !important;
        text-align: center !important; 
        vertical-align: middle !important;
    }}
    
    .distinct-header thead th {{
        position: sticky;
        z-index: 1;
        top: 0;
    }}
    
    .force-full-table .q-table__container {{
        width: 100% !important;
        height: 100% !important;
        box-shadow: none !important;
        border-radius: 0px !important;
        background: transparent !important; 
    }}
    
    .force-full-table .q-table__middle {{
        height: 100% !important;
    }}
    
    .q-table tbody td {{
        border-bottom: 1px solid rgba(255,255,255,0.1) !important;
    }}

    .no-scroll {{
        overflow: hidden !important;
    }}

    .splash-fade {{
        opacity: 0 !important;
        pointer-events: none;
    }}
</style>
'''

ui.dark_mode().enable()
ui.query('.nicegui-content').classes('p-0')
ui.add_head_html(CUSTOM_CSS)

# ---------------------------------------------------------
# LAYOUT LOGIC
# ---------------------------------------------------------

def grid_container():
    return ui.element('div').classes('w-full h-full grid grid-cols-4 grid-rows-4 gap-4 p-2 box-border')

def smart_card(size: str, pos: float, center: bool = True, padding: bool = True):
    
    # 1. Apply the new CSS class 'glass-card'
    # Removed overflow-hidden and rounded-xl from Tailwind because they are now in the CSS class
    style = 'glass-card flex flex-col min-w-0 '
    
    # 2. Conditional Styling
    if center:
        style += 'items-center justify-center '
    
    if padding:
        style += 'p-4 ' 
    else:
        style += 'p-0 '

    # 3. Grid Positioning Logic
    grid_class = ""
    
    if size == 'large':
        grid_class += "col-span-4 row-span-2 "
        if pos <= 2:
            grid_class += "row-start-1 col-start-1"
        else:
            grid_class += "row-start-3 col-start-1"

    elif size == 'small':
        grid_class += "col-span-2 row-span-2 "
        match int(pos):
            case 1: grid_class += "row-start-1 col-start-1"
            case 2: grid_class += "row-start-1 col-start-3"
            case 3: grid_class += "row-start-3 col-start-1"
            case 4: grid_class += "row-start-3 col-start-3"

    elif size == 'tiny':
        grid_class += "col-span-1 row-span-1 "
        pos_str = str(pos)
        quadrant = int(pos_str.split('.')[0])
        try:
            sub_index = int(pos_str.split('.')[1])
        except IndexError:
            sub_index = 1 

        base_row = 1 if quadrant <= 2 else 3
        base_col = 1 if (quadrant % 2) != 0 else 3 

        offset_row = 0 if sub_index <= 2 else 1
        offset_col = 0 if (sub_index % 2) != 0 else 1

        final_row = base_row + offset_row
        final_col = base_col + offset_col
        
        grid_class += f"row-start-{final_row} col-start-{final_col}"

    return ui.card().classes(f'{style} {grid_class}').props('flat')

# ---------------------------------------------------------
# CONTENT PAGES
# ---------------------------------------------------------
@ui.refreshable
def show_sales_content():
    with grid_container():
        
        # 1. TOP HEMISPHERE (Graph)
        with smart_card('large', 1, center=False, padding=True):
             column_graph.create_column_graph(
                name='Sales',
                categories=backend.categories, 
                data=backend.bar_data,
                text_style=backend.TEXT_STYLE,
                axis_style=backend.AXIS_STYLE,
                split_style=backend.SPLIT_STYLE,
                animation_speed=backend.ANIMATION_SPEED
            )

        # 2. BOTTOM LEFT (Table)
        with smart_card('small', 3, center=False, padding=False):
            with ui.column().classes('w-full h-full p-0 gap-0 force-full-table'):
                table.create_table(backend.bar_cols, backend.bar_table_rows)

        # 3. BOTTOM RIGHT (Tiny Cards)
        with smart_card('tiny', 4.1):
            ui.label('Revenue').classes('text-xs opacity-60')
            ui.label('$40k').classes(f'text-xl font-bold text-[{colors.ACCENT}]')

        with smart_card('tiny', 4.2):
            ui.label('Profit').classes('text-xs opacity-60')
            ui.label('18%').classes('text-xl font-bold text-blue-400')

        with smart_card('tiny', 4.3):
             ui.icon('trending_up', size='2em').classes('text-green-500')
             ui.label('+5%').classes('text-xs font-bold')

        with smart_card('tiny', 4.4):
            ui.icon('shopping_cart', size='2em').classes('text-orange-500')
            ui.label('Orders').classes('text-xs font-bold')


@ui.refreshable
def show_traffic_content():
    with grid_container():

        # 1. TOP LEFT (Graph)
        with smart_card('small', 1, center=False):
            pie_graph.create_pie_graph(
                name='Traffic',
                data=backend.pie_data,
                text_style=backend.TEXT_STYLE,
                animation_speed=backend.ANIMATION_SPEED
            )

        # 2. TOP RIGHT (Tiny Stats)
        with smart_card('tiny', 2.1):
             ui.label('FB').classes('text-2xl font-black opacity-20')
        with smart_card('tiny', 2.2):
             ui.label('IG').classes('text-2xl font-black opacity-20')
        with smart_card('tiny', 2.3):
             ui.label('X').classes('text-2xl font-black opacity-20')
        with smart_card('tiny', 2.4):
             ui.label('YT').classes('text-2xl font-black opacity-20')

        # 3. BOTTOM LEFT
        with smart_card('small', 3, center=False, padding=False):
            with ui.column().classes('w-full h-full p-0 gap-0 force-full-table'):
                table.create_table(backend.pie_cols, backend.pie_data)

# ---------------------------------------------------------
# UI SCAFFOLD
# ---------------------------------------------------------
with ui.element('div').classes(f'fixed inset-0 z-[9999] flex items-center justify-center bg-[{colors.PRIMARY}] transition-opacity duration-[1200ms]') as splash:
    ui.label('NEE.sh').classes('masked-text text-9xl tracking-tighter')

def animate_launch():
    splash.classes('splash-fade') 
    ui.timer(1.5, splash.delete, once=True)

ui.timer(1.5, animate_launch, once=True)

menu_items = [
    {'name': 'Sales', 'icon': 'trending_up'},
    {'name': 'Traffic', 'icon': 'donut_large'}
]

# Main layout background
with ui.column().classes(f'w-full h-screen p-0 gap-0 bg-gradient-to-br from-[{colors.SECONDARY}] to-gray-900'):
    
    header.create_header()

    with ui.splitter(value=8).classes('w-full flex-grow') as splitter:
        with splitter.before:
            tabs, tabs_dict = sidebar.create_sidebar(menu_items)

        with splitter.after:
            with ui.tab_panels(tabs, value=tabs_dict['Sales']).props('vertical') \
                .classes('w-full h-full bg-transparent pl-2 pr-2 pb-2 pt-0') \
                .props(f'vertical active-class="text-[{colors.ACCENT}] bg-[{colors.SECONDARY}]/30" indicator-color="{colors.ACCENT}"'):
                
                with ui.tab_panel(tabs_dict['Sales']).classes('w-full h-full p-0'):                    
                    show_sales_content()

                with ui.tab_panel(tabs_dict['Traffic']).classes('w-full h-full p-0'):                    
                    show_traffic_content()

def on_tab_changed(e):
    if e.value == 'Sales':
        show_sales_content.refresh()
    elif e.value == 'Traffic':
        show_traffic_content.refresh()

tabs.on_value_change(on_tab_changed)

ui.run(title='NEE.sh', reload=True)