import sys
import csv
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QListWidget, QInputDialog, QMessageBox,
    QFileDialog, QTableWidget, QTableWidgetItem, QTabWidget
)


class ToDoApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ToDo App - Requirements Manager")
        self.setGeometry(200, 200, 700, 500)

        self.layout = QVBoxLayout()
        self.setLayout(self.layout)

        # Tabs
        self.tabs = QTabWidget()
        self.layout.addWidget(self.tabs)

        # --- Tab 1: Requirements Manager ---
        self.req_tab = QWidget()
        self.req_layout = QVBoxLayout()
        self.req_tab.setLayout(self.req_layout)

        # List of requirements
        self.requirement_list = QListWidget()
        self.req_layout.addWidget(self.requirement_list)

        # Buttons for requirement actions
        button_layout = QHBoxLayout()
        self.add_btn = QPushButton("Add Requirement")
        self.edit_btn = QPushButton("Edit Requirement")
        self.delete_btn = QPushButton("Delete Requirement")
        self.generate_btn = QPushButton("Generate Test Cases")
        self.export_btn = QPushButton("Export to CSV")

        button_layout.addWidget(self.add_btn)
        button_layout.addWidget(self.edit_btn)
        button_layout.addWidget(self.delete_btn)
        button_layout.addWidget(self.generate_btn)
        button_layout.addWidget(self.export_btn)

        self.req_layout.addLayout(button_layout)

        self.tabs.addTab(self.req_tab, "Requirements")

        # --- Tab 2: Test Cases Viewer ---
        self.test_tab = QWidget()
        self.test_layout = QVBoxLayout()
        self.test_tab.setLayout(self.test_layout)

        self.test_table = QTableWidget()
        self.test_table.setColumnCount(4)
        self.test_table.setHorizontalHeaderLabels(
            ["Requirement ID", "Requirement", "Test Case ID", "Test Case Description"]
        )
        self.test_layout.addWidget(self.test_table)

        self.tabs.addTab(self.test_tab, "Test Cases")

        # Connect buttons
        self.add_btn.clicked.connect(self.add_requirement)
        self.edit_btn.clicked.connect(self.edit_requirement)
        self.delete_btn.clicked.connect(self.delete_requirement)
        self.generate_btn.clicked.connect(self.generate_test_cases)
        self.export_btn.clicked.connect(self.export_to_csv)

    def add_requirement(self):
        text, ok = QInputDialog.getText(self, "Add Requirement", "Enter new requirement:")
        if ok and text.strip():
            self.requirement_list.addItem(text.strip())

    def edit_requirement(self):
        selected = self.requirement_list.currentRow()
        if selected >= 0:
            current_text = self.requirement_list.item(selected).text()
            text, ok = QInputDialog.getText(self, "Edit Requirement", "Update requirement:", text=current_text)
            if ok and text.strip():
                self.requirement_list.item(selected).setText(text.strip())
        else:
            QMessageBox.warning(self, "Warning", "Please select a requirement to edit.")

    def delete_requirement(self):
        selected = self.requirement_list.currentRow()
        if selected >= 0:
            self.requirement_list.takeItem(selected)
        else:
            QMessageBox.warning(self, "Warning", "Please select a requirement to delete.")

    def generate_test_cases(self):
        if self.requirement_list.count() == 0:
            QMessageBox.warning(self, "Warning", "No requirements to generate test cases.")
            return

        test_cases = []
        self.test_table.setRowCount(0)  # Clear old cases

        for i in range(self.requirement_list.count()):
            req = self.requirement_list.item(i).text()

            # Generate 3 test cases per requirement
            tc1 = f"Verify that '{req}' can be successfully executed."
            tc2 = f"Verify system behavior when '{req}' fails or is invalid."
            tc3 = f"Verify edge cases for '{req}' (empty input, duplicates, limits)."

            cases = [
                (f"Requirement {i+1}", req, f"Test Case {i+1}.1", tc1),
                (f"Requirement {i+1}", req, f"Test Case {i+1}.2", tc2),
                (f"Requirement {i+1}", req, f"Test Case {i+1}.3", tc3)
            ]

            test_cases.extend(cases)

        # Populate table in Test Cases tab
        self.test_table.setRowCount(len(test_cases))
        for row, case in enumerate(test_cases):
            for col, value in enumerate(case):
                self.test_table.setItem(row, col, QTableWidgetItem(value))

        QMessageBox.information(self, "Generated", f"{len(test_cases)} test cases generated.")
        return test_cases

    def export_to_csv(self):
        test_cases = self.generate_test_cases()
        if not test_cases:
            return

        path, _ = QFileDialog.getSaveFileName(self, "Save Test Cases", "", "CSV Files (*.csv)")
        if path:
            try:
                with open(path, "w", newline="", encoding="utf-8") as f:
                    writer = csv.writer(f)
                    writer.writerow(["Requirement ID", "Requirement", "Test Case ID", "Test Case Description"])
                    writer.writerows(test_cases)
                QMessageBox.information(self, "Success", f"Test cases exported to {path}")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Could not save file: {e}")


def main():
    app = QApplication(sys.argv)
    window = ToDoApp()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
