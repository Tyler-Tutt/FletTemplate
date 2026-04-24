import flet as ft
import database
from components.header import AppHeader
from components.grocery_item import GroceryItem

def home_view(page: ft.Page):
    
    # --- UI Elements ---
    new_item_field = ft.TextField(hint_text="Add new grocery item...", expand=True)
    items_list = ft.Column() # This column will hold all our grocery rows

    # --- Logic ---
    def load_items():
        """Reads the database and builds the UI list."""
        items_list.controls.clear()
        db_items = database.get_items()
        
        # db_items looks like: [(1, 'Apples', 0), (2, 'Milk', 0)]
        for item in db_items:
            item_id = item[0]
            name = item[1]
            is_completed = item[2]
            
            # Create a Lego brick for each item and add it to the column
            row_ui = GroceryItem(item_id, name, is_completed, delete_item_logic)
            items_list.controls.append(row_ui)
            
        page.update()

    def add_clicked(e):
        """Saves a new item to the DB and refreshes the list."""
        if new_item_field.value != "":
            database.add_item(new_item_field.value)
            new_item_field.value = "" # Clear the input box
            load_items() # Refresh the list to show the new item
            
    def delete_item_logic(row_ui, item_id):
        """Deletes item from DB and removes it from the screen."""
        database.delete_item(item_id)
        items_list.controls.remove(row_ui)
        page.update()

    # --- Setup ---
    add_button = ft.ElevatedButton("Add", on_click=add_clicked, bgcolor=ft.Colors.BLUE_700, color=ft.Colors.WHITE)
    input_row = ft.Row([new_item_field, add_button])

    # Load data for the first time when the view is generated
    load_items()

    # --- Return the complete layout ---
    # A View is just a list of controls stacked on top of each other
    return ft.Column([
        AppHeader(),
        input_row,
        items_list
    ])