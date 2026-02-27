import flet as ft
import funciones
import datetime

def home_view(page: ft.Page):
    # "Tema claro"
    page.title = "CultiApp"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 16

    # Tamaño tipo móvil (para probar en PC)
    page.window_width = 420
    page.window_height = 820

    # AppBar (barra superior)
    page.appbar = ft.AppBar(
        title=ft.Text("CultiApp"),
        center_title=True,
        bgcolor=ft.Colors.GREEN_600,
        color=ft.Colors.WHITE,
    )

    # Contenido principal (plantilla)
    page.controls.clear()

    title_h1 = ft.Text("Cultivos", size=32, weight=ft.FontWeight.BOLD)
    subtitle = ft.Text(
        "Tus cultivos",
        size=18,
        weight=ft.FontWeight.W_600,
        color=ft.Colors.GREY_800,
    )

    # "Tarjetas" de ejemplo

    cultivos = funciones.obtener_datos("CULTIVOS")

    cards = ft.Column(
        controls=[
            cultivo_card_template(
                page=page,
                id_cultivo=cultivo[0],
                fecha=cultivo[1],
                genetica=cultivo[2],
                estado=("En proceso" if cultivo[4] else "Cosechado"),
                ultimo_riego=cultivo[3],
                cantidad=cultivo[5]
            )
            for cultivo in cultivos
        ],
        spacing=12,
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )

    # Botón de añadir (abajo)
    add_btn = ft.FilledButton(
    "Añadir cultivo",
    icon=ft.Icons.ADD,
    on_click=lambda e: new_cultivo_view(page),
    )

    content = ft.SafeArea(
        ft.Column(
            controls=[
                title_h1,
                subtitle,
                cards,
                ft.Divider(height=1),
                add_btn,
            ],
            spacing=12,
            expand=True,
        )
    )

    page.add(content)
    page.update()


def borrar_cultivo(page: ft.Page, id_cultivo: int):
    funciones.borrar_id(id_cultivo)
    home_view(page)

def new_cultivo_view(page: ft.Page):
    page.controls.clear()

    page.appbar = ft.AppBar(
        title=ft.Text("Nuevo cultivo"),
        leading=ft.IconButton(ft.Icons.ARROW_BACK, on_click=lambda e: home_view(page)),
    )

    # Campos
    fecha = ft.TextField(
        label="Fecha (YYYY-MM-DD)",
        value=datetime.date.today().isoformat(),
    )
    genetica = ft.TextField(label="Genética")
    cantidad = ft.TextField(label="Cantidad de plantas", keyboard_type=ft.KeyboardType.NUMBER)

    def guardar(e: ft.ControlEvent):
        # 1) Leer valores
        v_fecha = fecha.value.strip()
        v_genetica = genetica.value.strip()
        v_cantidad_txt = cantidad.value.strip()

        # 2) Validación mínima
        if not v_genetica:
            page.snack_bar = ft.SnackBar(ft.Text("Genética es obligatoria"))
            page.snack_bar.open = True
            page.update()
            return

        try:
            v_cantidad = int(v_cantidad_txt)
        except ValueError:
            page.snack_bar = ft.SnackBar(ft.Text("Cantidad debe ser un número"))
            page.snack_bar.open = True
            page.update()
            return

        # 3) Guardar (ACÁ conectás con tu módulo)
        # Ajustá esta línea a tu función real:
        # funciones.agregar_cultivo(fecha=v_fecha, genetica=v_genetica, en_proceso=True, ultimo_riego=v_fecha, cantidad=v_cantidad)
        datos = [(v_fecha,v_genetica,v_fecha,True,v_cantidad)]
        funciones.cargar_db(datos)

        # 4) Volver al home para refrescar
        home_view(page)

    guardar_btn = ft.FilledButton("Guardar", icon=ft.Icons.SAVE, on_click=guardar)

    page.add(
        ft.SafeArea(
            ft.Column(
                controls=[fecha, genetica, cantidad, guardar_btn],
                spacing=12,
            )
        )
    )
    page.update()

def cultivo_card_template(page: ft.Page, id_cultivo:int,fecha: str, genetica: str, estado: str, ultimo_riego: str, cantidad:int) -> ft.Control:
    # Colores por estado (plantilla)
    estado_norm = estado.strip().lower()
    if "cosechado" in estado_norm:
        bg = ft.Colors.AMBER_100
        border = ft.Colors.AMBER_300
    else:
        bg = ft.Colors.LIGHT_GREEN_100
        border = ft.Colors.LIGHT_GREEN_300

    return ft.Container(
        padding=12,
        bgcolor=bg,
        border_radius=14,
        border=ft.border.all(1, border),
        content=ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        ft.Text(genetica, size=16, weight=ft.FontWeight.BOLD, expand=True),
                        ft.Container(
                            padding=ft.padding.symmetric(horizontal=10, vertical=4),
                            bgcolor=ft.Colors.WHITE,
                            border_radius=999,
                            content=ft.Text(estado, size=12, color=ft.Colors.GREY_800),
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
                ft.Text(f"Fecha: {fecha}", color=ft.Colors.GREY_900),
                ft.Text(f"Último riego: {ultimo_riego}", color=ft.Colors.GREY_900),
                ft.Text(f"N° Plantas: {cantidad}", color=ft.Colors.GREY_900),
                ft.Row(
                    controls=[
                        ft.IconButton(ft.Icons.WATER_DROP, tooltip="Regar"),
                        ft.IconButton(ft.Icons.EDIT, tooltip="Editar"),
                        ft.IconButton(ft.Icons.DELETE, tooltip="Borrar",on_click=lambda e: borrar_cultivo(page, id_cultivo)),
                    ],
                    alignment=ft.MainAxisAlignment.END,
                ),
            ],
            spacing=6,
        ),
    )


def main(page: ft.Page):
    home_view(page)


ft.app(target=main)