import tkinter as tk
from tkinter import ttk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

from core.analyzer import URLAnalyzer
from core.file_handler import FileHandler
from core.report import RiskReport


class SafetyClickAnalyzerApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Safety Click Analyzer Dashboard")
        self.root.geometry("800x600")

        self.url_var = tk.StringVar()

        # --- Top frame (URL input) ---
        frame = ttk.Frame(self.root, padding=10)
        frame.pack(fill="x")

        ttk.Label(frame, text="Enter URL:").pack(side="left")
        self.url_entry = ttk.Entry(frame, textvariable=self.url_var, width=50)
        self.url_entry.pack(side="left", padx=5)

        ttk.Button(frame, text="Analyse", command=self.analyze_url).pack(side="left")

        # --- Results Text ---
        self.results_box = tk.Text(self.root, height=10, wrap="word", state="disabled")
        self.results_box.pack(fill="x", padx=10, pady=10)

        # --- Risk Bar (horizontal gauge) ---
        self.fig, self.ax = plt.subplots(figsize=(7, 2))
        self.fig.set_facecolor("white")
        self.ax.set_facecolor("white")

        self.bar_canvas = FigureCanvasTkAgg(self.fig, master=self.root)
        self.bar_canvas.get_tk_widget().pack(pady=10)

        self.init_bar()  # default bar

        # --- Recent Analyses ---
        ttk.Label(self.root, text="Recent Analyses:").pack(anchor="w", padx=10)
        self.recent_list = tk.Listbox(self.root, height=5)
        self.recent_list.pack(fill="x", padx=10, pady=5)

        self.file_handler = FileHandler("data/logs.txt")
        self.load_recent()

    # --- Draw Risk Bar ---
    def init_bar(self, risk_percentage=0, risk_level="LOW RISK"):
        self.ax.clear()

        # Draw 3 zones: Low, Medium, High
        self.ax.barh([0], [40], color="green", height=0.5, align="center")
        self.ax.barh([0], [30], left=40, color="yellow", height=0.5, align="center")
        self.ax.barh([0], [30], left=70, color="red", height=0.5, align="center")

        # Labels for risk zones
        self.ax.text(20, 0.6, "LOW", ha="center", fontsize=10, fontweight="bold", color="green")
        self.ax.text(55, 0.6, "MEDIUM", ha="center", fontsize=10, fontweight="bold", color="orange")
        self.ax.text(85, 0.6, "HIGH", ha="center", fontsize=10, fontweight="bold", color="red")

        # Risk percentage text
        self.ax.text(risk_percentage, -0.9, f"{risk_percentage}% - {risk_level}",
                     ha="center", fontsize=12, fontweight="bold")

        # Draw triangular pointer
        pointer_width = 2
        triangle = Polygon([
            (risk_percentage, 0.3),    # top point
            (risk_percentage - pointer_width, 0.8),  # left corner
            (risk_percentage + pointer_width, 0.8)   # right corner
        ], closed=True, color="black")
        self.ax.add_patch(triangle)

        # Axis settings
        self.ax.set_xlim(0, 100)
        self.ax.set_yticks([])
        self.ax.set_xticks([0, 25, 50, 75, 100])
        self.ax.set_xlabel("Risk Percentage (%)")

        self.bar_canvas.draw()

    # --- Analyse URL ---
    def analyze_url(self):
        url = self.url_var.get().strip()
        if not url:
            return

        analyzer = URLAnalyzer("data/blacklist.txt")
        results = analyzer.analyze(url)

        # Generate report
        report = RiskReport(url, results)
        report_text = report.generate_text()
        risk_level = report.calculate_risk()

        # Save to logs
        self.file_handler.append(url)

        # Update results box
        self.results_box.config(state="normal")
        self.results_box.delete("1.0", tk.END)
        self.results_box.insert(tk.END, report_text)
        self.results_box.config(state="disabled")

        # Update recent
        self.load_recent()

        # Calculate risk percentage
        score = 0
        if results["keyword"]:
            score += 1
        if results["blacklist"]:
            score += 2
        if not results["ssl"]:
            score += 1

        risk_percentage = int((score / 4) * 100)

        # Update bar with percentage + label
        self.init_bar(risk_percentage, risk_level)

    # --- Load last 5 URLs ---
    def load_recent(self):
        self.recent_list.delete(0, tk.END)
        urls = self.file_handler.read_last(5)
        for u in urls:
            self.recent_list.insert(tk.END, u)

    # --- Run the app ---
    def run(self):
        self.root.mainloop()
