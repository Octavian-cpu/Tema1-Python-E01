import os
import tkinter as tk
from tkinter import ttk
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk

# Datele studentului
PRENUME = "Mihai-Octavian"
NUME = "Neagu"
X = len(PRENUME)  # 14 caractere (inclusiv cratima)
Y = len(NUME)     # 5 caractere
# X % 6 = 14 % 6 = 2 -> culori: rosu, albastru | marker: stea ('*')


class DataVisualizerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Tema 1 - Problema 2 | Vizualizare Date CSV (Neagu Mihai-Octavian)")
        self.root.geometry("980x680")

        csv_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data.csv")
        self.df = pd.read_csv(csv_path)

        # Bara superioara cu butoane de selectie a graficului
        control_frame = ttk.Frame(self.root, padding=10)
        control_frame.pack(side=tk.TOP, fill=tk.X)

        ttk.Button(
            control_frame,
            text="1. Toate valorile (4 coloane)",
            command=self.plot_all,
        ).pack(side=tk.LEFT, padx=5)

        ttk.Button(
            control_frame,
            text=f"2. Primele X={X} valori (Durata, Puls, Calorii)",
            command=self.plot_first_x,
        ).pack(side=tk.LEFT, padx=5)

        ttk.Button(
            control_frame,
            text=f"3. Ultimele Y={Y} valori (Durata & Puls - rosu/albastru, stea)",
            command=self.plot_last_y,
        ).pack(side=tk.LEFT, padx=5)

        # Zona pentru graficul Matplotlib
        self.plot_frame = ttk.Frame(self.root)
        self.plot_frame.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

        self.fig, self.ax = plt.subplots(figsize=(9, 5), dpi=100)
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.plot_frame)
        self.toolbar = NavigationToolbar2Tk(self.canvas, self.plot_frame)
        self.toolbar.update()
        self.canvas.get_tk_widget().pack(side=tk.TOP, fill=tk.BOTH, expand=True)

        # Afisare implicita la pornire
        self.plot_all()

    def plot_all(self):
        self.ax.clear()
        for col in ["Durata", "Puls", "MaxPuls", "Calorii"]:
            self.ax.plot(self.df.index, self.df[col], label=col)
        self.ax.set_title("1. Toate valorile (Durata, Puls, MaxPuls, Calorii)")
        self.ax.set_xlabel("Index inregistrare")
        self.ax.set_ylabel("Valoare")
        self.ax.legend()
        self.ax.grid(True)
        self.canvas.draw()

    def plot_first_x(self):
        self.ax.clear()
        primele_x = self.df[["Durata", "Puls", "Calorii"]].head(X)
        for col in ["Durata", "Puls", "Calorii"]:
            self.ax.plot(primele_x.index, primele_x[col], marker="o", label=col)
        self.ax.set_title(f"2. Primele X={X} valori (Durata, Puls, Calorii)")
        self.ax.set_xlabel("Index inregistrare")
        self.ax.set_ylabel("Valoare")
        self.ax.legend()
        self.ax.grid(True)
        self.canvas.draw()

    def plot_last_y(self):
        self.ax.clear()
        ultimele_y = self.df[["Durata", "Puls"]].tail(Y)
        self.ax.plot(
            ultimele_y.index,
            ultimele_y["Durata"],
            color="red",
            marker="*",
            markersize=10,
            label="Durata",
        )
        self.ax.plot(
            ultimele_y.index,
            ultimele_y["Puls"],
            color="blue",
            marker="*",
            markersize=10,
            label="Puls",
        )
        self.ax.set_title(f"3. Ultimele Y={Y} valori (Durata - rosu, Puls - albastru, marker stea)")
        self.ax.set_xlabel("Index inregistrare")
        self.ax.set_ylabel("Valoare")
        self.ax.legend()
        self.ax.grid(True)
        self.canvas.draw()


if __name__ == "__main__":
    root = tk.Tk()
    app = DataVisualizerApp(root)
    root.mainloop()