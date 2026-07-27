import calendar
import streamlit as st
import tkinter as tk
from datetime import datetime


class CalendarApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Python Calendar")
        self.root.geometry("400x480")
        self.root.resizable(False, False)

        # Get current date
        today = datetime.now()
        self.current_year = today.year
        self.current_month = today.month

        # UI Styling
        self.bg_color = "#f5f5f7"
        self.header_color = "#2c3e50"
        self.accent_color = "#3498db"

        self.root.configure(bg=self.bg_color)

        # Setup Header Controls
        self.setup_header()

        # Days Header (Mon, Tue, etc.)
        self.setup_days_header()

        # Frame for Calendar Grid
        self.calendar_frame = tk.Frame(self.root, bg=self.bg_color)
        self.calendar_frame.pack(fill="both", expand=True, padx=10, pady=10)

        # Display current month
        self.draw_calendar()

    def setup_header(self):
        """Creates the top navigation bar with month/year display and buttons."""
        header = tk.Frame(self.root, bg=self.header_color, pady=15)
        header.pack(fill="x")

        # Previous Month Button
        prev_btn = tk.Button(
            header,
            text="◄",
            command=self.prev_month,
            fg="white",
            bg=self.header_color,
            bd=0,
            font=("Arial", 12, "bold"),
            cursor="hand2",
        )
        prev_btn.pack(side="left", padx=20)

        # Month and Year Label
        self.title_label = tk.Label(
            header,
            text="",
            font=("Arial", 16, "bold"),
            fg="white",
            bg=self.header_color,
        )
        self.title_label.pack(side="left", expand=True)

        # Next Month Button
        next_btn = tk.Button(
            header,
            text="►",
            command=self.next_month,
            fg="white",
            bg=self.header_color,
            bd=0,
            font=("Arial", 12, "bold"),
            cursor="hand2",
        )
        next_btn.pack(side="right", padx=20)

    def setup_days_header(self):
        """Displays weekday names across the top."""
        days_frame = tk.Frame(self.root, bg=self.bg_color)
        days_frame.pack(fill="x", padx=10, pady=(10, 0))

        days = ["Mo", "Tu", "We", "Th", "Fr", "Sa", "Su"]
        for day in days:
            lbl = tk.Label(
                days_frame,
                text=day,
                font=("Arial", 10, "bold"),
                fg="#7f8c8d",
                bg=self.bg_color,
                width=5,
            )
            lbl.pack(side="left", expand=True)

    def draw_calendar(self):
        """Generates and displays the grid of dates for the current month."""
        # Clear existing calendar widgets
        for widget in self.calendar_frame.winfo_children():
            widget.destroy()

        # Update Month/Year Header
        month_name = calendar.month_name[self.current_month]
        self.title_label.config(text=f"{month_name} {self.current_year}")

        # Get monthly grid (list of weeks, each contains day numbers or 0)
        cal = calendar.monthcalendar(self.current_year, self.current_month)
        today = datetime.now()

        for row_idx, week in enumerate(cal):
            for col_idx, day in enumerate(week):
                if day == 0:
                    # Empty space for days outside this month
                    lbl = tk.Label(self.calendar_frame, text="", bg=self.bg_color)
                else:
                    # Highlight current day
                    is_today = (
                        day == today.day
                        and self.current_month == today.month
                        and self.current_year == today.year
                    )

                    bg = self.accent_color if is_today else "white"
                    fg = "white" if is_today else "#2c3e50"

                    lbl = tk.Label(
                        self.calendar_frame,
                        text=str(day),
                        font=("Arial", 10, "bold" if is_today else "normal"),
                        bg=bg,
                        fg=fg,
                        relief="flat",
                        width=4,
                        height=2,
                    )

                lbl.grid(row=row_idx, column=col_idx, padx=3, pady=3, sticky="nsew")

        # Configure uniform grid columns
        for col in range(7):
            self.calendar_frame.columnconfigure(col, weight=1)

    def prev_month(self):
        """Navigate to the previous month."""
        if self.current_month == 1:
            self.current_month = 12
            self.current_year -= 1
        else:
            self.current_month -= 1
        self.draw_calendar()

    def next_month(self):
        """Navigate to the next month."""
        if self.current_month == 12:
            self.current_month = 1
            self.current_year += 1
        else:
            self.current_month += 1
        self.draw_calendar()


if __name__ == "__main__":
    root = tk.Tk()
    app = CalendarApp(root)
    root.mainloop()
