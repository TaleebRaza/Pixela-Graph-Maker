from PySide6.QtWidgets import (QApplication, QMainWindow, QTableWidgetItem, QMessageBox)
from PySide6.QtCore import Qt
from Habit_Tracker_Gui import Ui_MainWindow
from Pixlea_Implementation import Pixela
from random import randint

DARK_MODE = """*
{
	border: none;
	background-color: #1b263b;
	color: #adc178;
	font-family: 'Gugi';
	font-weight: bold;
}

/*header styling*/

#header
{
	background: #1b263b;
	border: 2px solid #48cae4;
}

#left_section
{
	background: #1b263b;
}

#slide_menu_widget
{
	border-right: 2px solid #adc178;
}

#password_box, #username_box
{
	background-color: transparent;
	padding: 0px 5px;
	border: none;
	border-bottom: 2px solid #FAA307;
}

#password_box:focus, #username_box:focus
{
	border-bottom: 2px solid #90e0ef;
}

#slider_value
{
	font-family: 'comicsans';
	font-size: 20px
}
/*home button*/

#home_btn:hover
{
	color: #FAA307;
}

#home_btn:pressed
{
	color: #90e0ef;
}

/*graph button*/
#my_graphs_btn:hover
{
		color: #FAA307;
}

#my_graphs_btn:pressed
{
	color: #90e0ef;
}

#settings_btn:hover, #help_btn:hover, #about_btn:hover
{
		color: #FAA307;
}

#settings_btn:pressed, #help_btn:pressed, #about_btn:pressed
{
	color: #90e0ef;
}

#submit_btn:hover, #submit_btn_2:hover, #submit_btn_3:hover, #edit_graph_btn:hover, #create_graph_btn:hover, #create_btn:hover
{
		color: #FAA307;
}

#submit_btn:pressed, #submit_btn_2:pressed, #submit_btn_3:pressed, #edit_graph_btn:pressed,  #create_graph_btn:pressed, #create_btn:pressed
{
	color: #90e0ef;
}

#colors
{
	border: 2px solid #FAA307;
	border-radius: 10px;
	padding: 0px 5px
}

#colors:focus
{
	border: 2px solid #90e0ef;
}

#colors::drop-down {
    border: none;
    width: 15px;  /* keep some width so it can receive clicks */
    background: transparent;
}

#colors::down-arrow {
    image: none;
    width: 0px;
    height: 0px;
}

QRadioButton::indicator {
    width: 18px;
    height: 18px;
    border-radius: 9px;   /* half of width/height */
    border: 2px solid #FAA307;
    background-color: none;
}

QRadioButton::indicator:checked {
    background-color: #FAA307;
    border: 2px solid #FAA307;
}
"""
LIGHT_MODE = """*
{
	border: none;
	background-color: white;
	color: black;
	font-family: 'Gugi';
	font-weight: bold;
}

/*header styling*/

#header
{
	background: #1b263b;
	border: 2px solid #48cae4;
}

#left_section
{
	background: #1b263b;
}

#slide_menu_widget
{
	border-right: 2px solid #adc178;
}

#password_box, #username_box
{
	background-color: transparent;
	padding: 0px 5px;
	border: none;
	border-bottom: 2px solid #FAA307;
}

#password_box:focus, #username_box:focus
{
	border-bottom: 2px solid #90e0ef;
}

#slider_value
{
	font-family: 'comicsans';
	font-size: 20px
}
/*home button*/

#home_btn:hover
{
	color: #FAA307;
}

#home_btn:pressed
{
	color: #90e0ef;
}

/*graph button*/
#my_graphs_btn:hover
{
		color: #FAA307;
}

#my_graphs_btn:pressed
{
	color: #90e0ef;
}

#settings_btn:hover, #help_btn:hover, #about_btn:hover
{
		color: #FAA307;
}

#settings_btn:pressed, #help_btn:pressed, #about_btn:pressed
{
	color: #90e0ef;
}

#submit_btn:hover, #submit_btn_2:hover, #submit_btn_3:hover, #edit_graph_btn:hover, #create_graph_btn:hover, #create_btn:hover
{
		color: #FAA307;
}

#submit_btn:pressed, #submit_btn_2:pressed, #submit_btn_3:pressed, #edit_graph_btn:pressed,  #create_graph_btn:pressed, #create_btn:pressed
{
	color: #90e0ef;
}

#colors
{
	border: 2px solid #FAA307;
	border-radius: 10px;
	padding: 0px 5px
}

#colors:focus
{
	border: 2px solid #90e0ef;
}

#colors::drop-down {
    border: none;
    width: 15px;  /* keep some width so it can receive clicks */
    background: transparent;
}

#colors::down-arrow {
    image: none;
    width: 0px;
    height: 0px;
}

QRadioButton::indicator {
    width: 18px;
    height: 18px;
    border-radius: 9px;   /* half of width/height */
    border: 2px solid #FAA307;
    background-color: none;
}

QRadioButton::indicator:checked {
    background-color: #FAA307;
    border: 2px solid #FAA307;
}
	
"""


class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.pixela = Pixela()
        self.graphs_loaded = False

        self.setWindowFlag(Qt.FramelessWindowHint)
        self.button_connections()

    def button_connections(self):
        self.exit_btn.clicked.connect(self.close)
        self.home_btn.clicked.connect(lambda : self.stackedWidget.setCurrentIndex(0))
        self.my_graphs_btn.clicked.connect(self.get_graphs)
        self.help_btn.clicked.connect(lambda : self.stackedWidget.setCurrentIndex(3))
        self.auth_page_btn.clicked.connect(lambda : self.stackedWidget.setCurrentIndex(0))
        self.graph_page_btn.clicked.connect(lambda : self.stackedWidget.setCurrentIndex(1))
        self.about_btn.clicked.connect(lambda : self.stackedWidget.setCurrentIndex(4))
        self.copy_btn.clicked.connect(lambda : self.stackedWidget.setCurrentIndex(4))
        self.settings_btn.clicked.connect(lambda : self.stackedWidget.setCurrentIndex(5))
        self.edit_graph_btn.clicked.connect(lambda : self.stackedWidget.setCurrentIndex(2))
        self.create_graph_btn.clicked.connect(lambda : self.stackedWidget.setCurrentIndex(6))
        self.dark_mode.clicked.connect(self.set_mode)
        self.light_mode.clicked.connect(self.set_mode)
        self.submit_btn.clicked.connect(self.authenticate)
        self.submit_btn_2.clicked.connect(self.select_graph)
        self.submit_btn_3.clicked.connect(self.update_graph)
        self.create_btn.clicked.connect(self.create_graph)

    def message_box(self, title, message):
        box = QMessageBox()

        box.setTextFormat(Qt.RichText)
        box.setStandardButtons(QMessageBox.Ok)
        box.setWindowTitle(title)
        box.setText(message)
        box.exec()


    def set_mode(self):
        sender = self.sender()
        button = sender.text()

        if button == "Dark Mode":
            self.centralwidget.setStyleSheet(DARK_MODE)
        elif button == "Light Mode":
            self.centralwidget.setStyleSheet(LIGHT_MODE)

    def authenticate(self):
        username = self.username_box.text()
        password = self.password_box.text()
        response = self.pixela.authenticate_user(username=username, password=password)
        self.infobox.setHtml(response)
        self.graphs_loaded = False
        self.user_graphs.clear()

    def get_graphs(self):
        if not self.graphs_loaded:
            try:
                graphs = self.pixela.get_graph_info()

                if type(graphs) == list:
                    self.user_graphs.setRowCount(len(graphs))
                    row = 0
                    for graph in graphs:
                        self.user_graphs.setItem(row, 0, QTableWidgetItem(graph["name"]))
                        self.user_graphs.setItem(row, 1, QTableWidgetItem(graph["id"]))
                        self.user_graphs.setItem(row, 2, QTableWidgetItem(graph["unit"]))
                        self.user_graphs.setItem(row, 3, QTableWidgetItem(graph["type"]))
                        self.user_graphs.setItem(row, 4, QTableWidgetItem(graph["color"]))
                        row += 1

                if self.user_graphs.rowCount() > 0:
                    self.graphs_loaded = True
                    self.stackedWidget.setCurrentIndex(1)
                elif len(graphs) == 0:
                    self.stackedWidget.setCurrentIndex(1)
                    self.graphs_loaded = True
                else:
                    self.message_box(title="Graph Not Loaded", message="Click Again. Pixela Has Not Responded. This Is Not Your Mistake.")
            except AttributeError:
                self.message_box(title="No Account Found", message="Login First To View Your Graphs")
        else:
            self.stackedWidget.setCurrentIndex(1)

    def graph_data(self):
        selected_row = self.user_graphs.currentRow()
        if selected_row == -1:
            return []

        columns = self.user_graphs.columnCount()
        graph_data = []

        for col in range(columns):
            item = self.user_graphs.item(selected_row, col).text()
            if item is not None:
                graph_data.append(item)
            else:
                graph_data.append("")
        return graph_data

    def select_graph(self):
        graph_data = self.graph_data()

        try:
            self.graph_id = graph_data[1]

            self.json_data = {
                "name": graph_data[0],
                "id": graph_data[1],
                "unit": graph_data[2],
                "type": graph_data[3],
                "color": graph_data[4],
            }


            self.pixela.select_graph(self.json_data)
            self.message_box(title="Graph Selected", message="Click The Edit Graph Button Below And Edit Your Graph.")
        except IndexError as e:
            self.message_box(title="Graph Not Selected", message=str(e))
        except IndexError:
            self.message_box(title="An Error Occured", message="Please select a graph.")


    def update_graph(self):
        update_data = {
            "date": self.calender.selectedDate().toString("yyyyMMdd"),
            "quantity": str(self.slider.value())
        }

        try:
            response = self.pixela.update_graph(update_data=update_data, graph_id=self.graph_id)
            if "Successful" in response:
                self.message_box(title="Graph Update", message=response + "\nGo To Home Page Now")
                self.infobox.setHtml(f"Visit Graph Here: <a href='{self.pixela.url}/{self.pixela.username}/graphs/{self.graph_id}.html' style= 'color: green;'>Your Graph</a>")
            else:
                self.message_box(title="Graph Update", message=response)
        except AttributeError:
            self.message_box(title="Error", message="Did You Select a Graph To Update and clicked submit?")

    def create_graph(self):
        try:
            graph_data = {
                "name": self.graph_name_box.text(),
                "id": self.graph_id_box.text() if len(self.graph_id_box.text()) > 0 else self.graph_name_box.text().lower() + str(randint(1, 10)),
                "unit": self.graph_unit.text(),
                "type": "int" if self.int_type.isChecked() else "float",
                "color": self.colors.currentText(),
            }

            response = self.pixela.create_graph(graph_data=graph_data)
            print(response)
            if "Successful" in response:
                self.message_box(title="Graph Created", message=response)
                self.graphs_loaded = False
            elif "necessary to specify" in response:
                self.message_box(title="Graph not created", message="Please Fill Out The Field On The Screen First")
        except AttributeError:
            self.message_box(title="Graph Not Created", message="Please Login First.")







app = QApplication([])
window = MainWindow()
window.show()
app.exec()