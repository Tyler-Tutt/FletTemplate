import flet as ft

def AppHeader():
    """Returns a styled Container to act as the top banner of the app."""
    return ft.Container(
        content=ft.Text("Shared Grocery List", size=24, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
        padding=15,
        bgcolor=ft.Colors.BLUE_700,
        border_radius=5,
        #alignment=ft.alignment.center,
        #margin=ft.margin.bottom(20)
    )