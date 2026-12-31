"""HackingToolApp: boots to MainScreen; the bottom prompt's "/" opens a floating CommandPalette."""
from pathlib import Path

from textual.app import App
from textual.binding import Binding
from textual.theme import Theme

from hackingtool.tui.screens.main import MainScreen
from hackingtool.tui.screens.config import ConfigScreen
from hackingtool.tui.widgets.command_palette import CommandPalette


MATRIX = Theme(
    name="ghost-matrix", dark=True,
    primary="#00ff41", secondary="#008f11", accent="#7dff9b",
    success="#00ff41", warning="#c6ff00", error="#ff3333",
    foreground="#7dff9b", background="#000000", surface="#000000",
    panel="#031006", boost="#0a3316",
    variables={"text-muted": "#3fa856", "text-disabled": "#3fa856", "input-placeholder-foreground": "#3fa856",
               "scrollbar": "#008f11", "scrollbar-hover": "#00cc33", "scrollbar-active": "#00ff41",
               "scrollbar-background": "#031006", "scrollbar-background-hover": "#031006",
               "scrollbar-background-active": "#031006", "scrollbar-corner-color": "#031006"},
)


class HackingToolApp(App):
    HORIZONTAL_BREAKPOINTS = [(0, "-narrow"), (80, "-wide")]
    VERTICAL_BREAKPOINTS = [(0, "-short"), (30, "-tall")]
    CSS_PATH = Path(__file__).with_name("app.tcss")
    BINDINGS = [Binding("q", "quit", "Quit")]

    def on_mount(self) -> None:
        self.register_theme(MATRIX)
        self.theme = "ghost-matrix"
        self.push_screen(MainScreen())

    def on_command_palette_selected(self, event: CommandPalette.Selected) -> None:
        # close the palette + clear the prompt (covers mouse-click, which doesn't submit)
        for pal in self.screen.query(CommandPalette):
            pal.remove()
        for prompt in self.screen.query("#ht-prompt"):
            prompt.value = ""
        if event.command == "/quit":
            self.exit()
        elif event.command == "/menu":
            while not isinstance(self.screen, MainScreen):
                self.pop_screen()
        elif event.command == "/config":
            if not isinstance(self.screen, ConfigScreen):
                self.push_screen(ConfigScreen())
        elif event.command == "/update":
            from hackingtool import update_check
            from hackingtool.tui.widgets.update_modal import UpdateModal
            self.push_screen(UpdateModal(update_check.latest_if_newer()))
        else:  # /recommend, /report — Phase 2; tell the user instead of doing nothing
            self.notify(f"{event.command} is coming in a future release.",
                        title="Not yet available", severity="warning")


def run() -> None:
    HackingToolApp().run()
