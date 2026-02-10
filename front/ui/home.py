import gradio as gr

def build_home():
    with gr.Column(visible=True) as home:
        gr.HTML("""
        <div class="header">
          <h1>Главное меню</h1>
          <div class="sub">Выберите раздел</div>
        </div>
        """)

        gr.HTML("""
        <div class="panel" style="margin-bottom: 14px;">
          <b>Описание</b>
          <div style="opacity:.85; margin-top:6px;">
            Нажмите «Все парсеры», чтобы увидеть список README по папкам парсеров.
          </div>
        </div>
        """)

        with gr.Row():
            btn_parsers = gr.Button("Все парсеры", elem_classes=["bigbtn"])
            btn2 = gr.Button("Кнопка 2", elem_classes=["bigbtn"])
            btn3 = gr.Button("Кнопка 3", elem_classes=["bigbtn"])

    return home, btn_parsers, btn2, btn3
