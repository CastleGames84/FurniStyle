# -*- coding: utf-8 -*-
 
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))
 
import flet as ft
from pathlib import Path
from .Dash import login_user
 
# 🔥 CONEXIÓN CON HOME (dash.py)

 
# ─────────────────────────────────────────────
# RUTAS DE IMÁGENES
# ─────────────────────────────────────────────
BASE_DIR = Path(__file__).parent.parent
 
LOGIN  = BASE_DIR / "assets" / "images" / "LG.png"
LOGO   = BASE_DIR / "assets" / "images" / "FS!.png"
 
 
# ─────────────────────────────────────────────
# ANIMATED CHECKBOX  (igual que en register)
# ─────────────────────────────────────────────
def build_animated_checkbox(state: dict, on_change=None):
 
    checkmark = ft.Container(
        width=26,
        height=26,
        bgcolor="#2dc38c",
        border_radius=8,
 
        content=ft.Icon(
            ft.Icons.CHECK,
            color="white",
            size=14,
        ),
 
        offset=ft.Offset(0, -1.5),
 
        animate_offset=ft.Animation(
            350,
            ft.AnimationCurve.EASE_IN_OUT,
        ),
    )
 
    wrapper = ft.Container(
        width=26,
        height=26,
        border_radius=8,
 
        border=ft.Border(
            left=ft.BorderSide(3, "#beddd0"),
            right=ft.BorderSide(3, "#beddd0"),
            top=ft.BorderSide(3, "#beddd0"),
            bottom=ft.BorderSide(3, "#beddd0"),
        ),
 
        clip_behavior=ft.ClipBehavior.HARD_EDGE,
        content=checkmark,
    )
 
    def toggle(e):
        state["checked"] = not state["checked"]
 
        if state["checked"]:
            checkmark.offset = ft.Offset(0, 0)
        else:
            checkmark.offset = ft.Offset(0, -1.5)
 
        checkmark.update()
 
        if on_change:
            on_change(state["checked"])
 
    wrapper.on_click = toggle
 
    return wrapper
 
 
# ─────────────────────────────────────────────
# LOGIN VIEW
# ─────────────────────────────────────────────
class LoginView:
 
    def __init__(self, page: ft.Page, on_login_success=None):
 
        self.page = page
        self.on_login_success = on_login_success
 
        self.remember_state = {"checked": False}
 
        # INPUT STYLE  (idéntico al register)
        field_style = dict(
            height=52,
            border_radius=12,
            border_color="#e7e7e7",
            focused_border_color="#c8914a",
            text_size=14,
 
            content_padding=ft.Padding(
                left=14,
                right=14,
                top=10,
                bottom=10,
            ),
        )
 
        # INPUTS
        self.email = ft.TextField(
            hint_text="Email",
            prefix_icon=ft.Icons.EMAIL,
            expand=True,
            **field_style,
        )
 
        self.password = ft.TextField(
            hint_text="Password",
            prefix_icon=ft.Icons.LOCK,
            password=True,
            can_reveal_password=True,
            expand=True,
            **field_style,
        )
 
        # ANIMATED CHECKBOX  "Remember me"
        self.remember_widget = build_animated_checkbox(self.remember_state)
 
        # MESSAGE
        self.message = ft.Text(
            "",
            size=12,
            visible=False,
            text_align=ft.TextAlign.CENTER,
        )
 
        # HOVER EFFECT  (idéntico al register)
        self.hover_layer = ft.Container(
            width=0,
            bgcolor="#c8914a",
 
            animate=ft.Animation(
                350,
                ft.AnimationCurve.EASE_IN_OUT,
            ),
        )
 
        self.button_text = ft.Text(
            "SIGN IN",
            color="white",
            size=15,
            weight=ft.FontWeight.BOLD,
        )
 
        # BUTTON  (idéntico al register)
        self.login_btn = ft.Container(
            height=58,
            border_radius=14,
            bgcolor="#111111",
 
            shadow=ft.BoxShadow(
                spread_radius=0,
                blur_radius=20,
                color="#00000030",
                offset=ft.Offset(0, 6),
            ),
 
            clip_behavior=ft.ClipBehavior.HARD_EDGE,
            ink=True,
 
            on_hover=self._on_button_hover,
            on_click=self._handle_login,
 
            content=ft.Stack(
                expand=True,
                controls=[
                    self.hover_layer,
                    ft.Container(
                        expand=True,
                        alignment=ft.Alignment(0, 0),
                        content=self.button_text,
                    ),
                ],
            ),
        )
 
        # SOCIAL BUTTONS  (outline estilo register card)
        def _social_btn(icon, label, msg):
            return ft.Container(
                height=46,
                border_radius=12,
                border=ft.Border(
                        left=ft.BorderSide(1.5, "#e7e7e7"),
                        right=ft.BorderSide(1.5, "#e7e7e7"),
                        top=ft.BorderSide(1.5, "#e7e7e7"),
                        bottom=ft.BorderSide(1.5, "#e7e7e7"),
                    ),
                ink=True,
                expand=True,
                on_click=lambda _: self._show_msg(msg, error=True),
                content=ft.Row(
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=8,
                    controls=[
                        ft.Icon(icon, size=18, color="#444"),
                        ft.Text(label, size=13, color="#444"),
                    ],
                ),
            )
 
        self.google_btn = _social_btn(
            ft.Icons.G_MOBILEDATA, "Google",
            "Login con Google no disponible",
        )
        self.apple_btn = _social_btn(
            ft.Icons.APPLE, "Apple",
            "Login con Apple no disponible",
        )
        self.github_btn = _social_btn(
            ft.Icons.CODE, "GitHub",
            "Login con GitHub no disponible",
        )
 
    # ─────────────────────────────────────────
 
    def _on_button_hover(self, e):
 
        if e.data == "true":
            self.hover_layer.width = 1200
            self.button_text.color = "#111111"
        else:
            self.hover_layer.width = 0
            self.button_text.color = "white"
 
        self.page.update()
 
    # ─────────────────────────────────────────
 
    def _handle_login(self, e):
 
        em = self.email.value or ""
        pw = self.password.value or ""
 
        if not em or not pw:
            self._show_msg("Please fill in all required fields.", error=True)
            return
 
        # ── Conexión real con Dash.py ──
        resultado = login_user(em, pw)
 
        if resultado["success"]:
            self._show_msg("Login successful!", error=False)
            if self.on_login_success:
                self.on_login_success(resultado["usuario"])
        else:
            self._show_msg(resultado["message"], error=True)
 
    # ─────────────────────────────────────────
 
    def _show_msg(self, text: str, error=True):
 
        self.message.value = text
        self.message.color = "red" if error else "green"
        self.message.visible = True
        self.page.update()
 
    # ─────────────────────────────────────────
 
    def build(self):
 
        # IMAGEN PRINCIPAL  (igual que register)
        background_image = ft.Image(
            src=str(LOGIN),
            expand=True,
            fit="cover",
        )
 
        left_panel = ft.Container(
            expand=1,
            border_radius=12,
            clip_behavior=ft.ClipBehavior.HARD_EDGE,
            content=background_image,
        )
 
        # PANEL DERECHO
        right_panel = ft.Container(
            expand=1,
            bgcolor="white",
            padding=35,
 
            content=ft.Column(
                expand=True,
                spacing=0,
                scroll=ft.ScrollMode.AUTO,
 
                controls=[
 
                    # LOGO
                    ft.Row(
                        spacing=12,
                        controls=[
                            ft.Image(
                                src=str(LOGO),
                                width=70,
                                height=70,
                                fit="contain",
                            ),
                            ft.Text(
                                "FurniStyle",
                                size=28,
                                weight=ft.FontWeight.BOLD,
                                color="#c8914a",
                            ),
                        ],
                    ),
 
                    ft.Container(height=10),
 
                    # TITULO  ← diferencia: texto distinto
                    ft.Text(
                        "Welcome back",
                        size=36,
                        weight=ft.FontWeight.BOLD,
                        color="#111111",
                    ),
 
                    ft.Text(
                        "Sign in to continue to your account.",
                        size=15,
                        color="#777777",
                    ),
 
                    ft.Container(height=28),
 
                    # EMAIL
                    self.email,
 
                    ft.Container(height=14),
 
                    # PASSWORD  ← solo un campo, no dos
                    self.password,
 
                    ft.Container(height=16),
 
                    # REMEMBER ME + FORGOT PASSWORD
                    ft.Row(
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Row(
                                spacing=10,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    self.remember_widget,
                                    ft.Text(
                                        "Remember me",
                                        size=12,
                                        color="#555",
                                    ),
                                ],
                            ),
                            ft.TextButton(
                                "Forgot password?",
                                style=ft.ButtonStyle(color="#c8914a"),
                                on_click=lambda _: self._show_msg(
                                    "Funcionalidad en desarrollo", error=True
                                ),
                            ),
                        ],
                    ),
 
                    ft.Container(height=22),
 
                    # MESSAGE
                    self.message,
 
                    ft.Container(height=12),
 
                    # BUTTON
                    self.login_btn,
 
                    ft.Container(height=28),
 
                    # SEPARADOR  "or continue with"
                    ft.Row(
                        spacing=10,
                        controls=[
                            ft.Container(
                                expand=True,
                                height=1,
                                bgcolor="#e7e7e7",
                            ),
                            ft.Text(
                                "or continue with",
                                size=12,
                                color="#999",
                            ),
                            ft.Container(
                                expand=True,
                                height=1,
                                bgcolor="#e7e7e7",
                            ),
                        ],
                    ),
 
                    ft.Container(height=16),
 
                    # SOCIAL BUTTONS  (uno debajo del otro)
                    self.google_btn,
                    ft.Container(height=10),
                    self.apple_btn,
                    ft.Container(height=10),
                    self.github_btn,
 
                    ft.Container(height=28),
 
                    # CREATE ACCOUNT
                    ft.Row(
                        alignment=ft.MainAxisAlignment.CENTER,
                        controls=[
                            ft.Text(
                                "Don't have an account?",
                                size=12,
                                color="#888",
                            ),
                            ft.TextButton(
                                "Create an account",
                                style=ft.ButtonStyle(color="#c8914a"),
                                on_click=lambda _: (
                                    self.on_login_success(
                                        None, show_register=True
                                    )
                                    if self.on_login_success
                                    else None
                                ),
                            ),
                        ],
                    ),
                ],
            ),
        )
 
        # MAIN CARD  (idéntica al register)
        main_card = ft.Container(
            expand=True,
            margin=20,
            bgcolor="white",
            border_radius=12,
 
            shadow=ft.BoxShadow(
                spread_radius=0,
                blur_radius=40,
                color="#00000020",
                offset=ft.Offset(0, 12),
            ),
 
            content=ft.ResponsiveRow(
                controls=[
                    ft.Container(
                        content=left_panel,
                        col={"xs": 12, "md": 7},
                        padding=0,
                    ),
                    ft.Container(
                        content=right_panel,
                        col={"xs": 12, "md": 5},
                        padding=0,
                    ),
                ],
            ),
        )
 
        return ft.Container(
            expand=True,
            bgcolor="#F5F4F0",
            alignment=ft.Alignment(0, 0),
            content=main_card,
        )
 
 
# ─────────────────────────────────────────────
# MAIN  (test standalone)
# ─────────────────────────────────────────────
def main(page: ft.Page):
 
    page.title = "FurniStyle - Login"
    page.window_width = 1360
    page.window_height = 820
    page.window_resizable = True
    page.adaptive = True
    page.padding = 0
    page.bgcolor = "#F5F4F0"
 
    def go_to_register():
        from views.register_view import RegisterView  # ajusta el import a tu estructura
 
        page.clean()
 
        def on_register(usuario, go_to_login=False):
            if go_to_login:
                page.clean()
                view = LoginView(page, on_login)
                page.add(view.build())
 
        reg = RegisterView(page, on_register)
        page.add(reg.build())
 
    def on_login(usuario, show_register=False):
 
        if show_register:
            go_to_register()
 
        elif usuario:
            page.clean()
            page.add(
                ft.Text(
                    f"¡Bienvenido, {usuario.get('username', '')}!",
                    size=18,
                )
            )
 
    view = LoginView(page, on_login)
    page.add(view.build())
 
 
if __name__ == "__main__":
    ft.run(main)