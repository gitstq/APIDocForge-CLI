"""
Terminal UI Browser for API Documentation
Interactive documentation viewer with keyboard navigation
"""

import sys
import os


class TUIBrowser:
    """Terminal UI for browsing API documentation"""

    def __init__(self, endpoints: list, title: str = "API Documentation"):
        self.endpoints = endpoints
        self.title = title
        self.selected = 0
        self.scroll_offset = 0
        self.view_mode = "list"  # list, detail
        self.filter_text = ""
        self.filtered_endpoints = endpoints[:]

    def _clear_screen(self):
        """Clear terminal screen"""
        os.system('cls' if os.name == 'nt' else 'clear')

    def _get_terminal_size(self):
        """Get terminal dimensions"""
        try:
            import shutil
            return shutil.get_terminal_size()
        except:
            return os.terminal_size((80, 24))

    def _color(self, text: str, color: str) -> str:
        """Apply color to text"""
        colors = {
            "red": "\033[91m",
            "green": "\033[92m",
            "yellow": "\033[93m",
            "blue": "\033[94m",
            "magenta": "\033[95m",
            "cyan": "\033[96m",
            "white": "\033[97m",
            "bold": "\033[1m",
            "dim": "\033[2m",
            "reset": "\033[0m"
        }
        return f"{colors.get(color, '')}{text}{colors['reset']}"

    def _method_color(self, method: str) -> str:
        """Get color for HTTP method"""
        method_colors = {
            "GET": "green",
            "POST": "blue",
            "PUT": "yellow",
            "DELETE": "red",
            "PATCH": "magenta",
            "HEAD": "cyan",
            "OPTIONS": "dim"
        }
        return method_colors.get(method.upper(), "white")

    def _render_header(self, width: int):
        """Render header bar"""
        title = f" 🦞 {self.title} "
        padding = (width - len(title)) // 2
        header = "=" * padding + title + "=" * (width - padding - len(title))
        print(self._color(header[:width], "cyan"))

    def _render_footer(self, width: int):
        """Render footer with controls"""
        controls = " ↑/↓: Navigate | Enter: Detail | /: Filter | q: Quit "
        padding = (width - len(controls)) // 2
        footer = "-" * padding + controls + "-" * (width - padding - len(controls))
        print(self._color(footer[:width], "dim"))

    def _render_list(self, width: int, height: int):
        """Render endpoint list view"""
        visible_height = height - 4  # Header + footer + margins

        if self.filter_text:
            print(self._color(f" Filter: {self.filter_text}_", "yellow"))
            visible_height -= 1

        print(f" {self._color('Total:', 'dim')} {len(self.filtered_endpoints)} endpoints")
        visible_height -= 1

        # Ensure scroll offset is valid
        if self.selected >= self.scroll_offset + visible_height:
            self.scroll_offset = self.selected - visible_height + 1
        if self.selected < self.scroll_offset:
            self.scroll_offset = self.selected

        start = self.scroll_offset
        end = min(start + visible_height, len(self.filtered_endpoints))

        for i in range(start, end):
            ep = self.filtered_endpoints[i]
            is_selected = i == self.selected

            method_colored = self._color(
                f"{ep.method:7}",
                self._method_color(ep.method)
            )

            path_text = ep.path[:width - 25]
            summary_text = ep.summary[:width - 25 - len(path_text)] if ep.summary else ""

            if is_selected:
                line = f"> {method_colored} {self._color(path_text, 'bold')} {self._color(summary_text, 'dim')}"
                print(self._color(f" {line[:width-1]}", "white"))
            else:
                line = f"  {method_colored} {path_text} {self._color(summary_text, 'dim')}"
                print(f" {line[:width-1]}")

    def _render_detail(self, width: int, height: int):
        """Render endpoint detail view"""
        if not self.filtered_endpoints:
            return

        ep = self.filtered_endpoints[self.selected]

        print()
        method_badge = self._color(f" {ep.method} ", self._method_color(ep.method))
        print(f" {method_badge} {self._color(ep.path, 'bold')}")
        print()

        if ep.summary:
            print(f" {self._color('Summary:', 'cyan')} {ep.summary}")
        if ep.description and ep.description != ep.summary:
            print(f" {self._color('Description:', 'cyan')} {ep.description}")
        print()

        if ep.tags:
            tags = " ".join([self._color(f"[{t}]", "yellow") for t in ep.tags])
            print(f" {self._color('Tags:', 'cyan')} {tags}")

        if ep.deprecated:
            print(f" {self._color('⚠️  DEPRECATED', 'red')}")

        if ep.auth_required:
            print(f" {self._color('🔒 Authentication Required', 'yellow')}")

        print()

        if ep.parameters:
            print(f" {self._color('Parameters:', 'cyan')}")
            for param in ep.parameters:
                req = self._color("*", "red") if param.get("required") else " "
                ptype = self._color(param.get("type", "string"), "green")
                print(f"   {req} {param['name']} ({ptype}) - {param.get('description', '')}")
            print()

        if ep.responses:
            print(f" {self._color('Responses:', 'cyan')}")
            for code, resp in ep.responses.items():
                code_color = "green" if code.startswith("2") else "yellow" if code.startswith("3") else "red"
                print(f"   {self._color(code, code_color)} - {resp.get('description', '')}")
            print()

        print()
        print(self._color(" Press any key to return...", "dim"))

    def _apply_filter(self):
        """Apply text filter to endpoints"""
        if not self.filter_text:
            self.filtered_endpoints = self.endpoints[:]
        else:
            ft = self.filter_text.lower()
            self.filtered_endpoints = [
                ep for ep in self.endpoints
                if ft in ep.path.lower()
                or ft in ep.method.lower()
                or ft in ep.summary.lower()
            ]
        self.selected = 0
        self.scroll_offset = 0

    def run(self):
        """Run the TUI browser"""
        try:
            import tty
            import termios
            import select

            fd = sys.stdin.fileno()
            old_settings = termios.tcgetattr(fd)
            tty.setraw(fd)

            while True:
                self._clear_screen()
                size = self._get_terminal_size()
                width, height = size.columns, size.lines

                self._render_header(width)

                if self.view_mode == "list":
                    self._render_list(width, height)
                else:
                    self._render_detail(width, height)

                self._render_footer(width)

                # Read single character
                if select.select([sys.stdin], [], [], 0.1)[0]:
                    ch = sys.stdin.read(1)

                    if ch == '\x03':  # Ctrl+C
                        break
                    elif ch == 'q':
                        if self.view_mode == "detail":
                            self.view_mode = "list"
                        else:
                            break
                    elif ch == '\x1b':  # Escape sequence
                        seq = sys.stdin.read(2) if select.select([sys.stdin], [], [], 0.05)[0] else ""
                        if seq == "[A":  # Up
                            self.selected = max(0, self.selected - 1)
                        elif seq == "[B":  # Down
                            self.selected = min(len(self.filtered_endpoints) - 1, self.selected + 1)
                    elif ch == '\r':  # Enter
                        if self.view_mode == "list" and self.filtered_endpoints:
                            self.view_mode = "detail"
                    elif ch == '/':
                        self.filter_text = ""
                        self._clear_screen()
                        print(self._color(" Enter filter text (Enter to confirm, Esc to cancel):", "cyan"))

                        # Simple filter input
                        while True:
                            if select.select([sys.stdin], [], [], 0.1)[0]:
                                fc = sys.stdin.read(1)
                                if fc == '\r':
                                    self._apply_filter()
                                    break
                                elif fc == '\x1b':
                                    self.filter_text = ""
                                    break
                                elif fc == '\x7f':  # Backspace
                                    self.filter_text = self.filter_text[:-1]
                                elif fc.isprintable():
                                    self.filter_text += fc

                                self._clear_screen()
                                print(self._color(f" Filter: {self.filter_text}", "cyan"))

        except Exception as e:
            print(f"TUI Error: {e}")
        finally:
            try:
                termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
            except:
                pass

    def print_simple(self):
        """Print simple text output (fallback for non-TTY)"""
        print(self._color(f"\n{'='*60}", "cyan"))
        print(self._color(f"  {self.title}", "bold"))
        print(self._color(f"{'='*60}\n", "cyan"))

        for ep in self.endpoints:
            method_badge = self._color(f" {ep.method:7} ", self._method_color(ep.method))
            print(f"{method_badge} {self._color(ep.path, 'bold')}")
            if ep.summary:
                print(f"         {ep.summary}")
            if ep.parameters:
                params = ", ".join([p["name"] for p in ep.parameters])
                print(f"         Params: {self._color(params, 'dim')}")
            print()
