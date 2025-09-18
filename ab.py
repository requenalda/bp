import flet as Beatriz
import csv 


def main(page:Beatriz.Page):
    page.title = "Cadastro Login"
    page.theme_mode = "dark"
    def clique(e):
        valor_login = texto_login.value
        valor_senha = texto_senha.value
        # INSERIR NO CSV OS DADOS SALVOS
   
    texto_login = Beatriz.TextField(label="Login")
    texto_senha = Beatriz.TextField(label="Senha" ,password=True,can_reveal_password=True)

    botao = Beatriz.ElevatedButton("Cadastro" ,on_click=clique)

    page.add(texto_login,texto_senha,botao)

Beatriz.app(target=main)
