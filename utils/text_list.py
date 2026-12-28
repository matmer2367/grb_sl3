import shutil
import textwrap
from pages.bcolors import bcolors

WIDTH = 84  # content width, follows the console window (refresh_width); stays below the prompt line length
LINE_LENGTH = 100  # prompt line length, follows the console window
MIN_COLUMNS = 70
MAX_COLUMNS = 220

def refresh_width() -> int:
    """Adapts the text width to the current console window width. Returns the prompt line length."""
    global WIDTH, LINE_LENGTH
    cols = shutil.get_terminal_size((100, 30)).columns
    cols = max(MIN_COLUMNS, min(MAX_COLUMNS, cols))
    LINE_LENGTH = cols - 1
    WIDTH = cols - 2
    return LINE_LENGTH
GUTTER = "NN | "

def format_item(marker: str, content: str, width: int = None) -> str:
    """One entry: coloured marker, wrapped text with hanging indent, '- ' sub lines indented"""
    width = width or WIDTH
    body_width = width - len(GUTTER)
    lines = []
    for raw in content.replace("\t", "    ").split("\n"):
        raw = raw.rstrip()
        if raw == "":
            continue
        indent = len(raw) - len(raw.lstrip())
        text = raw.strip()
        extra = 2 if text.startswith("- ") else 0
        lines.extend(textwrap.wrap(
            text,
            width=body_width,
            initial_indent=" " * indent,
            subsequent_indent=" " * (indent + extra),
        ))
    out = []
    for i, line in enumerate(lines):
        if i == 0:
            out.append(f"{bcolors.YELLOW}{marker:>2}{bcolors.ENDC} | {line}")
        else:
            out.append(f"   | {line}")
    return "\n".join(out)

def format_table(headers: list, rows: list, col_widths: list, title: str = "", width: int = None) -> str:
    """Table with wrapped cells. rows: list of lists of strings. Column separator is ' | '."""
    width = width or WIDTH
    import itertools
    bar = "=" * width
    thin = "-" * width
    sep = " | "

    def render_row(cells: list) -> str:
        wrapped = [textwrap.wrap(str(c), w) or [""] for c, w in zip(cells, col_widths)]
        lines = []
        for parts in itertools.zip_longest(*wrapped, fillvalue=""):
            lines.append(sep.join(p.ljust(w) for p, w in zip(parts, col_widths)).rstrip())
        return "\n".join(lines)

    out = []
    if title:
        out.append(f"{bar}\n {title}")
    out.append(bar)
    out.append(render_row(headers))
    out.append(bar)
    out.append(f"\n{thin}\n".join(render_row(r) for r in rows))
    out.append(bar)
    return "\n".join(out)

def format_list(title: str, items: list, empty_text: str, numbered: bool = True, width: int = None, show_count: bool = True) -> str:
    """Titled list with separators. numbered=False uses '*' as marker, show_count=False hides the number in the title."""
    width = width or WIDTH
    bar = "=" * width
    thin = "-" * width
    if len(items) == 0:
        return f"{bar}\n {empty_text}\n{bar}"
    blocks = [format_item(str(i + 1) if numbered else "*", item, width) for i, item in enumerate(items)]
    head = f"{title}: {len(items)}" if show_count else title
    return f"{bar}\n {head}\n{bar}\n" + f"\n{thin}\n".join(blocks) + f"\n{bar}"
