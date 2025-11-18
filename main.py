import gradio as gr
import requests

# production webhook из n8n
N8N_WEBHOOK = "https://n8n.srubai.ru/webhook/my_first_chain"


def chat_with_n8n(user_input):
    response = requests.post(
        N8N_WEBHOOK,
        json={"question": user_input},
        headers={"Content-Type": "application/json"}
    )
    if response.ok:
        return response.text
    else:
        return f"Ошибка: {response.status_code}, {response.text}"


# Интерфейс Gradio
demo = gr.Interface(
    fn=chat_with_n8n,
    inputs=gr.Textbox(lines=5, placeholder="Напиши что-нибудь..."),
    outputs=gr.Textbox(lines=10, interactive=True),  # увеличенное поле вывода
    title="n8n Chat",
    description="Простое Gradio-приложение, которое ходит в n8n"
)

if __name__ == "__main__":
    demo.launch()
