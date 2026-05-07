import flet as ft

def LoginView(page: ft.Page, auth_controller):

    def ver_contra(e):
        contra.password = not contra.password
        contra.update()

    def mostrar_error(msg):
        sb = ft.SnackBar(ft.Text(msg), open=True)
        page.overlay.append(sb)
        page.update()

    correo = ft.TextField(
        label="Correo electronico",
        border_radius=8,
        filled=True,
        prefix_icon=ft.Icons.EMAIL_OUTLINED,
    )
    contra = ft.TextField(
        label="Contraseña para ingrsar",
        password=True,
        border_radius=8,
        filled=True,
        prefix_icon=ft.Icons.LOCK_OUTLINE,
        suffix=ft.IconButton(icon=ft.Icons.VISIBILITY_OUTLINED, on_click=ver_contra),
    )

    def login_click(e):
        if not correo.value or not contra.value:
            mostrar_error("Completa todos los campos")
            return
        user, msg = auth_controller.login(correo.value, contra.value)
        if user:
            page.user_data = user
            page.go("/dashboard")
        else:
            mostrar_error(msg)

    return ft.View(
        route="/",
        bgcolor=ft.Colors.BLACK,
        vertical_alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Container(
                width=360,
                padding=30,
                border_radius=12,
                bgcolor=ft.Colors.BLACK,
                shadow=ft.BoxShadow(blur_radius=12, color=ft.Colors.GREY_400),
                content=ft.Column(
                    tight=True,
                    spacing=16,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Text("Gestor de Tareas", size=22, weight="bold", color=ft.Colors.BLUE_700),
                        ft.Text("Inicia sesión para continuar", size=14, color=ft.Colors.GREY_600),
                        ft.Divider(height=8, color=ft.Colors.TRANSPARENT),
                        correo,
                        contra,
                        ft.ElevatedButton(
                            "Entrar",
                            width=300,
                            bgcolor=ft.Colors.RED_600,
                            color=ft.Colors.WHITE,
                            style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8)),
                            on_click=login_click,
                        ),
                        ft.TextButton(
                            "¿Sin cuenta? Regístrate aquí",
                            on_click=lambda _: page.go("/registro"),
                        ),
                    ],
                ),
            )
        ],
    )
