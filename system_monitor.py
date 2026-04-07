import flet as ft
import random


def main(page: ft.Page):
    page.title = "System Monitor"
    page.bgcolor = "#274c77"
    page.padding = 20

    temp_text = ft.Text("--°C", size=36, color="white")
    status_text = ft.Text("Väntar...", size=16, color="white")
    cpu_text = ft.Text("CPU: 0%", color="white")
    ram_text = ft.Text("RAM: 0%", color="white")
    fan_text = ft.Text("Fan: 0 RPM", color="white")

    def get_temp_status(temp):
        if temp < 40:
            return "Systemet är svalt och stabilt."
        elif temp < 60:
            return "Normal temperatur."
        else:
            return "Hög temperatur."

    def update_data(e):
        temp = random.randint(25, 75)
        cpu = random.randint(10, 95)
        ram = random.randint(20, 90)
        fan = random.randint(800, 2400)

        temp_text.value = str(temp) + "°C"
        cpu_text.value = "CPU: " + str(cpu) + "%"
        ram_text.value = "RAM: " + str(ram) + "%"
        fan_text.value = "Fan: " + str(fan) + " RPM"

        status_text.value = get_temp_status(temp)

        page.update()

    card = ft.Container(
        width=320,
        bgcolor="#6ea0d8",
        padding=20,
        border_radius=20,
        content=ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=20,
            controls=[
                ft.Text("System Monitor", size=24, color="white"),
                temp_text,
                status_text,
                ft.Button("Uppdatera", on_click=update_data),
                ft.Container(
                    bgcolor="#5c8fc9",
                    padding=15,
                    border_radius=12,
                    content=ft.Column(
                        spacing=10,
                        controls=[
                            ft.Text("Snabb statistik", size=18, color="white"),
                            cpu_text,
                            ram_text,
                            fan_text,
                        ],
                    ),
                ),
            ],
        ),
    )

    page.add(
        ft.Row(
            alignment=ft.MainAxisAlignment.CENTER,
            controls=[card],
        )
    )


ft.run(main)