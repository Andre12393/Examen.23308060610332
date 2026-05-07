import flet as ft
from datetime import datetime


def RegistroView(page: ft.Page, auth_controller):

    def ver_contra(e):
        contra.password = not contra.password
        contra.update()

    def mostrar_error(msg):
        sb = ft.SnackBar(ft.Text(msg), open=True)
        page.overlay.append(sb)
        page.update()

    nombre   = ft.TextField(label="Nombre", border_radius=6, filled=True)
    telefono = ft.TextField(label="Teléfono", border_radius=6, filled=True)
    correo   = ft.TextField(label="Correo", border_radius=6, filled=True)
    contra   = ft.TextField(
        label="Contraseña",
        password=True,
        border_radius=6,
        filled=True,
        suffix=ft.IconButton(icon=ft.Icons.VISIBILITY_OUTLINED, on_click=ver_contra),
    )

    def registra(e):
        if not nombre.value or not correo.value or not contra.value:
            mostrar_error("Completa los campos obligatorios")
            return
        fecha = datetime.now().strftime("%Y-%m-%d")
        user, msg = auth_controller.registrar_Usuario(
            nombre.value, "", correo.value, contra.value, telefono.value, fecha
        )
        if user:
            page.go("/")
        else:
            mostrar_error(msg)

    return ft.View(
        route="/registro",
        bgcolor=ft.Colors.WHITE,
        vertical_alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Container(
                width=360,
                padding=30,
                content=ft.Column(
                    tight=True,
                    spacing=12,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Text("Crear cuenta", size=20, weight="bold"),
                        ft.Divider(height=4, color=ft.Colors.TRANSPARENT),
                        nombre,
                        telefono,
                        correo,
                        contra,
                        ft.ElevatedButton("Registrarse", width=300, on_click=registra),
                        ft.TextButton("Ya tengo cuenta", on_click=lambda _: page.go("/")),
                    ],
                ),
            )
        ],
    )
