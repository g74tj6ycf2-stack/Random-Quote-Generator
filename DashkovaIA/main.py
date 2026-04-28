import tkinter as tk
from tkinter import ttk, messagebox
import random
import json
import os
from datetime import datetime

# ------------------- Файлы данных -------------------
QUOTES_FILE = "quotes.json"
HISTORY_FILE = "history.json"

# ------------------- Загрузка и сохранение -------------------
def load_quotes():
    if not os.path.exists(QUOTES_FILE):
        default_quotes = [
            {"text": "Будь изменением, которое ты хочешь видеть в мире.", "author": "Махатма Ганди", "topic": "Мотивация"},
            {"text": "Жизнь — это то, что с тобой происходит, пока ты строишь планы.", "author": "Джон Леннон", "topic": "Жизнь"},
            {"text": "Сложно в учении — легко в бою.", "author": "Александр Суворов", "topic": "Учеба"},
            {"text": "Я мыслю, следовательно, существую.", "author": "Рене Декарт", "topic": "Философия"},
            {"text": "Не бойтесь делать то, что не умеете. Помните, ковчег построил любитель, профессионалы построили Титаник.", "author": "Неизвестный", "topic": "Мотивация"},
        ]
        save_quotes(default_quotes)
        return default_quotes
    with open(QUOTES_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_quotes(quotes):
    with open(QUOTES_FILE, "w", encoding="utf-8") as f:
        json.dump(quotes, f, ensure_ascii=False, indent=4)

def load_history():
    if not os.path.exists(HISTORY_FILE):
        return []
    with open(HISTORY_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_history(history):
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(history, f, ensure_ascii=False, indent=4)

# ------------------- Основное приложение -------------------
class QuoteGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("Random Quote Generator")
        self.root.geometry("700x550")

        self.quotes = load_quotes()
        self.history = load_history()

        # Виджеты
        self.create_widgets()
        self.update_filters()

    def create_widgets(self):
        # Отображение цитаты
        self.quote_label = tk.Label(self.root, text="Нажмите кнопку для генерации", wraplength=600, font=("Arial", 12), justify="center")
        self.quote_label.pack(pady=20)

        # Кнопка генерации
        tk.Button(self.root, text="Сгенерировать цитату", command=self.generate_quote, font=("Arial", 10), bg="lightblue").pack(pady=10)

        # Фильтры
        filter_frame = tk.Frame(self.root)
        filter_frame.pack(pady=10)

        tk.Label(filter_frame, text="Фильтр по автору:").grid(row=0, column=0, padx=5)
        self.author_filter = ttk.Combobox(filter_frame, values=[], width=20)
        self.author_filter.grid(row=0, column=1, padx=5)
        self.author_filter.bind("<<ComboboxSelected>>", self.on_filter_change)

        tk.Label(filter_frame, text="Фильтр по теме:").grid(row=0, column=2, padx=5)
        self.topic_filter = ttk.Combobox(filter_frame, values=[], width=20)
        self.topic_filter.grid(row=0, column=3, padx=5)
        self.topic_filter.bind("<<ComboboxSelected>>", self.on_filter_change)

        # История
        tk.Label(self.root, text="История цитат:", font=("Arial", 10, "bold")).pack(pady=(10,0))
        self.history_listbox = tk.Listbox(self.root, height=12, width=80)
        self.history_listbox.pack(pady=5, padx=10, fill=tk.BOTH, expand=True)

        # Добавление новой цитаты
        add_frame = tk.LabelFrame(self.root, text="Добавить новую цитату", padx=5, pady=5)
        add_frame.pack(pady=10, fill="x", padx=10)

        tk.Label(add_frame, text="Текст:").grid(row=0, column=0, sticky="e")
        self.new_text = tk.Entry(add_frame, width=50)
        self.new_text.grid(row=0, column=1, padx=5)

        tk.Label(add_frame, text="Автор:").grid(row=1, column=0, sticky="e")
        self.new_author = tk.Entry(add_frame, width=30)
        self.new_author.grid(row=1, column=1, padx=5, sticky="w")

        tk.Label(add_frame, text="Тема:").grid(row=2, column=0, sticky="e")
        self.new_topic = tk.Entry(add_frame, width=20)
        self.new_topic.grid(row=2, column=1, padx=5, sticky="w")

        tk.Button(add_frame, text="Добавить цитату", command=self.add_quote, bg="lightgreen").grid(row=3, column=0, columnspan=2, pady=5)

    def update_filters(self):
        authors = sorted(set(q["author"] for q in self.quotes))
        topics = sorted(set(q["topic"] for q in self.quotes))
        self.author_filter["values"] = ["Все"] + authors
        self.topic_filter["values"] = ["Все"] + topics
        self.author_filter.set("Все")
        self.topic_filter.set("Все")

    def on_filter_change(self, event=None):
        # Обновление списка отображаемых цитат или генерация с учётом фильтра
        pass  # Фильтрация применяется при генерации

    def get_filtered_quotes(self):
        author = self.author_filter.get()
        topic = self.topic_filter.get()
        filtered = self.quotes
        if author != "Все":
            filtered = [q for q in filtered if q["author"] == author]
        if topic != "Все":
            filtered = [q for q in filtered if q["topic"] == topic]
        return filtered

    def generate_quote(self):
        filtered = self.get_filtered_quotes()
        if not filtered:
            messagebox.showwarning("Нет цитат", "Нет цитат, соответствующих фильтрам.")
            return
        quote = random.choice(filtered)
        display_text = f'"{quote["text"]}"\n\n— {quote["author"]} (Тема: {quote["topic"]})'
        self.quote_label.config(text=display_text)

        # Добавляем в историю
        self.history.append({
            "text": quote["text"],
            "author": quote["author"],
            "topic": quote["topic"],
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })
        save_history(self.history)
        self.update_history_display()

    def update_history_display(self):
        self.history_listbox.delete(0, tk.END)
        for entry in self.history[-20:]:  # показать последние 20
            self.history_listbox.insert(tk.END, f'{entry["timestamp"]} — {entry["author"]}: "{entry["text"][:50]}..."')

    def add_quote(self):
        text = self.new_text.get().strip()
        author = self.new_author.get().strip()
        topic = self.new_topic.get().strip()
        if not text or not author or not topic:
            messagebox.showerror("Ошибка", "Все поля (текст, автор, тема) должны быть заполнены!")
            return
        new_quote = {"text": text, "author": author, "topic": topic}
        self.quotes.append(new_quote)
        save_quotes(self.quotes)
        self.update_filters()
        self.new_text.delete(0, tk.END)
        self.new_author.delete(0, tk.END)
        self.new_topic.delete(0, tk.END)
        messagebox.showinfo("Успех", "Цитата добавлена!")

# ------------------- Запуск -------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = QuoteGenerator(root)
    root.mainloop()