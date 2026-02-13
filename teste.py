import flet as ft

def main(page: ft.Page):
    page.title = "Olá Mundo!"
    # page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    # page.vertical_alignment = ft.MainAxisAlignment.CENTER
    # page.scroll = ft.ScrollMode.ADAPTIVE

    page.add(
        ft.Text("Olá Mundo!")
    )

ft.run(main)