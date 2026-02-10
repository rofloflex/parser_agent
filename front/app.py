import gradio as gr

from ui.home import build_home
from ui.page_1_readmes_parsers import build_parsers_readmes
from logic.readmes import list_parser_readmes, read_readme

def load_css(path: str = "assets/styles.css") -> str:
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception:
        return ""

CSS = load_css()

def go(page: str):
    return (
        gr.update(visible=(page == "home")),
        gr.update(visible=(page == "parsers")),
    )

def refresh_parsers(tools_root: str):
    try:
        root_abs, items = list_parser_readmes(tools_root)
        if not items:
            return (
                gr.update(choices=[], value=None),
                gr.update(value=f"README не найдены в подпапках:\n\n`{root_abs}`"),
                root_abs
            )

        # ✅ choices — ТОЛЬКО пути к README (value)
        choices = [it.rel_readme for it in items]
        first_value = choices[0]

        text = read_readme(root_abs, first_value)

        return (
            gr.update(choices=choices, value=first_value),
            gr.update(value=text),
            root_abs
        )
    except Exception as e:
        return (
            gr.update(choices=[], value=None),
            gr.update(value=f"Ошибка: {e}"),
            tools_root
        )

def show_selected(root: str, selected_rel: str):
    try:
        # Если путь к tools ещё не инициализирован
        if not root:
            return gr.update(value="Нажмите «Обновить список».")

        # Если ничего не выбрано
        if not selected_rel:
            return gr.update(value="Выберите парсер слева.")

        # Нормализация пути (Windows / Linux)
        selected_rel = selected_rel.replace("\\", "/")

        # Читаем README
        text = read_readme(root, selected_rel)

        return gr.update(value=text)

    except Exception as e:
        return gr.update(value=f"Ошибка: {e}")

with gr.Blocks() as demo:
    # Экраны
    home, btn_parsers, btn2, btn3 = build_home()
    parsers, root_input, refresh_btn, parser_list, readme_view, back_btn = build_parsers_readmes()

    # Переменная для хранения абсолютного root (после resolve)
    root_abs_state = gr.State(value="")

    # Home -> Parsers
    btn_parsers.click(lambda: go("parsers"), outputs=[home, parsers])

    # При переходе на Parsers — сразу обновляем список
    btn_parsers.click(
        fn=refresh_parsers,
        inputs=[root_input],
        outputs=[parser_list, readme_view, root_abs_state],
    )

    # Кнопка обновления
    refresh_btn.click(
        fn=refresh_parsers,
        inputs=[root_input],
        outputs=[parser_list, readme_view, root_abs_state],
    )

    # Выбор парсера слева -> показать README справа
    parser_list.change(
        fn=show_selected,
        inputs=[root_abs_state, parser_list],
        outputs=[readme_view],
    )

    # Назад
    back_btn.click(lambda: go("home"), outputs=[home, parsers])

demo.launch(css=CSS, theme=gr.themes.Soft())
