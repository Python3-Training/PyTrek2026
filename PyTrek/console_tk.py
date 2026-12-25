# MISSION: To boldly code where few code before.
# STATUS: Research
# VERSION: 1.0.0
# NOTES: 2026 Update.
# DATE: 2026-12-25 09:56:04
# FILE: console_tk.py
# AUTHOR: Randall Nagy
#
try:
    from PyTrek.AbsDisplay import abs_display
    from PyTrek.Points import *
except ImportError:
    from AbsDisplay import abs_display
    from Points import *
    
import tkinter as tk
from tkinter import font, simpledialog

class Con(abs_display):
    '''
    Drop-in replacement for the present set of Console 'ops.
    Using a persistent 80x26 modeless Tkinter window for output
    and modal dialogs for input.
    '''
    def __init__(self, title: str = 'PyTrek 2026'):
        super().__init__(abs_display.ST_TCONSOLE)
        self.title = title

        # Create and hide the blank root window
        self.parent = tk.Tk()
        self.parent.withdraw()

        # Create the persistent 80x26 modeless console window
        self.win = tk.Toplevel(self.parent)
        self.win.title(title)
        self.win.resizable(False, False)

        # Optional scrollbar + 80x26 fixed-pitch Text widget
        frame = tk.Frame(self.win)
        frame.pack(padx=10, pady=10)

        scrollbar = tk.Scrollbar(frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        fixed_font = font.nametofont("TkFixedFont")
        fixed_font.configure(size=18)

        self.text_area = tk.Text(
            frame,
            width=80,
            height=26,
            font=fixed_font,
            bg="black",
            fg="#33FF33",  # Retro terminal green
            wrap=tk.WORD,
            yscrollcommand=scrollbar.set,
            state=tk.DISABLED
        )
        self.text_area.pack(side=tk.LEFT)
        scrollbar.config(command=self.text_area.yview)

        # Render the window immediately without blocking the game loop
        self.parent.update()

    def display(self, message: str = '', end: str = '\n') -> None:
        """Append text to the 80x26 console window and refresh immediately."""
        self.text_area.config(state=tk.NORMAL)
        self.text_area.insert(tk.END, f"{message}{end}")
        self.text_area.see(tk.END)  # Auto-scroll to the bottom
        self.text_area.config(state=tk.DISABLED)
        self.parent.update()

    def clear(self) -> None:
        """Clear all text from the console window."""
        self.text_area.config(state=tk.NORMAL)
        self.text_area.delete("1.0", tk.END)
        self.text_area.config(state=tk.DISABLED)
        self.parent.update()

    def read(self, prompt: str) -> str | None:
        """Use modal dialog to read a string."""
        self.parent.update()
        try:
            return simpledialog.askstring(self.title, prompt, parent=self.win)
        except Exception:
            return None

    def read_double(self, prompt: str) -> float | None:
        """Use modal dialog to read a floating-point number (double)."""
        self.parent.update()
        try:
            return simpledialog.askfloat(self.title, prompt, parent=self.win)
        except Exception:
            return None

    def read_sector(self, prompt= "Helm: sector 1-64, speed 1.0-9.0?"):
        text = input(prompt + ': ')
        return WarpDest.parse(text)

    def read_xypos(self, prompt= "Helm: a-h, 1-8?"):
        text = input(prompt + ': ')
        return SubDest.parse(text)


if __name__ == '__main__':
    con = Con()
    con.display("Testing!")
    con.show_banner(["Testing, too!"])
    con.show_banner(["Testing", " .......... too!"])
