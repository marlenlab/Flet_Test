import flet as ft
from datetime import datetime

def main(page: ft.Page):
    page.title = "Приветствие"

    hello_text = ft.Text(value="Введите имя")
    history_text = ft.Text()

    history = []

    def update_history():
        history_text.value = "\n".join(history)

    def on_click(e):
        name = name_input.value.strip()

        if name:
            now = datetime.now().strftime("%Y:%m:%d - %H:%M:%S")

            message = f"{now} - Привет, {name}!"

            history.append(message)

            history[:] = history[-5:]

            hello_text.value = f"Привет, {name}!"

            update_history()

            name_input.value = ""

        else:
            hello_text.value = "Введите имя!"

        page.update()


    def show_morning(e):
        result = []

        for item in history:
            time_part = item.split(" - ")[1]
            hour = int(time_part.split(":")[0])

            if hour < 12:
                result.append(item)

        history_text.value = "\n".join(result)
        page.update()

    def show_evening(e):
        result = []

        for item in history:
            time_part = item.split(" - ")[1]
            hour = int(time_part.split(":")[0])

            if hour >= 12:
                result.append(item)

        history_text.value = "\n".join(result)
        page.update()

    name_input = ft.TextField(label="Имя", on_submit=on_click)

    page.add(
        name_input,
        ft.ElevatedButton("Отправить", on_click=on_click),

        ft.Row([
            ft.ElevatedButton("Утро", on_click=show_morning),
            ft.ElevatedButton("Вечер", on_click=show_evening),
        ]),

        hello_text,
        ft.Text("История:"),
        history_text
        )


ft.app(target=main)