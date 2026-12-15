import os
import numpy as np
from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QPushButton,
    QFileDialog,
    QVBoxLayout,
    QHBoxLayout,
)
from matplotlib.figure import Figure
from matplotlib.backends.backend_qtagg import (
    FigureCanvasQTAgg as FigureCanvas,
    NavigationToolbar2QT as NavigationToolbar,
)
from About import AboutWindow


class IceCreamWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.temperatures = []
        self.revenues = []
        self.selected_file = ""
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Ice Cream Sales & Revenue Analysis")
        self.setMinimumSize(760, 620)

        main_layout = QVBoxLayout()

        top_bar = QHBoxLayout()
        title_lbl = QLabel("Ice Cream Revenue vs. Temperature")
        title_lbl.setObjectName("TitleLabel")
        self.about_btn = QPushButton("About")
        self.about_btn.setObjectName("AboutButton")
        self.about_btn.clicked.connect(self.open_about)
        top_bar.addWidget(title_lbl)
        top_bar.addStretch()
        top_bar.addWidget(self.about_btn)
        main_layout.addLayout(top_bar)

        file_bar = QHBoxLayout()
        self.load_btn = QPushButton("Load Ice Cream Data")
        self.load_btn.clicked.connect(self.load_file)
        self.file_lbl = QLabel("No file selected")
        self.file_lbl.setObjectName("FileLabel")
        file_bar.addWidget(self.load_btn)
        file_bar.addWidget(self.file_lbl)
        file_bar.addStretch()
        main_layout.addLayout(file_bar)

        self.figure = Figure(figsize=(7, 5), dpi=100)
        self.canvas = FigureCanvas(self.figure)
        self.toolbar = NavigationToolbar(self.canvas, self)

        main_layout.addWidget(self.toolbar)
        main_layout.addWidget(self.canvas)

        self.status_lbl = QLabel("")
        self.status_lbl.setObjectName("StatusLabel")
        main_layout.addWidget(self.status_lbl)

        self.setLayout(main_layout)

        if os.path.exists("icecream_style.qss"):
            with open("icecream_style.qss", "r") as f:
                self.setStyleSheet(f.read())

    def load_file(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Select Ice Cream Data File", "", "CSV Files (*.csv);;All Files (*)"
        )
        if not file_path:
            return

        self.selected_file = file_path
        self.file_lbl.setText(os.path.basename(file_path))

        self.temperatures = []
        self.revenues = []

        with open(self.selected_file, "r") as f:
            next(f)
            for line in f:
                if line.strip():
                    temp, rev = line.strip().split(",")
                    self.temperatures.append(float(temp))
                    self.revenues.append(float(rev))

        self.status_lbl.setText(f"Loaded {len(self.temperatures)} data records.")
        self.plot_data()

    def plot_data(self):
        if len(self.temperatures) == 0:
            return

        self.figure.clear()
        ax = self.figure.add_subplot(1, 1, 1)

        ax.scatter(self.temperatures, self.revenues, label="Sales Data", s=1, color="#2563EB")

        x_arr = np.array(self.temperatures)
        y_arr = np.array(self.revenues)
        m, b = np.polyfit(x_arr, y_arr, 1)

        x_line = np.linspace(x_arr.min(), x_arr.max(), 100)
        y_line = m * x_line + b
        ax.plot(x_line, y_line, color="#DC2626", linewidth=2, label="Trendline")

        sign = "+" if b >= 0 else "-"
        eq_text = f"y = {m:.2f}x {sign} {abs(b):.2f}"
        ax.text(
            0.03,
            0.78,
            eq_text,
            transform=ax.transAxes,
            fontsize=11,
            fontweight="bold",
            color="#991B1B",
            bbox=dict(boxstyle="round,pad=0.4", facecolor="#FEF2F2", edgecolor="#FCA5A5"),
        )

        ax.set_xlabel("Temperature")
        ax.set_ylabel("Revenue")
        ax.set_title("Ice Cream Revenue vs. Temperature")

        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.legend(loc="upper left")

        self.canvas.draw()

    def open_about(self):
        self.about_win = AboutWindow()
        self.about_win.show()


if __name__ == "__main__":
    app = QApplication()
    win = IceCreamWindow()
    win.show()
    app.exec()