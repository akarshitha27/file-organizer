import requests
from bs4 import BeautifulSoup
import tkinter as tk
from tkinter import messagebox

URL = "https://quotes.toscrape.com/"

# -------- Scraping Function --------
def scrape_quotes():
    try:
        response = requests.get(URL)
        soup = BeautifulSoup(response.text, "html.parser")

        quotes = soup.find_all("span", class_="text")
        authors = soup.find_all("small", class_="author")

        results = ""
        for i in range(5):  # show first 5 quotes
            results += f"“{quotes[i].text}” — {authors[i].text}\n\n"

        result_label.config(text=results, fg="white")
    except Exception as e:
        messagebox.showerror("Error", str(e))

# -------- GUI Setup --------
root = tk.Tk()
root.title("Quotes Scraper")
root.geometry("600x400")
root.configure(bg="#1e1e2e")

title = tk.Label(root, text="📝 Quotes Scraper", font=("Segoe UI", 16, "bold"),
                 bg="#1e1e2e", fg="white")
title.pack(pady=10)

btn = tk.Button(root, text="Fetch Quotes", font=("Segoe UI", 11, "bold"),
                bg="#3b82f6", fg="white", relief="flat", padx=10, pady=5,
                command=scrape_quotes)
btn.pack(pady=10)

result_label = tk.Label(root, text="Click 'Fetch Quotes' to see quotes...",
                        font=("Segoe UI", 11), bg="#1e1e2e", fg="#9ca3af", justify="left", wraplength=550)
result_label.pack(pady=20)

footer = tk.Label(root, text="Data scraped from quotes.toscrape.com",
                  font=("Segoe UI", 8), bg="#1e1e2e", fg="#6b7280")
footer.pack(side="bottom", pady=5)

root.mainloop()