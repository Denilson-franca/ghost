import asyncio
import io

from rich.console import Console

from hackingtool.constants import VERSION_DISPLAY
from hackingtool.tui import data
from hackingtool.tui.screens.main import MainScreen
from hackingtool.tui.screens.category import CategoryScreen
from hackingtool.tui.widgets.banner import GhostBanner
from hackingtool.tui.widgets.header import Header
from textual.app import App


def _ansi(text, width=120) -> str:
    buf = io.StringIO()
    Console(file=buf, force_terminal=True, width=width).print(text)
    return buf.getvalue()


def test_logo_is_big_oneword_block_art():
    logo = GhostBanner(42)._logo_text().plain
    lines = [l for l in logo.split("\n") if l.strip()]
    assert len(lines) == 9
    assert "##" in logo
    assert "TOOL" not in logo         # not the stacked HACKING/TOOL split — one word


def test_tagline_product_line():
    text = GhostBanner(42)._tagline_text().plain
    assert "pentest" in text
    assert VERSION_DISPLAY in text
    assert "42 tools" in text


def test_brand_links_to_author():
    b = GhostBanner(10)
    out = _ansi(b._brand_text())
    assert "\x1b]8;" in out
    assert "github.com/Denilson-franca" in out
    assert "Z4nzu" not in out + b._tagline_text().plain


def test_ghost_is_a_clean_block():
    from hackingtool import mascot
    lines = mascot.ghost().plain.split("\n")
    assert len(lines) == 12 and {len(line) for line in lines} == {26}


class _Host(App):
    def __init__(self, screen):
        self._screen = screen
        super().__init__()

    def on_mount(self) -> None:
        self.push_screen(self._screen)


async def _until(pilot, kind):
    for _ in range(40):
        await pilot.pause()
        if isinstance(pilot.app.screen, kind):
            return
    raise AssertionError(f"{kind.__name__} never appeared")


def test_main_screen_uses_banner():
    async def run():
        async with _Host(MainScreen()).run_test() as pilot:
            await _until(pilot, MainScreen)
            banner = pilot.app.screen.query_one(GhostBanner)
            assert banner.query_one("#ht-logo")
            assert banner.query_one("#ht-tagline")
            assert banner.query_one("#ht-ghost")
    asyncio.run(run())


def test_update_notice_shown_when_newer(monkeypatch):
    from hackingtool.tui.widgets import banner as b
    from textual.widgets import Static
    monkeypatch.setattr(b.update_check, "latest_if_newer", lambda *a, **k: "9.9.9")

    async def run():
        async with _Host(MainScreen()).run_test() as pilot:
            await _until(pilot, MainScreen)
            upd = pilot.app.screen.query_one("#ht-update", Static)
            for _ in range(40):            # wait for the background thread worker
                await pilot.pause()
                if str(upd.render()).strip():
                    break
            assert "9.9.9" in str(upd.render())
    asyncio.run(run())


def test_no_update_notice_when_current(monkeypatch):
    from hackingtool.tui.widgets import banner as b
    from textual.widgets import Static
    monkeypatch.setattr(b.update_check, "latest_if_newer", lambda *a, **k: None)

    async def run():
        async with _Host(MainScreen()).run_test() as pilot:
            await _until(pilot, MainScreen)
            for _ in range(10):
                await pilot.pause()
            assert str(pilot.app.screen.query_one("#ht-update", Static).render()).strip() == ""
    asyncio.run(run())


def test_category_screen_keeps_header():
    idx = next(c.index for c in data.categories() if c.count > 0)

    async def run():
        async with _Host(CategoryScreen(idx)).run_test() as pilot:
            await _until(pilot, CategoryScreen)
            assert pilot.app.screen.query_one(Header)
    asyncio.run(run())
