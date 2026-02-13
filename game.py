import flet as ft

def main(page: ft.Page):
    # Variável com a imagem certa
    imagem_correta = "Homem-Aranha"
    
    # Texto para feedback
    mensagem = ft.Text(
        f"Qual é o {imagem_correta}",
        text_align=ft.TextAlign.CENTER,
        size=20,
        height=50
    )

    # Função Jogar
    def jogar(e):
        imagem_selecionada = e.control.content.value
        if imagem_selecionada == imagem_correta:
            e.control.bgcolor = ft.Colors.RED_200
            e.control.image.opacity = 0.3
            e.control.content.value = "🕷️"
            e.control.content.size = 40
            mensagem.value = "Parabéns! Você acertou."
        else:
            e.control.bgcolor = ft.Colors.BLUE_200
            e.control.image.opacity = 0.3
            e.control.content.value = "🤨"
            e.control.content.size = 40
            mensagem.value = f"Vixx, que mal gosto. Tenta de novo!"
        
        container_ferro.on_click = None
        container_aranha.on_click = None
        container_formiga.on_click = None

        btn_jogar_novamente.visible = True

        page.update()
    
    # Função Jogar Novamente
    def jogar_novamente(e):
        btn_jogar_novamente.visible = False
        mensagem.value = f"Clique no {imagem_correta}"

        container_ferro.image.opacity = 1.0
        container_ferro.on_click = jogar
        container_ferro.content.size = 0
        container_ferro.content.value = "Homem de Ferro"

        container_aranha.image.opacity = 1.0
        container_aranha.on_click = jogar
        container_aranha.content.size = 0
        container_aranha.content.value = "Homem-Aranha"

        container_formiga.image.opacity = 1.0
        container_formiga.on_click = jogar
        container_formiga.content.size = 0
        container_formiga.content.value = "Homem-Formiga"
        
        page.update()

    # Container FERRO
    container_ferro = ft.Container(
        content=ft.Text(
            "Homem de Ferro",
            size=0
        ),
        image=ft.DecorationImage(
            src="images/ferro.jpg",
            fit=ft.BoxFit.COVER
        ),
        width=120,
        height=120,
        margin=10,
        bgcolor=ft.Colors.GREY_200,
        border_radius=10,
        alignment=ft.Alignment(0, 0),
        ink=True,
        on_click=jogar
    )

    # Container ARANHA
    container_aranha = ft.Container(
        content=ft.Text(
            "Homem-Aranha",
            size=0
        ),
        image=ft.DecorationImage(
            src="images/aranha.jpg",
            fit=ft.BoxFit.COVER
        ),
        width=120,
        height=120,
        margin=10,
        bgcolor=ft.Colors.GREY_200,
        border_radius=10,
        alignment=ft.Alignment(0, 0),
        ink=True,
        on_click=jogar
    )
    # Container FORMIGA
    container_formiga = ft.Container(
        content=ft.Text(
            "Homem-Formiga",
            size=0
        ),
        image=ft.DecorationImage(
            src="images/formiga.jpg",
            fit=ft.BoxFit.COVER
        ),
        width=120,
        height=120,
        margin=10,
        bgcolor=ft.Colors.GREY_200,
        border_radius=10,
        alignment=ft.Alignment(0, 0),
        ink=True,
        on_click=jogar
    )

    # Botão "Jogar Novamente"
    btn_jogar_novamente = ft.Button(
        "Tentar de novo",
        visible=False,
        on_click=jogar_novamente
    )

    page.add(
        ft.Column(
            [
                ft.Text(
                    "Selecione o melhor",
                    size=24,
                    weight="bold"
                ),
                mensagem,
                ft.Row(
                    [
                        container_ferro,
                        container_aranha,
                        container_formiga
                    ],
                    alignment=ft.MainAxisAlignment.CENTER
                ),
                btn_jogar_novamente
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=20
        )
    )

ft.run(main)