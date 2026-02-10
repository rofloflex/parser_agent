import gradio as gr
from config import DEFAULT_TOOLS_ROOT


def build_parsers_readmes():
    with gr.Column(visible=False, elem_id="parsers_page") as parsers:
        gr.HTML("""
        <div class="header">
          <h2 style="margin-bottom:0;">Все парсеры</h2>
          <div class="sub">Слева — папки парсеров, справа — README выбранного парсера</div>
        </div>
        """)

        with gr.Row():
            root_input = gr.Textbox(
                label="Путь к папке tools",
                value=DEFAULT_TOOLS_ROOT,
                scale=8,
                elem_id="tools_root_input",
            )
            refresh_btn = gr.Button("Обновить список", scale=2, elem_id="refresh_btn")

        # Основной экран: 30% / 70%
        with gr.Row(equal_height=False, elem_id="parsers_main_row"):
            # 30%
            with gr.Column(scale=3, elem_id="left_col"):
                gr.HTML('<div class="panel"><b>Парсеры</b></div>')
                parser_list = gr.Dropdown(
                    label="Выберите парсер",
                    choices=[],     # будет заполнено из app.py
                    value=None,
                    interactive=True,
                    elem_id="parser_list",
                )

            # 70%
            with gr.Column(scale=7, elem_id="right_col"):
                gr.HTML('<div class="panel"><b>README</b></div>')
                readme_view = gr.Markdown(
                    value="Выберите парсер слева.",
                    elem_id="readme_view",
                )

                # Кнопка "Назад" внизу справа (в правой колонке)
                gr.HTML('<div class="back-right">')
                back_btn = gr.Button("← Назад", elem_classes=["bigbtn"], elem_id="back_btn")
                gr.HTML("</div>")

    return parsers, root_input, refresh_btn, parser_list, readme_view, back_btn