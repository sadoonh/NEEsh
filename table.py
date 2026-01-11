# table.py
from nicegui import ui
import colors

def create_table(columns, rows):
    ui.table(columns=columns, rows=rows) \
        .classes(f'w-full bg-[{colors.SECONDARY}] text-slate-200 distinct-header shadow-[0_0_15px_rgba(255,255,255,0.10)] rounded-lg') \
        .props('bordered density="comfortable" separator="cell"')