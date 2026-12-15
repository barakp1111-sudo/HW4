import os
from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QPushButton,
    QSpinBox,
    QTableWidget,
    QFileDialog,
    QVBoxLayout,
    QHBoxLayout,
    QHeaderView,
)
from About import AboutWindow


class GradesWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.student_ids = []
        self.original_grades = []
        self.corrected_grades = []
        self.selected_file = ""
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Grades Bonus Manager")
        self.setMinimumSize(620, 560)

        main_layout = QVBoxLayout()

        top_bar = QHBoxLayout()
        title_lbl = QLabel("Student Grades Updater")
        title_lbl.setObjectName("TitleLabel")
        self.about_btn = QPushButton("About")
        self.about_btn.setObjectName("AboutButton")
        self.about_btn.clicked.connect(self.open_about)
        top_bar.addWidget(title_lbl)
        top_bar.addStretch()
        top_bar.addWidget(self.about_btn)
        main_layout.addLayout(top_bar)

        file_bar = QHBoxLayout()
        self.load_btn = QPushButton("Load Grades File")
        self.load_btn.clicked.connect(self.load_file)
        self.file_lbl = QLabel("No file selected")
        self.file_lbl.setObjectName("FileLabel")
        file_bar.addWidget(self.load_btn)
        file_bar.addWidget(self.file_lbl)
        file_bar.addStretch()
        main_layout.addLayout(file_bar)

        self.table = QTableWidget(50, 3)
        self.table.setHorizontalHeaderLabels(["ID", "Original Grades", "Corrected Grades"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        main_layout.addWidget(self.table)

        action_bar = QHBoxLayout()
        bonus_lbl = QLabel("Bonus Points (Press Enter):")
        self.bonus_spin = QSpinBox()
        self.bonus_spin.setRange(0, 100)
        self.bonus_spin.lineEdit().returnPressed.connect(self.apply_bonus)

        self.update_btn = QPushButton("Update File")
        self.update_btn.setObjectName("UpdateButton")
        self.update_btn.clicked.connect(self.update_file)

        action_bar.addWidget(bonus_lbl)
        action_bar.addWidget(self.bonus_spin)
        action_bar.addStretch()
        action_bar.addWidget(self.update_btn)
        main_layout.addLayout(action_bar)

        self.status_lbl = QLabel("")
        self.status_lbl.setObjectName("StatusLabel")
        main_layout.addWidget(self.status_lbl)

        self.setLayout(main_layout)

        if os.path.exists("grades_style.qss"):
            with open("grades_style.qss", "r") as f:
                self.setStyleSheet(f.read())

    def load_file(self):
        pass

    def apply_bonus(self):
        pass

    def update_file(self):
        pass

    def open_about(self):
        self.about_win = AboutWindow()
        self.about_win.show()


if __name__ == "__main__":
    app = QApplication()
    win = GradesWindow()
    win.show()
    app.exec()