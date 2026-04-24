import flet as ft
import database
from views.home_view import home_view

def main(page: ft.Page):
    # 1. Window Configuration
    page.title = "Our Shared Groceries"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.window_width = 400  # Give it a smartphone-like width on desktop
    page.window_height = 800
    page.padding = 20

    # 2. Ensure Database Exists
    database.create_tables()

    # 3. Add the home view to our page
    page.add(home_view(page))

if __name__ == "__main__":
    # To run as a standard desktop app, use:
    # ft.app(target=main)
    
    # To run as a web app (which allows you to test on your phone over Wi-Fi), use:
    ft.app(target=main, view=ft.AppView.WEB_BROWSER, port=8000)