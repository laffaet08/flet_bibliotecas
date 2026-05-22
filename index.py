import flet as ft

def main(page: ft.Page):

    def clicar(e):
        texto.value = "Olá Aluno!"
        page.update()

    texto =ft.Text("Bem-vindo")

    botao =ft.ElevatedButton(
        "Clique aqui",
        on_click=clicar
    )

    page.add(texto, botao)

ft.app(target=main)
