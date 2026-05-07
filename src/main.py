import flet as ft
import traceback
from controllers.auth import AuthController
from controllers.tareas import TareaController
from views.login import LoginView
from views.dashboard import DashboardView
from views.registro import RegistroView
from views.perfil import PerfilView

def start(page: ft.Page):
    page.title = "Gestor de Tareas"
    page.window_width = 450
    page.window_height = 700
    page.window_resizable = False
    page.window_maximized = False
    page.theme_mode = ft.ThemeMode.SYSTEM  
    page.bgcolor = ft.Colors.BLUE_50

    
    screen_width = 1920
    screen_height = 1080
    page.window_left = (screen_width - page.window_width) // 2
    page.window_top = (screen_height - page.window_height) // 2

    auth_ctrl = AuthController()
    task_ctrl = TareaController()

    def mostrar_error(msg):
        sb = ft.SnackBar(ft.Text(msg, color=ft.Colors.WHITE), bgcolor=ft.Colors.RED_400, open=True)
        page.overlay.append(sb)
        page.update()

    def route_change(e):
        try:
            page.views.clear()
            if page.route == "/":
                page.views.append(LoginView(page, auth_ctrl))
            elif page.route == "/dashboard":
                page.views.append(DashboardView(page, task_ctrl))
            elif page.route == "/registro":
                page.views.append(RegistroView(page, auth_ctrl))
            elif page.route == "/perfil":
                page.views.append(PerfilView(page, auth_ctrl))
            else:
                # Vista de error para rutas desconocidas
                page.views.append(
                    ft.View(
                        route=page.route,
                        bgcolor=ft.Colors.WHITE,
                        controls=[
                            ft.AppBar(title=ft.Text("Error"), bgcolor=ft.Colors.RED_100),
                            ft.Container(
                                padding=20,
                                content=ft.Column(
                                    spacing=10,
                                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                    controls=[
                                        ft.Text("Ruta no encontrada", size=20, weight="bold", color=ft.Colors.RED_400),
                                        ft.Text(f"La ruta '{page.route}' no existe.", size=14, color=ft.Colors.GREY_600),
                                        ft.ElevatedButton("Volver al inicio", on_click=lambda _: page.go("/")),
                                    ],
                                ),
                            ),
                        ],
                    )
                )
            page.update()
        except Exception:
            traceback.print_exc()
            mostrar_error("Ocurrió un error inesperado")

    def view_pop(e):
        if len(page.views) > 1:
            page.views.pop()
            page.update()
            page.go(page.views[-1].route)

    def on_error(e):
        traceback.print_exc()
        mostrar_error("Error en la aplicación")

    page.on_route_change = route_change
    page.on_view_pop = view_pop
    page.on_error = on_error

    # Inicializar en login
    if page.route == "/":
        route_change(None)
    else:
        page.go("/")


def main():
    ft.app(target=start)


if __name__ == "__main__":
    main()
