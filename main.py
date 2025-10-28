import flet as ft

def main(page: ft.Page):
    page.title = "My Notepad"
    page.scroll = "adaptive"
    page.theme_mode = "light"

    # Title
    title = ft.Text("📝 My Notepad", size=30, weight=ft.FontWeight.BOLD)

    # Text area for notes
    text_area = ft.TextField(
        label="Write your notes here...",
        multiline=True,
        expand=True,
        min_lines=20,
    )

    # Save button (for now, just shows a message)
    def save_note(e):
        page.snack_bar = ft.SnackBar(ft.Text("Note saved! (not really yet 😄)"))
        page.snack_bar.open = True
        page.update()

    save_button = ft.FloatingActionButton(
        icon=ft.Icons.SAVE, on_click=save_note, tooltip="Save Note"
    )

    # Layout
    page.add(
        ft.Column(
            [title, text_area, save_button],
            spacing=20,
            horizontal_alignment=ft.CrossAxisAlignment.START,
            expand=True,
        )
    )

# Run app
ft.app(target=main)
