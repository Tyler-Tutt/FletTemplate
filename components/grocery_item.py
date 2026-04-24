import flet as ft

def GroceryItem(item_id, name, is_completed, on_delete_callback):
    """Creates a single row containing a checkbox and a delete button."""
    
    # 1. Create the UI elements
    checkbox = ft.Checkbox(label=name, value=bool(is_completed))
    delete_btn = ft.IconButton(icon=ft.Icons.DELETE_OUTLINE, icon_color=ft.Colors.RED_400)
    
    # 2. Group them in a Row
    row = ft.Row(
        controls=[checkbox, delete_btn],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN
    )
    
    # 3. Define what happens when the delete button is clicked
    def delete_clicked(e):
        # We call the function passed from the main view, giving it the row to remove and the ID to delete
        on_delete_callback(row, item_id)
        
    # Attach the click event to the button
    delete_btn.on_click = delete_clicked
    
    return row