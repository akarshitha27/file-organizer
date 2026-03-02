import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox
from pathlib import Path

# ---------------- File Categories ----------------
FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".ico", ".webp"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx", ".doc", ".xls", ".rtf", ".odt", ".ods", ".odp"],
    "Audio": [".mp3", ".wav", ".flac", ".aac", ".ogg", ".wma"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv", ".wmv", ".flv", ".webm"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz", ".bz2"],
    "Code": [".py", ".js", ".html", ".css", ".java", ".c", ".cpp", ".cs", ".php", ".rb", ".json", ".xml"],
    "Executables": [".exe", ".msi", ".deb", ".pkg", ".app", ".bat", ".cmd", ".sh", ".apk"],
    "System": [".dll", ".sys", ".ini", ".inf", ".pdb"],
    "Data": [".csv", ".db", ".sql", ".sqlite", ".mdb", ".accdb", ".twb"],
    "Text_Editors": [".cls"]
}

# ---------------- Logic ----------------
def organize_folder(folder_path):
    path = Path(folder_path)
    for category in FILE_CATEGORIES:
        (path / category).mkdir(exist_ok=True)
    for file in path.iterdir():
        if file.is_file():
            file_extension = file.suffix.lower()
            moved = False
            for category, extensions in FILE_CATEGORIES.items():
                if file_extension in extensions:
                    dest_dir = path / category
                    if (dest_dir / file.name).exists():
                        base, extension = os.path.splitext(file.name)
                        counter = 1
                        new_name = f"{base}_{counter}{extension}"
                        while (dest_dir / new_name).exists():
                            counter += 1
                            new_name = f"{base}_{counter}{extension}"
                        shutil.move(str(file), str(dest_dir / new_name))
                    else:
                        shutil.move(str(file), str(dest_dir / file.name))
                    moved = True
                    break

def deorganize_folder(folder_path):
    path = Path(folder_path)
    for item in path.iterdir():
        if item.is_dir():
            for file in item.iterdir():
                if file.is_file():
                    new_name = file.name
                    counter = 1
                    while (path / new_name).exists():
                        base, extension = os.path.splitext(file.name)
                        new_name = f"{base}_{counter}{extension}"
                        counter += 1
                    shutil.move(str(file), str(path / new_name))
            try:
                item.rmdir()
            except OSError:
                pass

# ---------------- GUI ----------------
root = tk.Tk()
root.title("📂 File Organizer Pro")
root.geometry("750x500")
root.configure(bg="#0f0f17")  # dark background

# Title
title = tk.Label(root, text="File Organizer", font=("Segoe UI", 28, "bold"), bg="#0f0f17", fg="#8ab4f8")
title.pack(pady=(20, 5))

subtitle = tk.Label(root, text="Organize your files with style and efficiency",
                    font=("Segoe UI", 14), bg="#0f0f17", fg="#bbbbbb")
subtitle.pack(pady=(0, 20))

# Folder Selection Box
frame = tk.Frame(root, bg="#1c1c28", highlightbackground="#5c4cff", highlightthickness=2, bd=0)
frame.pack(pady=10, padx=40, fill="x")

label = tk.Label(frame, text="📁 Select a Folder", font=("Segoe UI", 14, "bold"),
                 bg="#1c1c28", fg="#a084f3")
label.pack(pady=(10, 5))

entry = tk.Entry(frame, font=("Segoe UI", 12), bg="#12121a", fg="white", insertbackground="white", width=60, relief="flat")
entry.pack(pady=10, padx=20, ipady=8)

def select_folder():
    path = filedialog.askdirectory()
    if path:
        entry.delete(0, tk.END)
        entry.insert(0, path)

browse_btn = tk.Button(frame, text="Browse Folders", font=("Segoe UI", 12, "bold"),
                       bg="#6a5acd", fg="white", activebackground="#7b68ee",
                       relief="flat", cursor="hand2", width=20, command=select_folder)
browse_btn.pack(pady=(0, 15))

# Status Label
status_label = tk.Label(root, text="⚠️ Always back up important files before organizing",
                        font=("Segoe UI", 12), bg="#0f0f17", fg="#777777")
status_label.pack(pady=15)

# ---------------- Actions ----------------
def start_organizing():
    target_folder = entry.get()
    if not target_folder:
        messagebox.showwarning("Warning", "Please select a folder first!")
        return
    try:
        organize_folder(target_folder)
        status_label.config(text="✅ Organization Complete!", fg="lightgreen")
    except Exception as e:
        status_label.config(text="❌ Error!", fg="red")
        messagebox.showerror("Error", str(e))

def start_deorganizing():
    target_folder = entry.get()
    if not target_folder:
        messagebox.showwarning("Warning", "Please select a folder first!")
        return
    try:
        deorganize_folder(target_folder)
        status_label.config(text="✅ De-Organization Complete!", fg="lightgreen")
    except Exception as e:
        status_label.config(text="❌ Error!", fg="red")
        messagebox.showerror("Error", str(e))

# ---------------- Button Bar ----------------
btn_frame = tk.Frame(root, bg="#0f0f17")
btn_frame.pack(pady=25)

organize_btn = tk.Button(btn_frame, text="✨ Organize", font=("Segoe UI", 12, "bold"),
                         bg="#2e8b57", fg="white", activebackground="#3cb371",
                         relief="flat", cursor="hand2", width=15, command=start_organizing)
organize_btn.pack(side="left", padx=10)

unsort_btn = tk.Button(btn_frame, text="↩️ Unsort", font=("Segoe UI", 12, "bold"),
                       bg="#ff9800", fg="white", activebackground="#ffb74d",
                       relief="flat", cursor="hand2", width=15, command=start_deorganizing)
unsort_btn.pack(side="left", padx=10)

root.mainloop()