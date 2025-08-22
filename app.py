from textual.app import App, ComposeResult
from textual.widgets import Footer, Header

from learn_tuiday.fill_in_the_blank import FillInTheBlank


class LearnTUIDayApp(App):
    """The top-level application class"""
    def compose(self) -> ComposeResult:
        yield Header()
        yield FillInTheBlank(
            text_template="This is a ? test ? test",
            answers="not implemented"
        )
        yield Footer()
        

if __name__ == "__main__":
    app = LearnTUIDayApp()
    app.run()
