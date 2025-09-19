import tkinter as tk
from tkinter import filedialog, ttk, messagebox
import subprocess
import os

class WifiProfileImporter(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Wi-Fi XML Importer & Adder")
        self.geometry("600x350")
        self.create_widgets()

    def create_widgets(self):
        self.import_btn = tk.Button(self, text="Import Wi-Fi XML File(s)", command=self.import_xml)
        self.import_btn.pack(pady=10)

        self.tree = ttk.Treeview(self, columns=("File", "Result"), show="headings")
        self.tree.heading("File", text="XML File")
        self.tree.heading("Result", text="Result")
        self.tree.pack(expand=True, fill="both", padx=10, pady=10)

    def import_xml(self):
        files = filedialog.askopenfilenames(title="Select Wi-Fi XML File(s)", filetypes=[("XML files", "*.xml")])
        for file in files:
            file_name = os.path.basename(file)
            try:
                # Do NOT put quotes in the filename argument; subprocess handles spaces correctly
                result = subprocess.run(
                    ['netsh', 'wlan', 'add', 'profile', f'filename={file}'],
                    capture_output=True, text=True, shell=True
                )
                if "added on interface" in result.stdout or "added on all interfaces" in result.stdout:
                    self.tree.insert("", "end", values=(file_name, "Success"))
                else:
                    self.tree.insert("", "end", values=(file_name, f"Failed: {result.stdout or result.stderr}"))
            except Exception as e:
                self.tree.insert("", "end", values=(file_name, f"Error: {e}"))

        messagebox.showinfo("Done", "Import process completed.\nCheck results in the table.")

if __name__ == "__main__":
    app = WifiProfileImporter()
    app.mainloop()