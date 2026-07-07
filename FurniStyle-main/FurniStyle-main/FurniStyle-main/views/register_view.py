# -*- coding: utf-8 -*-
 
import flet as ft
import asyncio
from pathlib import Path
from .Dash import register_user
 
# ─────────────────────────────────────────────
# RUTAS DE IMÁGENES
# ─────────────────────────────────────────────
BASE_DIR = Path(__file__).parent.parent
 
LOGIN = BASE_DIR / "assets" / "images" / "LG.png"
LOGO = BASE_DIR / "assets" / "images" / "FS!.png"
 
 
# ─────────────────────────────────────────────
# ANIMATED CHECKBOX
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
# REGISTER VIEW
# ─────────────────────────────────────────────
class RegisterView:
 
    def __init__(self, page: ft.Page, on_register_success=None):
 
        self.page = page
        self.on_register_success = on_register_success
 
        self.terms_state = {
            "checked": False
        }
 
        # INPUT STYLE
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
        self.first_name = ft.TextField(
            hint_text="First Name",
            prefix_icon=ft.Icons.PERSON,
            expand=True,
            **field_style,
        )
 
        self.last_name = ft.TextField(
            hint_text="Last Name",
            prefix_icon=ft.Icons.PERSON,
            expand=True,
            **field_style,
        )
 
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
 
        self.confirm_pw = ft.TextField(
            hint_text="Confirm Password",
            prefix_icon=ft.Icons.LOCK,
            password=True,
            can_reveal_password=True,
            expand=True,
            **field_style,
        )
 
        # DROPDOWN
        self.role = ft.Dropdown(
 
            hint_text="Role",
 
            options=[
                ft.dropdown.Option("Employee"),
                ft.dropdown.Option("Director"),
                ft.dropdown.Option("Professor"),
                ft.dropdown.Option("Other"),
            ],
 
            value="Employee",
 
            height=52,
            border_radius=12,
            border_color="#e7e7e7",
            focused_border_color="#c8914a",
            text_size=14,
 
            content_padding=ft.Padding(
                left=14,
                right=14,
                top=4,
                bottom=4,
            ),
 
            expand=True,
        )
 
        # CHECKBOX
        self.checkbox_widget = build_animated_checkbox(
            self.terms_state
        )
 
        # MESSAGE
        self.message = ft.Text(
            "",
            size=12,
            visible=False,
            text_align=ft.TextAlign.CENTER,
        )
 
        # HOVER EFFECT
        self.hover_layer = ft.Container(
            width=0,
            bgcolor="#c8914a",
 
            animate=ft.Animation(
                350,
                ft.AnimationCurve.EASE_IN_OUT,
            ),
        )
 
        self.button_text = ft.Text(
            "CREATE ACCOUNT",
            color="white",
            size=15,
            weight=ft.FontWeight.BOLD,
        )
 
        # BUTTON
        self.register_btn = ft.Container(
 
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
 
            on_hover=self.on_button_hover,
 
            on_click=self._handle_register,
 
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
 
    # ─────────────────────────────────────────
 
    def on_button_hover(self, e):
 
        if e.data == "true":
 
            self.hover_layer.width = 1200
            self.button_text.color = "#111111"
 
        else:
 
            self.hover_layer.width = 0
            self.button_text.color = "white"
 
        self.page.update()
 
    # ─────────────────────────────────────────
 
    def _handle_register(self, e):
 
        fn = self.first_name.value or ""
        ln = self.last_name.value or ""
        em = self.email.value or ""
        pw = self.password.value or ""
        cp = self.confirm_pw.value or ""
 
        if not fn or not ln or not em or not pw or not cp:
 
            self._show_msg(
                "Please fill in all required fields.",
                error=True,
            )
 
            return
 
        if pw != cp:
 
            self._show_msg(
                "Passwords do not match.",
                error=True,
            )
 
            return
 
        if not self.terms_state["checked"]:
 
            self._show_msg(
                "Please accept the Terms & Conditions.",
                error=True,
            )
 
            return
 
        resultado = register_user(
            nombre=fn,
            apellido=ln,
            email=em,
            password=pw,
            role=self.role.value or "Employee",
        )
 
        if not resultado["success"]:
            self._show_msg(resultado["message"], error=True)
            return
 
        self._show_msg(
            "Account created successfully!",
            error=False,
        )
 
        self.page.run_task(
            self._auto_redirect
        )
 
    # ─────────────────────────────────────────
 
    async def _auto_redirect(self):
 
        await asyncio.sleep(2)
 
        if self.on_register_success:
 
            self.on_register_success(
                None,
                go_to_login=True,
            )
 
    # ─────────────────────────────────────────
 
    def _show_msg(self, text: str, error=True):
 
        self.message.value = text
 
        if error:
            self.message.color = "red"
        else:
            self.message.color = "green"
 
        self.message.visible = True
 
        self.page.update()
 
    # ─────────────────────────────────────────
 
    def build(self):
 
        # IMAGEN PRINCIPAL
        background_image = ft.Image(
            src=str(LOGIN),
 
            expand=True,
 
            fit="cover",
        )
 
        # PANEL IZQUIERDO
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
 
                    # ESPACIO PEQUEÑO
                    ft.Container(height=10),
 
                    # TITULO
                    ft.Text(
                        "Create account",
                        size=36,
                        weight=ft.FontWeight.BOLD,
                        color="#111111",
                    ),
 
                    ft.Text(
                        "Join and transform your home.",
                        size=15,
                        color="#777777",
                    ),
 
                    ft.Container(height=24),
 
                    # NOMBRE
                    ft.Row(
                        spacing=12,
                        controls=[
                            self.first_name,
                            self.last_name,
                        ],
                    ),
 
                    ft.Container(height=14),
 
                    # EMAIL
                    self.email,
 
                    ft.Container(height=14),
 
                    # PASSWORDS
                    ft.Row(
                        spacing=12,
                        controls=[
                            self.password,
                            self.confirm_pw,
                        ],
                    ),
 
                    ft.Container(height=14),
 
                    # ROLE
                    self.role,
 
                    ft.Container(height=22),
 
                    # TERMS
                    ft.Row(
 
                        spacing=12,
 
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
 
                        controls=[
 
                            self.checkbox_widget,
 
                            ft.Text(
                                "I agree to the Terms & Conditions and Privacy Policy",
                                size=12,
                                color="#555",
                                expand=True,
                            ),
                        ],
                    ),
 
                    ft.Container(height=22),
 
                    # MESSAGE
                    self.message,
 
                    ft.Container(height=12),
 
                    # BUTTON
                    self.register_btn,
 
                    ft.Container(height=28),
 
                    # SIGN IN
                    ft.Row(
 
                        alignment=ft.MainAxisAlignment.CENTER,
 
                        controls=[
 
                            ft.Text(
                                "Already have an account?",
                                size=12,
                                color="#888",
                            ),
 
                            ft.TextButton(
                                "Sign in",
 
                                style=ft.ButtonStyle(
                                    color="#c8914a",
                                ),
 
                                on_click=lambda _: (
                                    self.on_register_success(
                                        None,
                                        go_to_login=True,
                                    )
                                    if self.on_register_success
                                    else None
                                ),
                            ),
                        ],
                    ),
                ],
            ),
        )
 
        # MAIN CARD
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
 
        # FINAL
        return ft.Container(
 
            expand=True,
 
            bgcolor="#f2f2f2",
 
            alignment=ft.Alignment(0, 0),
 
            content=main_card,
        )
 
 
# ─────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────
def main(page: ft.Page):
 
    page.title = "FurniStyle - Register"
 
    page.window_width = 1360
    page.window_height = 820
 
    page.window_resizable = True
    page.adaptive = True
 
    page.padding = 0
 
    page.bgcolor = "#f2f2f2"
 
    def on_register(usuario, go_to_login=False):
 
        if go_to_login:
 
            page.clean()
 
            page.add(
                ft.Text(
                    "Redirecting to login...",
                    size=18,
                )
            )
 
    view = RegisterView(
        page,
        on_register,
    )
 
    page.add(
        view.build()
    )
 
 
# ─────────────────────────────────────────────
# RUN
# ─────────────────────────────────────────────
if __name__ == "__main__":
    ft.run(main)