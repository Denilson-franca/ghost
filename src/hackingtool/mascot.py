"""The ghost shown beside the wordmark. No Textual here."""
from rich.text import Text

# '$' and '@' body, '=' and '+' outline
_GHOST = [
    "      ++==========++      ",
    "   +==   o@@@@@@o   ==+   ",
    "  ==  o@$$$$$$$$$$@o  ==  ",
    " ==  @$$$$$$$$$$$$$$@  == ",
    " =  @$$   $$$$$$$$$$$@  = ",
    " =  @$$$$   $$     $$@  = ",
    " =  @$$   $$$$$$$$$$$@  = ",
    " =  @$$$$$$$$$$$$$$$$@  = ",
    " =  @$$$$$$$$$$$$$$$$@  = ",
    " =  @$$$$$$$$$$$$$$$$@  = ",
    " ==  *@@*  *@@*  *@@*  == ",
    "  ++====++======++====++  ",
]
_STYLE = {"$": "#00ff41", "@": "bold #d0ffd8", "o": "#00ff41", "*": "#00ff41", "=": "#00cc33", "+": "#00cc33"}


def ghost() -> Text:
    return Text("\n", no_wrap=True).join(
        Text.assemble(*((char, _STYLE.get(char, "")) for char in line)) for line in _GHOST)
