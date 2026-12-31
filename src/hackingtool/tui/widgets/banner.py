"""Header for the MAIN screen: wordmark, slogan, author and the ghost."""
from rich.text import Text
from textual import work
from textual.containers import Horizontal, Vertical
from textual.widgets import Static

from hackingtool import mascot, update_check
from hackingtool.constants import REPO_WEB_URL, VERSION_DISPLAY
from hackingtool.tui import glyphs

_LOGO = [
    '  ______   __    __   ______    _______  ________ ',
    ' /######\\ |##|  |##| /######\\  /#######||########|',
    '|##|‾‾‾‾  |##|  |##||##|‾‾|##||##|‾‾‾‾‾  ‾‾|##|‾‾ ',
    '|##| ____ |##|__|##||##|  |##||##|____     |##|   ',
    '|##||####||########||##|  |##| \\######\\    |##|   ',
    '|##| ‾|##||##|‾‾|##||##|  |##|  ‾‾‾‾|##|   |##|   ',
    '|##|__|##||##|  |##||##|__|##| _____|##|   |##|   ',
    ' \\######/ |##|  |##| \\######/ |#######/    |##|   ',
    '  ‾‾‾‾‾‾   ‾‾    ‾‾   ‾‾‾‾‾‾   ‾‾‾‾‾‾‾      ‾‾    ',
]
_LOGO_COLORS = ['#d0ffd8', '#7dff9b', '#4dff74', '#00ff41', '#00ff41', '#00ff41', '#00e63a', '#00cc33', '#00cc33']


class GhostBanner(Vertical):
    def __init__(self, tool_count: int):
        self._count = tool_count
        super().__init__(id="ht-banner")

    def compose(self):
        with Horizontal(id="ht-box"):
            with Vertical(id="ht-left"):
                yield Static(self._logo_text(), id="ht-logo", markup=False)
                yield Static(self._brand_text(), id="ht-brand", markup=False)
            yield Static(mascot.ghost(), id="ht-ghost", markup=False)
        yield Static(self._tagline_text(), id="ht-tagline", markup=False)
        yield Static("", id="ht-update", markup=False)   # filled iff a newer release exists

    def on_mount(self) -> None:
        self._check_update()   # background: never blocks first render on the network

    @work(thread=True, exit_on_error=False)
    def _check_update(self) -> None:
        newer = update_check.latest_if_newer()   # cached daily, offline-safe, opt-out honored
        if newer:
            self.app.call_from_thread(self._show_update, newer)

    def _show_update(self, newer: str) -> None:
        t = Text(f" {glyphs.STATUS} update available: v{newer} "
                 f"(you have {VERSION_DISPLAY}) · type /update", style="bold #c6ff00")
        self.query_one("#ht-update", Static).update(t)

    def _logo_text(self) -> Text:
        return Text("\n").join(
            Text(line, style=f"bold {color}") for line, color in zip(_LOGO, _LOGO_COLORS))

    def _brand_text(self) -> Text:
        t = Text(" We are Gears we are in everywhere .`.\n", style="bold #d0ffd8")
        t.append(" by Denilson França", style="bold #00ff41")
        t.append(" · ", style="#3fa856")
        t.append(REPO_WEB_URL.removeprefix("https://"), style=f"#7dff9b link {REPO_WEB_URL}")
        return t

    def _tagline_text(self) -> Text:
        t = Text(f" Ghost {VERSION_DISPLAY} · pentest toolkit · {self._count} tools · ", style="#3fa856")
        t.append(f"{glyphs.STATUS} ready", style="bold #00ff41")
        return t
