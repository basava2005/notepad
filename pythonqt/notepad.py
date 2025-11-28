import sys
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QTextEdit, QAction, QFileDialog,
    QMessageBox, QFontDialog, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QHBoxLayout
)
from PyQt5.QtGui import QFont, QColor
from PyQt5.QtCore import QFileInfo


class FindReplaceDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Find and Replace")
        self.setFixedSize(300, 150)

        layout = QVBoxLayout()

        self.find_input = QLineEdit()
        self.find_input.setPlaceholderText("Find...")
        layout.addWidget(QLabel("Find:"))
        layout.addWidget(self.find_input)

        self.replace_input = QLineEdit()
        self.replace_input.setPlaceholderText("Replace with...")
        layout.addWidget(QLabel("Replace:"))
        layout.addWidget(self.replace_input)

        button_layout = QHBoxLayout()
        self.find_button = QPushButton("Find")
        self.replace_button = QPushButton("Replace All")
        button_layout.addWidget(self.find_button)
        button_layout.addWidget(self.replace_button)

        layout.addLayout(button_layout)
        self.setLayout(layout)

        self.find_button.clicked.connect(self.find_text)
        self.replace_button.clicked.connect(self.replace_text)

    def find_text(self):
        text_to_find = self.find_input.text()
        if text_to_find:
            editor = self.parent().text_edit
            if not editor.find(text_to_find):
                QMessageBox.information(self, "Find", "Text not found.")

    def replace_text(self):
        editor = self.parent().text_edit
        find = self.find_input.text()
        replace = self.replace_input.text()
        if find:
            content = editor.toPlainText().replace(find, replace)
            editor.setPlainText(content)
            QMessageBox.information(self, "Replace", "All matches replaced.")


class Notepad(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Notepad")
        self.setGeometry(100, 100, 800, 600)
        self.text_edit = QTextEdit(self)
        self.setCentralWidget(self.text_edit)
        self.current_file = None
        self.dark_mode_enabled = False

        self.create_menu()

    def create_menu(self):
        menu_bar = self.menuBar()

        # File Menu
        file_menu = menu_bar.addMenu("File")
        file_menu.addAction("New", self.new_file)
        file_menu.addAction("Open", self.open_file)
        file_menu.addAction("Save", self.save_file)
        file_menu.addAction("Save As", self.save_file_as)
        file_menu.addAction("Exit", self.close)

        # Edit Menu
        edit_menu = menu_bar.addMenu("Edit")
        edit_menu.addAction("Find/Replace", self.open_find_replace)

        # Format Menu
        format_menu = menu_bar.addMenu("Format")
        format_menu.addAction("Font", self.choose_font)

        # View Menu
        view_menu = menu_bar.addMenu("View")
        view_menu.addAction("Toggle Dark Mode", self.toggle_dark_mode)

    def new_file(self):
        self.text_edit.clear()
        self.current_file = None
        self.setWindowTitle("Untitled - Notepad")

    def open_file(self):
        path, _ = QFileDialog.getOpenFileName(self, "Open File", "", "Text Files (*.txt);;All Files (*)")
        if path:
            try:
                with open(path, 'r', encoding='utf-8') as file:
                    self.text_edit.setPlainText(file.read())
                self.current_file = path
                self.setWindowTitle(f"{QFileInfo(path).fileName()} - Notepad")
            except Exception as e:
                QMessageBox.warning(self, "Error", str(e))

    def save_file(self):
        if self.current_file:
            try:
                with open(self.current_file, 'w', encoding='utf-8') as file:
                    file.write(self.text_edit.toPlainText())
                self.setWindowTitle(f"{QFileInfo(self.current_file).fileName()} - Notepad")
            except Exception as e:
                QMessageBox.warning(self, "Error", str(e))
        else:
            self.save_file_as()

    def save_file_as(self):
        path, _ = QFileDialog.getSaveFileName(self, "Save File As", "", "Text Files (*.txt);;All Files (*)")
        if path:
            try:
                with open(path, 'w', encoding='utf-8') as file:
                    file.write(self.text_edit.toPlainText())
                self.current_file = path
                self.setWindowTitle(f"{QFileInfo(path).fileName()} - Notepad")
            except Exception as e:
                QMessageBox.warning(self, "Error", str(e))

    def choose_font(self):
        font, ok = QFontDialog.getFont()
        if ok:
            self.text_edit.setFont(font)

    def open_find_replace(self):
        dialog = FindReplaceDialog(self)
        dialog.exec_()

    def toggle_dark_mode(self):
        if self.dark_mode_enabled:
            self.setStyleSheet("")
            self.dark_mode_enabled = False
        else:
            self.setStyleSheet("""
                QMainWindow { background-color: #2b2b2b; color: #ffffff; }
                QTextEdit { background-color: #3c3c3c; color: #ffffff; }
                QMenuBar, QMenu, QAction { background-color: #ffffff; color: #2b2b2b; }
            """)
            self.dark_mode_enabled = True


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Notepad()
    window.show()
    sys.exit(app.exec_())
