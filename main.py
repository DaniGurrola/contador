import flet as ft

def main(page: ft.Page):

    page.title="Contador"
    page.vertical_alignment=ft.MainAxisAlignment.CENTER

    txt_numero=ft.TextField(
        value="0",
        width=100,
        text_align=ft.TextAlign.RIGHT
    )

    def restar(e):
        txt_numero.value=str(int(txt_numero.value)-1)
        page.update()

    def sumar(e):
        txt_numero.value=str(int(txt_numero.value)+1)
        page.update()

    page.add(
        ft.Row(
            [
                ft.IconButton(ft.Icons.REMOVE,on_click=restar),
                txt_numero,
                ft.IconButton(ft.Icons.ADD,on_click=sumar),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
        )
    )

ft.run(main)
