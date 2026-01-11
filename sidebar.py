# sidebar.py
from nicegui import ui
import colors

def create_sidebar(menu_items: list):
    tab_objects = {}

    with ui.tabs() \
            .props(f'vertical active-class="text-[{colors.ACCENT}] bg-[{colors.SECONDARY}]" indicator-color="{colors.ACCENT}"')\
            .classes(
            f'w-full h-full '
            f'bg-[{colors.SECONDARY}]/15 '   
            'backdrop-blur-md '              
            'border-x border-white/25 '      
            'text-white' 
        ) as tabs:
        
        for item in menu_items:
            t = ui.tab(item['name'], icon=item.get('icon')) \
                .classes('h-16 justify-center')
            
            tab_objects[item['name']] = t
        
    return tabs, tab_objects