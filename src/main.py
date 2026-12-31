import flet as ft
def calculator(user_1, user_2, choice):
    if choice == "+":
        return user_1 + user_2
    elif choice == "-":
        return user_1 - user_2
    elif choice == "*":
        return user_1 * user_2
    elif choice == "/":
        if user_2 == 0:
            return "CANNOT DIVIDE BY 0!"         
        return user_1 / user_2
    else:
        return "INVALID CHOICE"
def main(page: ft.Page):
    page.title = "My Calculator"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = "#0F172A"
    page.window.width = 360
    page.window.height = 480
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    title = ft.Text("Smart Calculator", size=30, weight=ft.FontWeight.BOLD, color="cyan")
    box1 = ft.TextField(label="First Number", width=280, border_color="cyan", focused_border_color="amber", border_radius=12, text_size=18)
    box2 = ft.TextField(label="Second Number", width=280, border_color="cyan", focused_border_color="amber", border_radius=12, text_size=18)
    box3 = ft.TextField(label="Sign (+, -, *, /)", width=280, border_color="cyan", focused_border_color="amber", border_radius=12, text_size=18)
    result_text = ft.Text(value="Answer:", size=28, weight=ft.FontWeight.BOLD, color="lightgreen")
    def run_app(e):
        try:
            n1 = float(box1.value)
            n2 = float(box2.value)
            sign = box3.value.strip()
            ans = calculator(n1, n2, sign)
            result_text.value = f"🎉 Answer: {ans} 🎈"
        except ValueError:
            result_text.value = "Enter valid numbers!"
        page.update()
    btn = ft.Button(
        content="Calculate",
        on_click=run_app,
        bgcolor="cyan",
        color="black",
        width=280,
        height=70,
        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=12))
    )
    page.add(title, box1, box2, box3, btn, result_text)
ft.run(main)
