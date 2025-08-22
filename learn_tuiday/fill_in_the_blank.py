from textual.app import ComposeResult
from textual.widget import Widget
from textual.widgets import Input, Label


class FillInTheBlank(Widget):
    """A fill-in-the-blank prompt widget"""
    
    is_complete = reactive(False)

    def __init__(self, text_template: str, answers: list[str]):
        self.text_template = text_template
        self.answers = answers
        super().__init__()

    def compose(self) -> ComposeResult:
        texts = self.text_template.split("?")
        for text in texts[:-1]:
            yield Label(text.strip())
            yield Input()
        yield Label(texts[-1].strip())

    def render(self) -> str:
        return "Success"
