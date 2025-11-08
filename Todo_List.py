from PyQt5.QtWidgets import (
    QApplication, QLabel, QPushButton, QComboBox,
    QRadioButton, QButtonGroup, QVBoxLayout, QHBoxLayout,
    QLineEdit, QDateEdit, QTableWidget, QTableWidgetItem,
    QMessageBox, QWidget
)
from PyQt5.QtCore import Qt, QDate
from PyQt5.QtGui import QIcon
import sys

class Todo_List(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Todo List")
        self.setWindowIcon(QIcon("todo_ava.jpg"))
        self.setGeometry(1100,400,700,480)

        self.tasks = []
        self.current_theme = "light"
        

        self.initUI()

    def initUI(self):
        layout = QVBoxLayout()

        # Giao diện nhập liệu
        input_layout = QHBoxLayout()

        # enter the task:
        self.task_input = QLineEdit()
        self.task_input.setPlaceholderText("Nhập công việc")
        
        # Catergory boxes:
        self.catergory_boxes = QComboBox()
        self.catergory_boxes.addItems(["Cá nhân","Công việc","Học tập"])

        # Deadline date:
        self.deadline = QDateEdit()
        self.deadline.setDate(QDate.currentDate())
        self.deadline.setDisplayFormat("yyyy-MM-dd")

        # Button add the task
        self.Button_Add = QPushButton("➕ Thêm")
        self.Button_Add.clicked.connect(self.Add_Task)

        # Button change the theme
        self.Button_Change_Theme = QPushButton("🌗 Theme")
        self.Button_Change_Theme.clicked.connect(self.toggle_theme)

        input_layout.addWidget(QLabel("Công việc:"))
        input_layout.addWidget(self.task_input)
        input_layout.addWidget(QLabel("Loại:"))
        input_layout.addWidget(self.catergory_boxes)
        input_layout.addWidget(QLabel("Thời hạn:"))
        input_layout.addWidget(self.deadline)
        input_layout.addWidget(self.Button_Add)
        input_layout.addWidget(self.Button_Change_Theme)

        # Bảng hiển thị
        self.table = QTableWidget(0,4)
        self.table.setHorizontalHeaderLabels(["Trạng thái","Nội dung","Loại","Hạn"])
        self.table.cellDoubleClicked.connect(self.toggle_done)

        # Bộ lọc
        filter_layout = QHBoxLayout()

        self.filter_group = QButtonGroup()
        self.all_radio = QRadioButton("Tất cả")
        self.active_radio = QRadioButton("Chưa xong")
        self.done_radio = QRadioButton("Đã xong")
        self.all_radio.setChecked(True)
        
        self.filter_group.addButton(self.all_radio)
        self.filter_group.addButton(self.active_radio)
        self.filter_group.addButton(self.done_radio)
        
        for btn in [self.all_radio,self.active_radio,self.done_radio]:
            filter_layout.addWidget(btn)
            btn.toggled.connect(self.update_table)

        # Nút xóa
        self.delete_button = QPushButton("Xóa công việc")
        self.delete_button.clicked.connect(self.delete_task)

        # Display UI
        layout.addLayout(input_layout)
        layout.addWidget(self.table)
        layout.addLayout(filter_layout)
        layout.addWidget(self.delete_button,alignment=Qt.AlignRight)
        
        self.setLayout(layout)

    def Add_Task(self):
        title = self.task_input.text().strip()
        if not title:
            QMessageBox.warning(self,"Lỗi","Vui lòng nhập tên công việc!")
            return
        
        task = {
            "title": title,
            "category": self.catergory_boxes.currentText(),
            "deadline": self.deadline.date().toString("yyyy-MM-dd"),
            "done": False 
        }
        self.tasks.append(task)
        self.task_input.clear()
        self.update_table()

    def delete_task(self):
        selected = self.table.currentRow()
        if selected >= 0:
            task_title = self.table.item(selected,1).text()
            confirm = QMessageBox.question(self,"Xác nhận",f"Xóa công việc {task_title}?",QMessageBox.Yes | QMessageBox.No)
            if confirm == QMessageBox.Yes:
                self.tasks.pop(selected)
                self.update_table()

    def update_table(self):
        # Xóa toàn bộ hàng
        self.table.setRowCount(0)

        filter_mode = "All"  # Ban đầu hiển thị tất cả
        if self.active_radio.isChecked():  
            filter_mode = "Active"
        elif self.done_radio.isChecked():
            filter_mode = "Completed"
        
        for _,task in enumerate (self.tasks):
            if filter_mode == "Active" and task["done"]: # Nếu chọn chế độ chưa hoàn thành mà task đã hoàn thành rồi thì sẽ không hiển thị ra
                continue
            if filter_mode == "Completed" and not task["done"]: # Nếu chọn chế độ hoàn thành mà task chưa hoàn thành rồi thì sẽ không hiển thị ra
                continue
            
            row = self.table.rowCount()
            self.table.insertRow(row)
            self.table.setItem(row, 0, QTableWidgetItem("✅" if task["done"] else "❌"))
            self.table.setItem(row, 1, QTableWidgetItem(task["title"]))
            self.table.setItem(row, 2, QTableWidgetItem(task["category"]))
            self.table.setItem(row, 3, QTableWidgetItem(task["deadline"]))

            
    def toggle_theme(self):
        self.current_theme = "dark" if self.current_theme == "light" else "light"
        self.Apply_Theme(self.current_theme)

    def Apply_Theme(self,theme):
        if theme == "dark":
            self.setStyleSheet("""
                            QWidget { background-color: #2e2e2e; color: #ffffff; }
                QLineEdit, QComboBox, QDateEdit, QPushButton {
                    background-color: #444444; color: white; border: 1px solid #888;
                }
                QTableWidget {
                    background-color: #3e3e3e; color: white;
                }
                               """)
        else :
            self.setStyleSheet("")
    
    def toggle_done(self,row,column):
        if 0 <= row <= len(self.tasks) and column == 0:
            self.tasks[row]["done"] = not self.tasks[row]["done"]
            self.update_table()

def main():
    app = QApplication(sys.argv)
    todo_list = Todo_List()
    todo_list.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()