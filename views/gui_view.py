import tkinter as tk
from tkinter import ttk
from presenter.view import IView


class GuiView(tk.Tk, IView):
    """Окно. Само ничего не считает — только показывает."""

    def __init__(self, presenter):
        tk.Tk.__init__(self)
        self.presenter = presenter
        self.title("Список сотрудников")
        self.geometry("760x460")
        self.configure(bg="#f4f6f8")

        # --- стили ---
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TFrame", background="#f4f6f8")
        style.configure("TLabelframe", background="#f4f6f8")
        style.configure("TLabelframe.Label", background="#f4f6f8",
                        foreground="#1a3d6d", font=("Segoe UI", 10, "bold"))
        style.configure("TLabel", background="#f4f6f8", font=("Segoe UI", 10))
        style.configure("TRadiobutton", background="#f4f6f8", font=("Segoe UI", 10))
        style.configure("Accent.TButton", font=("Segoe UI", 10, "bold"))
        style.configure("Treeview", font=("Segoe UI", 10), rowheight=24)
        style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"),
                        background="#e8eef5", foreground="#1a3d6d")

        # --- заголовок ---
        header = tk.Frame(self, bg="#1a3d6d", height=48)
        header.pack(fill="x")
        header.pack_propagate(False)
        tk.Label(header, text="Список сотрудников", bg="#1a3d6d",
                 fg="white", font=("Segoe UI", 14, "bold")).pack(
            side="left", padx=16, pady=10)

        # --- контейнер ---
        body = ttk.Frame(self, padding=10)
        body.pack(fill="both", expand=True)

        # --- выбор источника ---
        source_frame = ttk.LabelFrame(body, text="Источник данных", padding=8)
        source_frame.pack(fill="x")

        self.source_var = tk.StringVar(value="file")
        ttk.Radiobutton(source_frame, text="Из файла (CSV)",
                        variable=self.source_var, value="file").pack(side="left", padx=4)
        ttk.Radiobutton(source_frame, text="Из БД (SQLite)",
                        variable=self.source_var, value="db").pack(side="left", padx=4)
        ttk.Radiobutton(source_frame, text="Большой список (5000)",
                        variable=self.source_var, value="big").pack(side="left", padx=4)

        ttk.Button(source_frame, text="Загрузить и посчитать",
                   style="Accent.TButton",
                   command=self.on_load).pack(side="right", padx=4)

        # --- прогресс ---
        self.progress = ttk.Progressbar(body, maximum=100)
        self.progress.pack(fill="x", pady=(8, 4))

        # --- статистика (наверху, под прогрессом) ---
        stats_frame = ttk.LabelFrame(body, text="Статистика", padding=8)
        stats_frame.pack(fill="x", pady=(0, 6))

        self.stats_vars = {}
        labels = [("sum", "Сумма"), ("avg", "Средняя"), ("median", "Медиана"),
                  ("max", "Max"), ("min", "Min")]
        for key, text in labels:
            cell = ttk.Frame(stats_frame)
            cell.pack(side="left", padx=10)
            ttk.Label(cell, text=text, foreground="#6b7a8c").pack(anchor="w")
            var = tk.StringVar(value="—")
            ttk.Label(cell, textvariable=var,
                      font=("Segoe UI", 11, "bold")).pack(anchor="w")
            self.stats_vars[key] = var

        add_frame = ttk.LabelFrame(body, text="Добавить сотрудника", padding=8)
        add_frame.pack(fill="x", pady=(0, 6))

        ttk.Label(add_frame, text="Тип:").pack(side="left")
        self.add_type = ttk.Combobox(add_frame, values=["Штатный", "Почасовой", "Контрактный"],
                                     width=14, state="readonly")
        self.add_type.current(0)
        self.add_type.pack(side="left", padx=4)

        ttk.Label(add_frame, text="Имя:").pack(side="left")
        self.add_name = ttk.Entry(add_frame, width=16)
        self.add_name.pack(side="left", padx=4)

        ttk.Label(add_frame, text="Ставка:").pack(side="left")
        self.add_rate = ttk.Entry(add_frame, width=10)
        self.add_rate.pack(side="left", padx=4)

        ttk.Label(add_frame, text="Часы/мес:").pack(side="left")
        self.add_extra = ttk.Entry(add_frame, width=8)
        self.add_extra.pack(side="left", padx=4)

        ttk.Button(add_frame, text="Добавить",
                   command=self.on_add).pack(side="left", padx=6)
        ttk.Button(add_frame, text="Удалить",
                   command=self.on_delete).pack(side="left", padx=6)

        # --- таблица ---
        table_frame = ttk.LabelFrame(body, text="Сотрудники", padding=6)
        table_frame.pack(fill="both", expand=True)

        columns = ("id", "name", "type", "rate", "extra", "salary")
        self.tree = ttk.Treeview(table_frame, columns=columns,
                                 show="headings", height=10)
        headings = {
            "id": ("ID", 40),
            "name": ("Имя", 120),
            "type": ("Тип", 95),
            "rate": ("Ставка", 80),
            "extra": ("Часы/мес", 80),
            "salary": ("Зарплата", 90),
        }
        for col, (text, width) in headings.items():
            self.tree.heading(col, text=text)
            self.tree.column(col, width=width, anchor="w")

        scrollbar = ttk.Scrollbar(table_frame, orient="vertical",
                                  command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def on_add(self):
        name = self.add_name.get().strip()
        rate_text = self.add_rate.get().strip()
        extra_text = self.add_extra.get().strip()

        if name == "" or rate_text == "":
            self.show_message("Заполните имя и ставку")
            return

        type_map = {"Штатный": 0, "Почасовой": 1, "Контрактный": 2}
        type_code = type_map[self.add_type.get()]
        rate = float(rate_text)
        extra = float(extra_text) if extra_text != "" else 0

        source = self.source_var.get()
        if source == "big":
            self.show_message("Добавление в большой список не поддерживается")
            return

        self.presenter.add_employee(source, type_code, name, rate, extra)
        self.add_name.delete(0, "end")
        self.add_rate.delete(0, "end")
        self.add_extra.delete(0, "end")
        
    def on_delete(self):

        selected = self.tree.selection()
        if len(selected) == 0:
            self.show_message("Выберите строку для удаления")
            return
        item = self.tree.item(selected[0])
        id_ = int(item["values"][0])
        source = self.source_var.get()
        if source == "big":
            self.show_message("Удаление из большого списка не поддерживается")
            return
        self.presenter.delete_employee(source, id_)

    def on_load(self):
        source = self.source_var.get()
        self.progress["value"] = 0
        if source == "big":
            self.presenter.show_big_list(self.presenter.get_big_datasource())
        else:
            self.presenter.show_report(self.presenter.get_datasource(source))

    # --- методы IView ---

    def ask_yes_or_no(self, question):
        return True

    def show_message(self, msg):
        self.stats_vars["sum"].set(msg)

    def show_employee_list(self, employees):
        for row in self.tree.get_children():
            self.tree.delete(row)
        for e in employees:
            self.tree.insert("", "end",
                             values=(e.id, e.name, e.type, e.rate, e.extra, e.salary))

    def show_tot_results(self, stats):
        self.stats_vars["sum"].set(str(round(stats.sum, 2)))
        self.stats_vars["avg"].set(str(round(stats.avg, 2)))
        self.stats_vars["median"].set(str(round(stats.median, 2)))
        self.stats_vars["max"].set(str(round(stats.max, 2)))
        self.stats_vars["min"].set(str(round(stats.min, 2)))

    def one_more_percent(self):
        self.progress["value"] = self.progress["value"] + 1
        self.update_idletasks()