"""Run the Mini 2FA desktop app."""

import time
import tkinter as tk
from tkinter import ttk

from totp_generator.totp import generate_totp


def main() -> None:
    window = tk.Tk()
    window.title("Mini 2FA")

    form = ttk.Frame(window, padding=16)
    form.pack(fill="both", expand=True)

    ttk.Label(form, text="Base32 key").pack(anchor="w")
    secret_entry = ttk.Entry(form, width=40, show="*")
    secret_entry.pack(fill="x", pady=(4, 12))

    code_label = ttk.Label(form, font=("Consolas", 24))
    error_label = ttk.Label(form, foreground="#a61b1b")

    def on_generate() -> None:
        secret = secret_entry.get().strip()
        try:
            code = generate_totp(secret, timestamp=int(time.time()))
        except ValueError:
            code_label.configure(text="")
            error_label.configure(text="Enter a valid Base32 key.")
            return

        error_label.configure(text="")
        code_label.configure(text=code)

    ttk.Button(form, text="Tạo mã", command=on_generate).pack(anchor="center")
    code_label.pack(pady=(12, 0))
    error_label.pack()

    secret_entry.bind("<Return>", lambda _event: on_generate())
    secret_entry.focus_set()
    window.mainloop()


if __name__ == "__main__":
    main()
