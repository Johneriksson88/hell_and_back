import curses
from typing import List


def _init_colors():
    """Setup basic color pairs for normal, highlight, and title."""
    curses.start_color()
    curses.use_default_colors()
    curses.init_pair(1, curses.COLOR_WHITE, -1)   # normal option
    curses.init_pair(2, curses.COLOR_BLACK, curses.COLOR_CYAN)  # selected option
    curses.init_pair(3, curses.COLOR_CYAN, -1)    # title


def _run_menu(stdscr, options: List[str], title: str) -> str:
    """Internal curses loop to select an option with arrow keys."""
    curses.curs_set(0)
    stdscr.keypad(True)
    _init_colors()

    current_row = 0
    left_margin = 2
    top = 1  # leave one blank line at the top

    while True:
        stdscr.clear()
        max_y, max_x = stdscr.getmaxyx()

        if title:
            stdscr.attron(curses.color_pair(3))
            stdscr.addstr(top, left_margin, title)
            stdscr.attroff(curses.color_pair(3))

        for idx, text in enumerate(options):
            bullet = "* "
            label = f"{bullet}{text}"
            y = top + 2 + idx  # two lines after the title
            x = left_margin

            if idx == current_row:
                stdscr.attron(curses.color_pair(2))
                stdscr.addstr(y, x, label[: max_x - x])
                stdscr.attroff(curses.color_pair(2))
            else:
                stdscr.attron(curses.color_pair(1))
                stdscr.addstr(y, x, label[: max_x - x])
                stdscr.attroff(curses.color_pair(1))

        stdscr.refresh()

        key = stdscr.getch()

        if key == curses.KEY_UP and current_row > 0:
            current_row -= 1
        elif key == curses.KEY_DOWN and current_row < len(options) - 1:
            current_row += 1
        elif key in (curses.KEY_ENTER, 10, 13):
            return options[current_row]


def select_option(options: List[str], title: str = "Use ↑ ↓ to move, Enter to select") -> str:
    """Public helper to pick an option via arrow keys."""
    return curses.wrapper(_run_menu, options, title)
