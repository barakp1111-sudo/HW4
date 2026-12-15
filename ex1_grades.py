import os
import sys
import subprocess
from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QPushButton,
    QSpinBox,
    QTableWidget,
    QTableWidgetItem,
    QFileDialog,
    QVBoxLayout,
    QHBoxLayout,
    QHeaderView,
)
from PySide6.QtCore import Qt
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
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Select Grades File", "", "CSV Files (*.csv);;All Files (*)"
        )
        if not file_path:
            return

        self.selected_file = file_path
        self.file_lbl.setText(os.path.basename(file_path))

        self.student_ids = []
        self.original_grades = []
        self.corrected_grades = []

        with open(self.selected_file, "r") as f:
            next(f)
            for line in f:
                if line.strip():
                    student_id, grade = line.strip().split(",")
                    grade_val = int(grade)
                    self.student_ids.append(student_id)
                    self.original_grades.append(grade_val)
                    self.corrected_grades.append(grade_val)

        self.bonus_spin.setValue(0)
        self.update_table()
        self.status_lbl.setText(f"Loaded {len(self.student_ids)} students.")

    def update_table(self):
        self.table.clearContents()
        self.table.setRowCount(max(50, len(self.student_ids)))
        for row in range(len(self.student_ids)):
            id_item = QTableWidgetItem(self.student_ids[row])
            orig_item = QTableWidgetItem(str(self.original_grades[row]))
            corr_item = QTableWidgetItem(str(self.corrected_grades[row]))

            id_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            orig_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            corr_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)

            self.table.setItem(row, 0, id_item)
            self.table.setItem(row, 1, orig_item)
            self.table.setItem(row, 2, corr_item)

    def apply_bonus(self):
        if len(self.original_grades) == 0:
            return

        bonus = self.bonus_spin.value()
        self.corrected_grades = []
        for orig in self.original_grades:
            new_grade = orig + bonus
            if new_grade > 100:
                new_grade = 100
            self.corrected_grades.append(new_grade)

        self.update_table()
        self.status_lbl.setText(f"Applied +{bonus} bonus points (max 100).")

    def update_file(self):
        if self.selected_file == "":
            return

        with open(self.selected_file, "w") as f:
            f.write("ID,Grade\n")
            for i in range(len(self.student_ids)):
                f.write(f"{self.student_ids[i]},{self.corrected_grades[i]}\n")

        self.status_lbl.setText("File updated successfully.")

        if sys.platform == "win32":
            os.startfile(self.selected_file)
        elif sys.platform == "darwin":
            subprocess.run(["open", self.selected_file])
        else:
            subprocess.run(["xdg-open", self.selected_file])

    def open_about(self):
        self.about_win = AboutWindow()
        self.about_win.show()


if __name__ == "__main__":
    app = QApplication()
    win = GradesWindow()
    win.show()
    app.exec()