import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent))

import flet as ft
from views.login_view import LoginView
from views.register_view import RegisterView
from config.settings import APP_NAME

class FurniStyleApp:
    def __init__(self, page: ft.Page):
        self.page = page
        self.current_user = None

        #Configuracion de la pagina
        self.page.title = APP_NAME
        self.page.window_width = 1200
        self.page.window_height = 700
        self.page.window_min_width = 800
        self.page.window_min_height = 600
        self.page.padding = 0
        self.page.theme_mode = ft.ThemeMode.LIGHT

        #Mostrar la vista de login al iniciar la aplicación
        self.show_login()

    def show_login(self):
        """Muestra la vista de login"""
        self.page.clean()
        login_view = LoginView(self.page, self.on_login_success)
        self.page.add(login_view.build())
        self.page.update()

    def show_register(self):
        """Muestra la vista de registro"""
        self.page.clean()
        register_view = RegisterView(self.page, self.on_register_success)
        self.page.add(register_view.build())
        self.page.update()

    def on_login_success(self, usuario, show_register=False):
        """Callback cuando el login es exitoso"""
        if show_register:
            self.show_register()
        elif usuario:
            self.current_user = usuario
            self.show_dashboard()

    def on_register_success(self, usuario, go_to_login=False):
        """Callback cuando el registro es exitoso"""
        if go_to_login:
            self.show_login()

    def show_dashboard(self):
        """Muestra el dashboard principal (placeholder por ahora)"""
        self.page.clean()

        # Placeholder - esto se desarrollar despues
        self.page.add(
            ft.Container(
                content=ft.Column(
                    [
                        ft.Text(
                            f"¡Bienvenido, {self.current_user['nombre_completo'] or self.current_user['username']}!",
                            size=32,
                            weight=ft.FontWeight.BOLD
                        ),
                        ft.Text(
                            f"Rol: {self.current_user['rol']}",
                            size=18,
                            color=ft.Colors.GREY_700
                        ),
                        ft.Container(height=20),
                        ft.Text(
                            "Dashboard en desarrollo...",
                            size=16,
                            color=ft.Colors.BLUE
                        ),
                        ft.Container(height=20),
                        ft.ElevatedButton(
                            "Cerrar Sesion",
                            on_click=lambda _: self.logout(),
                            icon=ft.Icons.LOGOUT
                        )
                    ],
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    alignment=ft.MainAxisAlignment.CENTER
                ),
                padding=40,
                alignment=ft.Alignment.CENTER,
                expand=True
            )
        )
        self.page.update()

    def logout(self):
        """Cierra la sesión y vuelve al login"""
        self.current_user = None
        self.show_login()

def main(page: ft.Page):
    print("✓ Función main() ejecutada")
    app = FurniStyleApp(page)

if __name__ == "__main__":
    print("=" * 50)
    print("INICIANDO FURNISTYLE")
    print("=" * 50)
    try:
        ft.run(main)
    except Exception as e:
        print(f"✗ Error al ejecutar la app: {e}")
        import traceback
        traceback.print_exc()
    print("=" * 50)
    print("APLICACIÓN CERRADA")
    print("=" * 50)