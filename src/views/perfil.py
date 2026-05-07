import flet as ft

def PerfilView(page, auth_controller):
    u = getattr(page, "user_data", None) or {}

    def fila(label, value, icon=None):
        return ft.Container(
            padding=12,
            border=ft.border.all(1, ft.Colors.GREY_200),
            border_radius=8,
            content=ft.Row(
                spacing=10,
                controls=[
                    ft.Icon(icon or ft.Icons.INFO_OUTLINE, size=18, color=ft.Colors.BLUE_400),
                    ft.Column(
                        spacing=2,
                        controls=[
                            ft.Text(label, size=11, color=ft.Colors.GREY_500),
                            ft.Text(str(value) if value else "—", size=14),
                        ],
                    ),
                ],
            ),
        )

    return ft.View(
        route="/perfil",
        bgcolor=ft.Colors.GREY_100,
        controls=[
            ft.AppBar(
                title=ft.Text("Mi perfil"),
                bgcolor=ft.Colors.WHITE,
                elevation=2,
                actions=[
                    ft.IconButton(ft.Icons.CHECKLIST_OUTLINED, on_click=lambda _: page.go("/dashboard")),
                    ft.IconButton(ft.Icons.LOGOUT, icon_color=ft.Colors.RED_400, on_click=lambda _: page.go("/")),
                ],
            ),
            ft.Container(
                expand=True,
                padding=20,
                content=ft.Column(
                    spacing=20,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.CircleAvatar(
                            content=ft.Icon(ft.Icons.PERSON, size=40, color=ft.Colors.WHITE),
                            bgcolor=ft.Colors.BLUE_400,
                            radius=40,
                        ),
                        ft.Text(u.get("nombre", "Usuario"), size=22, weight="bold", color=ft.Colors.BLUE_700),
                        ft.Text(u.get("email", ""), size=13, color=ft.Colors.GREY_600),
                        ft.Divider(color=ft.Colors.GREY_300),
                        ft.GridView(
                            expand=False,
                            max_extent=250,
                            run_spacing=10,
                            spacing=10,
                            controls=[
                                fila("Apellido", u.get("apellido"), ft.Icons.BADGE_OUTLINE),
                                fila("Teléfono", u.get("telefono"), ft.Icons.PHONE_OUTLINED),
                                fila("Fecha de registro", u.get("fecha_registro"), ft.Icons.CALENDAR_MONTH_OUTLINED),
                                fila("Último ingreso", u.get("ultimo_ingreso"), ft.Icons.ACCESS_TIME),
                            ],
                        ),
                        ft.Divider(color=ft.Colors.GREY_300),
                        ft.ElevatedButton(
                            "Editar perfil",
                            icon=ft.Icons.EDIT_OUTLINED,
                            bgcolor=ft.Colors.BLUE_600,
                            color=ft.Colors.WHITE,
                            style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=8)),
                            on_click=lambda _: page.go("/editar_perfil"),
                        ),
                    ],
                ),
            ),
        ],
    )
