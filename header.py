from nicegui import ui
import colors

def create_header():
    ui.add_head_html('''
        <style>
            @keyframes icon-pop-in {
                0% { opacity: 0; transform: scale(0.5) translateY(10px); }
                70% { transform: scale(1.1); }
                100% { opacity: 1; transform: scale(1) translateY(0); }
            }
            .header-icon-anim {
                opacity: 0; /* Ensures hidden before animation starts */
                /* 'both' ensures it stays hidden during delay AND stays visible after */
                animation: icon-pop-in 1s cubic-bezier(0.175, 0.885, 0.32, 1.275) both; 
            }
        </style>
    ''')

    with ui.row().classes(f'w-full items-center p-2 pl-6 bg-[#4c566a]/65 relative').classes(
            'backdrop-blur-md border-b border-white/25 text-white rounded-tr-lg rounded-br-sm shadow-lg'):
        
        with ui.row().classes('items-baseline gap-2 pl-2'):
            ui.html('<div class="masked-text">NEE.sh</div>')
            ui.label('Pipeline Analytics').classes('text-md text-white-300 font-mono tracking-widest uppercase mb-1')

        # --- CENTER ICONS ---
        with ui.row().classes('absolute left-1/2 top-1/2 -translate-x-1/2 -translate-y-1/2 gap-3'):
            
            icon_data = [
                ('sunny', colors.SOLAR_YELLOW),
                ('battery_charging_full', colors.BATTERY_CYAN),
                ('air', colors.WIND_PURPLE),
                ('cell_tower', colors.SUBSTATION_GRAY),
                ('cable', colors.TLINE_PINK),
            ]

            base_delay = 1500  

            for index, (icon_name, color_hex) in enumerate(icon_data):
        
                delay = base_delay + (index * 100) 

                ui.icon(icon_name, size='md', color=color_hex) \
                    .classes('header-icon-anim') \
                    .style(f'animation-delay: {delay}ms') 

        ui.space()