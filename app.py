import os
import gradio as gr

# Dados fictícios para demonstração
estoque = {
    "Farinha de trigo": 15,
    "Queijo": 8,
    "Presunto": 5,
    "Óleo": 12
}

vendas_demo = []

def consultar_estoque():
    resultado = "CONTROLE DE ESTOQUE\n\n"
    for produto, quantidade in estoque.items():
        situacao = "Estoque baixo!" if quantidade < 10 else "Estoque adequado"
        resultado += f"{produto}: {quantidade} unidades - {situacao}\n"
    return resultado

def registrar_venda(cliente, valor):
    if not cliente or not cliente.strip():
        return "Informe o nome do cliente."
    if valor is None or valor <= 0:
        return "O valor deve ser maior que zero."
    vendas_demo.append((cliente, valor))
    return f"Venda registrada para {cliente}: R$ {valor:.2f}"

with gr.Blocks(title="Pastelaria Fácil") as app:
    gr.Markdown("# Pastelaria Fácil")
    gr.Markdown("Sistema de gestão para pequenos comerciantes")

    with gr.Tab("Controle de Estoque"):
        gr.Markdown("## Consulta de ingredientes")
        botao_estoque = gr.Button("Consultar estoque")
        resultado_estoque = gr.Textbox(
            label="Situação dos ingredientes",
            lines=8
        )
        botao_estoque.click(
            consultar_estoque,
            outputs=resultado_estoque
        )

    with gr.Tab("Registro de Vendas"):
        gr.Markdown("## Registrar venda fiada")
        cliente = gr.Textbox(label="Nome do cliente")
        valor = gr.Number(label="Valor da venda (R$)")
        botao_venda = gr.Button("Registrar venda")
        resultado_venda = gr.Textbox(label="Confirmação")
        botao_venda.click(
            registrar_venda,
            inputs=[cliente, valor],
            outputs=resultado_venda
        )

    with gr.Tab("Acessibilidade"):
        gr.Markdown("## Acessibilidade Visual")
        gr.Markdown(
            "Ajuste o tamanho do texto para facilitar a leitura."
        )

        tamanho = gr.Slider(
            minimum=16,
            maximum=36,
            value=18,
            step=2,
            label="Tamanho da fonte"
        )

        texto = gr.HTML(
            "<p style='font-size:18px'>"
            "Bem-vindo ao Pastelaria Fácil!"
            "</p>"
        )

        def aumentar_texto(valor):
            return (
                f"<p style='font-size:{int(valor)}px'>"
                "Bem-vindo ao Pastelaria Fácil!"
                "</p>"
            )

        tamanho.change(
            aumentar_texto,
            inputs=tamanho,
            outputs=texto
        )

if __name__ == "__main__":
    app.launch(
        server_name="0.0.0.0",
        server_port=int(os.environ.get("PORT", 7860)),
        share=False
    )
