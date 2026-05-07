import flet as ft

def DashboardView(page, tarea_controller):
    user = getattr(page, "user_data", None)
    lista = ft.Column(scroll=ft.ScrollMode.ALWAYS, expand=True, spacing=6)

    def mostrar_snackbar(msg, color=ft.Colors.GREY_800):
        sb = ft.SnackBar(ft.Text(msg, color=ft.Colors.WHITE), bgcolor=color, open=True)
        page.overlay.append(sb)
        page.update()

    def confirmar_eliminar(id_tarea):
        def aceptar(e):
            page.dialog.open = False
            page.update()
            eliminar(id_tarea)

        def cancelar(e):
            page.dialog.open = False
            page.update()

        page.dialog = ft.AlertDialog(
            title=ft.Text("Confirmar eliminación"),
            content=ft.Text("¿Seguro que deseas eliminar esta tarea?"),
            actions=[
                ft.TextButton("Cancelar", on_click=cancelar),
                ft.TextButton("Eliminar", on_click=aceptar),
            ],
        )
        page.dialog.open = True
        page.update()

    def eliminar(id_tarea):
        ok, msg = tarea_controller.eliminar_tarea(id_tarea)
        if ok:
            mostrar_snackbar("Tarea eliminada", ft.Colors.RED_400)
            refresh()
        else:
            mostrar_snackbar(msg, ft.Colors.RED_400)

    def refresh():
        if not (user and "id_usuario" in user):
            return
        lista.controls.clear()
        for t in tarea_controller.obtener_lista(user["id_usuario"]):
            lista.controls.append(
                ft.Container(
                    padding=12,
                    border=ft.border.all(1, ft.Colors.GREY_300),
                    border_radius=8,
                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Column(
                                spacing=3,
                                expand=True,
                                controls=[
                                    ft.Text(t["titulo"], weight="bold", size=14),
                                    ft.Text(t.get("descripcion", ""), size=12, color=ft.Colors.GREY_600),
                                    ft.Text(
                                        f"{t.get('prioridad','').capitalize()}  •  {t.get('estado','')}  •  {t.get('clasificacion','')}",
                                        size=11,
                                        color=ft.Colors.GREY_500,
                                    ),
                                ],
                            ),
                            ft.IconButton(
                                icon=ft.Icons.DELETE_OUTLINE,
                                icon_color=ft.Colors.RED_300,
                                on_click=lambda e, id=t["id_tarea"]: confirmar_eliminar(id),
                            ),
                        ],
                    ),
                )
            )
        page.update()

    refresh()

    titulo      = ft.TextField(label="Título", expand=True, border_radius=6, filled=True)
    descripcion = ft.TextField(label="Descripción", expand=True, border_radius=6, filled=True)
    prioridad   = ft.Dropdown(label="Prioridad", width=110, border_radius=6,
                               options=[ft.dropdown.Option("alta"), ft.dropdown.Option("media"), ft.dropdown.Option("baja")],
                               value="media")
    categoria   = ft.Dropdown(label="Categoría", width=120, border_radius=6,
                               options=[ft.dropdown.Option("Escuela"), ft.dropdown.Option("Trabajo"), ft.dropdown.Option("Cotidiano")],
                               value="Escuela")
    estado      = ft.Dropdown(label="Estado", width=120, border_radius=6,
                               options=[ft.dropdown.Option("Pendiente"), ft.dropdown.Option("Terminada")],
                               value="Pendiente")

    def agregar(e):
        if not (user and titulo.value.strip()):
            mostrar_snackbar("El título es obligatorio", ft.Colors.RED_400)
            return
        tarea_controller.guardar_nueva(
            user["id_usuario"], titulo.value, descripcion.value,
            prioridad.value, categoria.value, estado.value,
        )
        mostrar_snackbar("Tarea agregada correctamente", ft.Colors.GREEN_400)
        titulo.value = descripcion.value = ""
        prioridad.value = "media"
        categoria.value = "Escuela"
        estado.value = "Pendiente"
        refresh()

    return ft.View(
        route="/dashboard",
        bgcolor=ft.Colors.WHITE,
        controls=[
            ft.AppBar(
                title=ft.Text(f"Hola, {user['nombre'] if user else 'Usuario'}"),
                bgcolor=ft.Colors.WHITE,
                elevation=1,
                actions=[
                    ft.IconButton(ft.Icons.PERSON_OUTLINE, on_click=lambda _: page.go("/perfil")),
                    ft.IconButton(ft.Icons.LOGOUT, icon_color=ft.Colors.RED_300, on_click=lambda _: page.go("/")),
                ],
            ),
            ft.Container(
                padding=16,
                expand=True,
                content=ft.Column(
                    expand=True,
                    spacing=10,
                    controls=[
                        ft.Text("Nueva tarea", size=13, color=ft.Colors.GREY_600),
                        ft.Row([titulo, descripcion], spacing=8),
                        ft.Row([prioridad, categoria, estado,
                                ft.IconButton(ft.Icons.ADD, on_click=agregar)], spacing=8),
                        ft.Divider(color=ft.Colors.GREY_200),
                        ft.Text("Tareas", size=15, weight="bold"),
                        lista,
                    ],
                ),
            ),
        ],
    )
