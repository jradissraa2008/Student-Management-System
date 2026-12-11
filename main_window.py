"""
Main Window for Student Management System.
Built with PyQt5 – modern sidebar navigation + stacked pages.
"""

import sys
from datetime import datetime
from typing import Optional, Dict, Any

from PyQt5.QtCore import Qt, QDate, QSize
from PyQt5.QtGui import QFont, QIcon, QColor, QPalette
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QFrame, QStackedWidget, QLineEdit, QComboBox,
    QDateEdit, QSpinBox, QTextEdit, QTableWidget, QTableWidgetItem,
    QHeaderView, QMessageBox, QFormLayout, QGridLayout, QSpacerItem,
    QSizePolicy, QAbstractItemView, QDialog, QDialogButtonBox
)

from database import Database


class StudentFormDialog(QDialog):
    """Modal dialog for adding or editing a student."""

    def __init__(self, parent=None, student_data: Optional[Dict] = None):
        super().__init__(parent)
        self.student_data = student_data
        self.is_edit = student_data is not None
        self.setWindowTitle("Edit Student" if self.is_edit else "Add New Student")
        self.setMinimumWidth(520)
        self.setModal(True)
        self._build_ui()
        if self.is_edit:
            self._populate_fields()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setSpacing(16)
        layout.setContentsMargins(24, 24, 24, 24)

        title = QLabel("Edit Student Record" if self.is_edit else "Add New Student")
        title.setStyleSheet("font-size: 18px; font-weight: 600; color: #0f172a;")
        layout.addWidget(title)

        form = QFormLayout()
        form.setSpacing(12)
        form.setLabelAlignment(Qt.AlignRight)

        # Student ID
        self.student_id_edit = QLineEdit()
        self.student_id_edit.setPlaceholderText("e.g. STU2024001")
        form.addRow("Student ID *", self.student_id_edit)

        # Name
        name_row = QHBoxLayout()
        self.first_name_edit = QLineEdit()
        self.first_name_edit.setPlaceholderText("First name")
        self.last_name_edit = QLineEdit()
        self.last_name_edit.setPlaceholderText("Last name")
        name_row.addWidget(self.first_name_edit)
        name_row.addWidget(self.last_name_edit)
        form.addRow("Full Name *", name_row)

        # Email & Phone
        contact_row = QHBoxLayout()
        self.email_edit = QLineEdit()
        self.email_edit.setPlaceholderText("email@example.com")
        self.phone_edit = QLineEdit()
        self.phone_edit.setPlaceholderText("+216 XX XXX XXX")
        contact_row.addWidget(self.email_edit)
        contact_row.addWidget(self.phone_edit)
        form.addRow("Email / Phone", contact_row)

        # DOB & Gender
        personal_row = QHBoxLayout()
        self.dob_edit = QDateEdit()
        self.dob_edit.setCalendarPopup(True)
        self.dob_edit.setDisplayFormat("yyyy-MM-dd")
        self.dob_edit.setDate(QDate(2000, 1, 1))
        self.dob_edit.setMaximumDate(QDate.currentDate())
        self.gender_combo = QComboBox()
        self.gender_combo.addItems(["", "Male", "Female", "Other"])
        personal_row.addWidget(self.dob_edit)
        personal_row.addWidget(self.gender_combo)
        form.addRow("DOB / Gender", personal_row)

        # Address
        self.address_edit = QTextEdit()
        self.address_edit.setPlaceholderText("Full address")
        self.address_edit.setMaximumHeight(70)
        form.addRow("Address", self.address_edit)

        # Enrollment & Program
        academic_row = QHBoxLayout()
        self.enroll_edit = QDateEdit()
        self.enroll_edit.setCalendarPopup(True)
        self.enroll_edit.setDisplayFormat("yyyy-MM-dd")
        self.enroll_edit.setDate(QDate.currentDate())
        self.program_edit = QLineEdit()
        self.program_edit.setPlaceholderText("e.g. Computer Science")
        academic_row.addWidget(self.enroll_edit)
        academic_row.addWidget(self.program_edit)
        form.addRow("Enrollment / Program", academic_row)

        # Year & Status
        year_status_row = QHBoxLayout()
        self.year_spin = QSpinBox()
        self.year_spin.setRange(1, 6)
        self.year_spin.setValue(1)
        self.status_combo = QComboBox()
        self.status_combo.addItems(["Active", "Inactive", "Graduated", "Suspended"])
        year_status_row.addWidget(self.year_spin)
        year_status_row.addWidget(self.status_combo)
        form.addRow("Year Level / Status", year_status_row)

        layout.addLayout(form)

        # Buttons
        btn_box = QDialogButtonBox(QDialogButtonBox.Save | QDialogButtonBox.Cancel)
        btn_box.accepted.connect(self.accept)
        btn_box.rejected.connect(self.reject)

        # Style the buttons
        save_btn = btn_box.button(QDialogButtonBox.Save)
        save_btn.setObjectName("primaryBtn")
        save_btn.setText("Save Student")
        cancel_btn = btn_box.button(QDialogButtonBox.Cancel)
        cancel_btn.setObjectName("secondaryBtn")

        layout.addWidget(btn_box)

    def _populate_fields(self):
        d = self.student_data
        self.student_id_edit.setText(d.get("student_id", ""))
        self.first_name_edit.setText(d.get("first_name", ""))
        self.last_name_edit.setText(d.get("last_name", ""))
        self.email_edit.setText(d.get("email") or "")
        self.phone_edit.setText(d.get("phone") or "")
        if d.get("date_of_birth"):
            self.dob_edit.setDate(QDate.fromString(d["date_of_birth"], "yyyy-MM-dd"))
        gender = d.get("gender") or ""
        idx = self.gender_combo.findText(gender)
        if idx >= 0:
            self.gender_combo.setCurrentIndex(idx)
        self.address_edit.setPlainText(d.get("address") or "")
        if d.get("enrollment_date"):
            self.enroll_edit.setDate(QDate.fromString(d["enrollment_date"], "yyyy-MM-dd"))
        self.program_edit.setText(d.get("program") or "")
        self.year_spin.setValue(d.get("year_level") or 1)
        status = d.get("status") or "Active"
        idx = self.status_combo.findText(status)
        if idx >= 0:
            self.status_combo.setCurrentIndex(idx)

    def get_data(self) -> Dict[str, Any]:
        return {
            "student_id": self.student_id_edit.text().strip(),
            "first_name": self.first_name_edit.text().strip(),
            "last_name": self.last_name_edit.text().strip(),
            "email": self.email_edit.text().strip(),
            "phone": self.phone_edit.text().strip(),
            "date_of_birth": self.dob_edit.date().toString("yyyy-MM-dd"),
            "gender": self.gender_combo.currentText(),
            "address": self.address_edit.toPlainText().strip(),
            "enrollment_date": self.enroll_edit.date().toString("yyyy-MM-dd"),
            "program": self.program_edit.text().strip(),
            "year_level": self.year_spin.value(),
            "status": self.status_combo.currentText(),
        }


class MainWindow(QMainWindow):
    """Main application window with sidebar navigation."""

    def __init__(self):
        super().__init__()
        self.db = Database()
        self.current_page = "dashboard"
        self.setWindowTitle("Student Management System")
        self.setMinimumSize(1100, 700)
        self.resize(1280, 800)

        self._load_styles()
        self._build_ui()
        self._connect_signals()
        self.show_page("dashboard")
        self.refresh_all()

    def _load_styles(self):
        try:
            with open("styles/style.qss", "r", encoding="utf-8") as f:
                self.setStyleSheet(f.read())
        except FileNotFoundError:
            # Fallback minimal style
            self.setStyleSheet("QMainWindow { background: #f0f2f5; }")

    def _build_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QHBoxLayout(central)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # ===== SIDEBAR =====
        self.sidebar = QFrame()
        self.sidebar.setObjectName("sidebar")
        sidebar_layout = QVBoxLayout(self.sidebar)
        sidebar_layout.setContentsMargins(0, 0, 0, 0)
        sidebar_layout.setSpacing(0)

        # App branding
        title = QLabel("🎓 StudentMS")
        title.setObjectName("appTitle")
        subtitle = QLabel("Management System")
        subtitle.setObjectName("appSubtitle")
        sidebar_layout.addWidget(title)
        sidebar_layout.addWidget(subtitle)

        # Navigation buttons
        self.nav_buttons = {}
        nav_items = [
            ("dashboard", "📊  Dashboard"),
            ("students", "👥  All Students"),
            ("add", "➕  Add Student"),
        ]

        for key, text in nav_items:
            btn = QPushButton(text)
            btn.setCheckable(True)
            btn.setCursor(Qt.PointingHandCursor)
            self.nav_buttons[key] = btn
            sidebar_layout.addWidget(btn)

        sidebar_layout.addStretch()

        # Footer
        version = QLabel("v1.0.0  •  SQLite")
        version.setStyleSheet("color: #64748b; font-size: 11px; padding: 16px;")
        version.setAlignment(Qt.AlignCenter)
        sidebar_layout.addWidget(version)

        main_layout.addWidget(self.sidebar)

        # ===== CONTENT AREA =====
        content = QWidget()
        content.setObjectName("contentArea")
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(0, 0, 0, 0)
        content_layout.setSpacing(0)

        # Top bar
        self.top_bar = QFrame()
        self.top_bar.setObjectName("topBar")
        top_layout = QHBoxLayout(self.top_bar)
        top_layout.setContentsMargins(24, 0, 24, 0)

        self.page_title = QLabel("Dashboard")
        self.page_title.setObjectName("pageTitle")
        top_layout.addWidget(self.page_title)
        top_layout.addStretch()

        self.search_box = QLineEdit()
        self.search_box.setObjectName("searchBox")
        self.search_box.setPlaceholderText("🔍  Search by name or ID...")
        self.search_box.setClearButtonEnabled(True)
        top_layout.addWidget(self.search_box)

        content_layout.addWidget(self.top_bar)

        # Stacked pages
        self.stack = QStackedWidget()
        content_layout.addWidget(self.stack)

        # Build pages
        self._build_dashboard_page()
        self._build_students_page()
        self._build_add_page()  # placeholder – we use dialog for add/edit

        main_layout.addWidget(content)

    def _build_dashboard_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(20)

        # Stats cards
        cards_layout = QHBoxLayout()
        cards_layout.setSpacing(16)

        self.stat_total = self._create_stat_card("Total Students", "0", "#3b82f6")
        self.stat_active = self._create_stat_card("Active", "0", "#22c55e")
        self.stat_inactive = self._create_stat_card("Inactive", "0", "#f59e0b")
        self.stat_graduated = self._create_stat_card("Graduated", "0", "#8b5cf6")

        cards_layout.addWidget(self.stat_total)
        cards_layout.addWidget(self.stat_active)
        cards_layout.addWidget(self.stat_inactive)
        cards_layout.addWidget(self.stat_graduated)
        layout.addLayout(cards_layout)

        # Recent / info section
        info_frame = QFrame()
        info_frame.setObjectName("card")
        info_frame.setStyleSheet(
            "QFrame#card { background: white; border-radius: 12px; border: 1px solid #e2e8f0; }"
        )
        info_layout = QVBoxLayout(info_frame)
        info_layout.setContentsMargins(20, 20, 20, 20)

        header = QLabel("Quick Overview")
        header.setStyleSheet("font-size: 16px; font-weight: 600; color: #0f172a;")
        info_layout.addWidget(header)

        self.overview_label = QLabel(
            "Welcome to the Student Management System.\n"
            "Use the sidebar to navigate between Dashboard, Student List, and Add Student."
        )
        self.overview_label.setStyleSheet("color: #64748b; font-size: 13px; line-height: 1.5;")
        self.overview_label.setWordWrap(True)
        info_layout.addWidget(self.overview_label)

        # Program breakdown
        self.program_label = QLabel("")
        self.program_label.setStyleSheet("color: #475569; font-size: 13px; margin-top: 12px;")
        self.program_label.setWordWrap(True)
        info_layout.addWidget(self.program_label)

        layout.addWidget(info_frame)
        layout.addStretch()

        self.stack.addWidget(page)  # index 0

    def _create_stat_card(self, title: str, value: str, accent: str) -> QFrame:
        card = QFrame()
        card.setObjectName("card")
        card.setStyleSheet(
            f"""
            QFrame#card {{
                background: white;
                border-radius: 12px;
                border: 1px solid #e2e8f0;
                border-left: 4px solid {accent};
            }}
            """
        )
        card.setMinimumHeight(110)
        layout = QVBoxLayout(card)
        layout.setContentsMargins(20, 16, 20, 16)

        title_lbl = QLabel(title)
        title_lbl.setStyleSheet("font-size: 13px; color: #64748b; font-weight: 500;")
        value_lbl = QLabel(value)
        value_lbl.setObjectName("value")
        value_lbl.setStyleSheet("font-size: 28px; font-weight: 700; color: #0f172a;")
        layout.addWidget(title_lbl)
        layout.addWidget(value_lbl)
        layout.addStretch()
        return card

    def _build_students_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(24, 20, 24, 24)
        layout.setSpacing(12)

        # Toolbar
        toolbar = QHBoxLayout()
        self.refresh_btn = QPushButton("↻  Refresh")
        self.refresh_btn.setObjectName("secondaryBtn")
        self.refresh_btn.setCursor(Qt.PointingHandCursor)

        self.add_btn = QPushButton("＋  Add Student")
        self.add_btn.setObjectName("primaryBtn")
        self.add_btn.setCursor(Qt.PointingHandCursor)

        self.edit_btn = QPushButton("✎  Edit")
        self.edit_btn.setObjectName("secondaryBtn")
        self.edit_btn.setCursor(Qt.PointingHandCursor)
        self.edit_btn.setEnabled(False)

        self.delete_btn = QPushButton("🗑  Delete")
        self.delete_btn.setObjectName("dangerBtn")
        self.delete_btn.setCursor(Qt.PointingHandCursor)
        self.delete_btn.setEnabled(False)

        toolbar.addWidget(self.refresh_btn)
        toolbar.addStretch()
        toolbar.addWidget(self.edit_btn)
        toolbar.addWidget(self.delete_btn)
        toolbar.addWidget(self.add_btn)
        layout.addLayout(toolbar)

        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(9)
        self.table.setHorizontalHeaderLabels([
            "ID", "Student ID", "First Name", "Last Name",
            "Email", "Program", "Year", "Status", "Actions"
        ])
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setSelectionMode(QAbstractItemView.SingleSelection)
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.table.setAlternatingRowColors(True)
        self.table.verticalHeader().setVisible(False)
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Interactive)
        self.table.setColumnHidden(0, True)  # hide internal pk
        self.table.setColumnWidth(1, 120)
        self.table.setColumnWidth(2, 120)
        self.table.setColumnWidth(3, 120)
        self.table.setColumnWidth(4, 180)
        self.table.setColumnWidth(5, 140)
        self.table.setColumnWidth(6, 60)
        self.table.setColumnWidth(7, 90)

        layout.addWidget(self.table)

        # Status bar
        self.status_label = QLabel("Ready")
        self.status_label.setObjectName("statusLabel")
        layout.addWidget(self.status_label)

        self.stack.addWidget(page)  # index 1

    def _build_add_page(self):
        # We use dialogs for add/edit, so this is a simple placeholder
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setAlignment(Qt.AlignCenter)

        lbl = QLabel("Use the “Add Student” button or the sidebar\nto open the student form.")
        lbl.setStyleSheet("font-size: 15px; color: #64748b;")
        lbl.setAlignment(Qt.AlignCenter)
        layout.addWidget(lbl)

        btn = QPushButton("＋  Open Add Student Form")
        btn.setObjectName("primaryBtn")
        btn.setCursor(Qt.PointingHandCursor)
        btn.setFixedWidth(240)
        btn.clicked.connect(self.open_add_dialog)
        layout.addWidget(btn, alignment=Qt.AlignCenter)

        self.stack.addWidget(page)  # index 2

    def _connect_signals(self):
        self.nav_buttons["dashboard"].clicked.connect(lambda: self.show_page("dashboard"))
        self.nav_buttons["students"].clicked.connect(lambda: self.show_page("students"))
        self.nav_buttons["add"].clicked.connect(self.open_add_dialog)

        self.search_box.textChanged.connect(self.on_search)
        self.refresh_btn.clicked.connect(self.refresh_all)
        self.add_btn.clicked.connect(self.open_add_dialog)
        self.edit_btn.clicked.connect(self.open_edit_dialog)
        self.delete_btn.clicked.connect(self.delete_selected)
        self.table.itemSelectionChanged.connect(self.on_selection_changed)
        self.table.doubleClicked.connect(self.open_edit_dialog)

    def show_page(self, name: str):
        self.current_page = name
        mapping = {"dashboard": 0, "students": 1, "add": 2}
        self.stack.setCurrentIndex(mapping.get(name, 0))

        titles = {
            "dashboard": "Dashboard",
            "students": "All Students",
            "add": "Add Student",
        }
        self.page_title.setText(titles.get(name, "Dashboard"))

        for key, btn in self.nav_buttons.items():
            btn.setChecked(key == name)

        if name == "students":
            self.load_students()
        elif name == "dashboard":
            self.update_dashboard()

    def update_dashboard(self):
        stats = self.db.get_statistics()
        self.stat_total.findChild(QLabel, "value").setText(str(stats["total"]))
        self.stat_active.findChild(QLabel, "value").setText(str(stats["active"]))
        self.stat_inactive.findChild(QLabel, "value").setText(str(stats["inactive"]))
        self.stat_graduated.findChild(QLabel, "value").setText(str(stats["graduated"]))

        # Program summary
        if stats["programs"]:
            lines = ["<b>Top Programs:</b><br>"]
            for p in stats["programs"]:
                lines.append(f"• {p['name']}: {p['count']} students")
            self.program_label.setText("<br>".join(lines))
        else:
            self.program_label.setText("No program data yet. Add some students!")

        self.overview_label.setText(
            f"There are currently <b>{stats['total']}</b> students in the system.<br>"
            f"<b>{stats['active']}</b> active • <b>{stats['inactive']}</b> inactive • "
            f"<b>{stats['graduated']}</b> graduated."
        )

    def load_students(self, students=None):
        if students is None:
            students = self.db.get_all_students()

        self.table.setRowCount(0)
        for row_idx, s in enumerate(students):
            self.table.insertRow(row_idx)
            self.table.setItem(row_idx, 0, QTableWidgetItem(str(s["id"])))
            self.table.setItem(row_idx, 1, QTableWidgetItem(s["student_id"]))
            self.table.setItem(row_idx, 2, QTableWidgetItem(s["first_name"]))
            self.table.setItem(row_idx, 3, QTableWidgetItem(s["last_name"]))
            self.table.setItem(row_idx, 4, QTableWidgetItem(s.get("email") or ""))
            self.table.setItem(row_idx, 5, QTableWidgetItem(s.get("program") or ""))
            self.table.setItem(row_idx, 6, QTableWidgetItem(str(s.get("year_level") or "")))
            self.table.setItem(row_idx, 7, QTableWidgetItem(s.get("status") or ""))

            # Status color
            status_item = self.table.item(row_idx, 7)
            status = (s.get("status") or "").lower()
            if status == "active":
                status_item.setForeground(QColor("#16a34a"))
            elif status == "inactive":
                status_item.setForeground(QColor("#d97706"))
            elif status == "graduated":
                status_item.setForeground(QColor("#7c3aed"))
            elif status == "suspended":
                status_item.setForeground(QColor("#dc2626"))

        self.status_label.setText(f"{len(students)} student(s) displayed")

    def on_search(self, text: str):
        if not text.strip():
            self.load_students()
            return
        results = self.db.search_students(text)
        self.load_students(results)

    def on_selection_changed(self):
        has_selection = bool(self.table.selectedItems())
        self.edit_btn.setEnabled(has_selection)
        self.delete_btn.setEnabled(has_selection)

    def _get_selected_id(self) -> Optional[int]:
        rows = self.table.selectionModel().selectedRows()
        if not rows:
            return None
        item = self.table.item(rows[0].row(), 0)
        return int(item.text()) if item else None

    def open_add_dialog(self):
        dialog = StudentFormDialog(self)
        if dialog.exec_() == QDialog.Accepted:
            data = dialog.get_data()
            success, msg = self.db.add_student(data)
            if success:
                QMessageBox.information(self, "Success", msg)
                self.refresh_all()
                self.show_page("students")
            else:
                QMessageBox.warning(self, "Validation Error", msg)

    def open_edit_dialog(self):
        record_id = self._get_selected_id()
        if record_id is None:
            return
        student = self.db.get_student_by_id(record_id)
        if not student:
            QMessageBox.warning(self, "Error", "Student not found.")
            return

        dialog = StudentFormDialog(self, student)
        if dialog.exec_() == QDialog.Accepted:
            data = dialog.get_data()
            success, msg = self.db.update_student(record_id, data)
            if success:
                QMessageBox.information(self, "Success", msg)
                self.refresh_all()
            else:
                QMessageBox.warning(self, "Error", msg)

    def delete_selected(self):
        record_id = self._get_selected_id()
        if record_id is None:
            return
        student = self.db.get_student_by_id(record_id)
        if not student:
            return

        name = f"{student['first_name']} {student['last_name']}"
        reply = QMessageBox.question(
            self,
            "Confirm Delete",
            f"Are you sure you want to delete <b>{name}</b> ({student['student_id']})?\n\n"
            "This action cannot be undone.",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No,
        )
        if reply == QMessageBox.Yes:
            success, msg = self.db.delete_student(record_id)
            if success:
                QMessageBox.information(self, "Deleted", msg)
                self.refresh_all()
            else:
                QMessageBox.warning(self, "Error", msg)

    def refresh_all(self):
        self.update_dashboard()
        if self.current_page == "students":
            # Preserve search if any
            text = self.search_box.text()
            if text.strip():
                self.on_search(text)
            else:
                self.load_students()
        self.status_label.setText("Data refreshed")

    def closeEvent(self, event):
        self.db.close()
        event.accept()


def main():
    app = QApplication(sys.argv)
    app.setStyle("Fusion")

    # High-DPI support
    app.setAttribute(Qt.AA_EnableHighDpiScaling, True)
    app.setAttribute(Qt.AA_UseHighDpiPixmaps, True)

    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
