# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Habit_Tracker.ui'
##
## Created by: Qt User Interface Compiler version 6.9.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QCalendarWidget, QComboBox,
    QFrame, QHBoxLayout, QHeaderView, QLabel,
    QLineEdit, QMainWindow, QPushButton, QRadioButton,
    QSizePolicy, QSlider, QSpacerItem, QStackedWidget,
    QTabWidget, QTableWidget, QTableWidgetItem, QTextBrowser,
    QVBoxLayout, QWidget)
import icons_rc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1052, 728)
        MainWindow.setStyleSheet(u"")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        font = QFont()
        font.setFamilies([u"Gugi"])
        font.setPointSize(15)
        font.setBold(True)
        self.centralwidget.setFont(font)
        self.centralwidget.setStyleSheet(u"*\n"
"{\n"
"	border: none;\n"
"	background-color: #1b263b;\n"
"	color: #adc178;\n"
"	font-family: 'Gugi';\n"
"	font-weight: bold;\n"
"}\n"
"\n"
"/*header styling*/\n"
"\n"
"#header\n"
"{\n"
"	background: #1b263b;\n"
"	border: 2px solid #48cae4;\n"
"}\n"
"\n"
"#left_section\n"
"{\n"
"	background: #1b263b;\n"
"}\n"
"\n"
"#slide_menu_widget\n"
"{\n"
"	border-right: 2px solid #adc178;\n"
"}\n"
"\n"
"#password_box, #username_box\n"
"{\n"
"	background-color: transparent;\n"
"	padding: 0px 5px;\n"
"	border: none;\n"
"	border-bottom: 2px solid #FAA307;\n"
"}\n"
"\n"
"#password_box:focus, #username_box:focus\n"
"{\n"
"	border-bottom: 2px solid #90e0ef;\n"
"}\n"
"\n"
"#slider_value\n"
"{\n"
"	font-family: 'comicsans';\n"
"	font-size: 20px\n"
"}\n"
"/*home button*/\n"
"\n"
"#home_btn:hover\n"
"{\n"
"	color: #FAA307;\n"
"}\n"
"\n"
"#home_btn:pressed\n"
"{\n"
"	color: #90e0ef;\n"
"}\n"
"\n"
"/*graph button*/\n"
"#my_graphs_btn:hover\n"
"{\n"
"		color: #FAA307;\n"
"}\n"
"\n"
"#my_graphs_btn:pressed\n"
"{\n"
"	color: #90e0ef"
                        ";\n"
"}\n"
"\n"
"#settings_btn:hover, #help_btn:hover, #about_btn:hover\n"
"{\n"
"		color: #FAA307;\n"
"}\n"
"\n"
"#settings_btn:pressed, #help_btn:pressed, #about_btn:pressed\n"
"{\n"
"	color: #90e0ef;\n"
"}\n"
"\n"
"#submit_btn:hover, #submit_btn_2:hover, #submit_btn_3:hover, #edit_graph_btn:hover, #create_graph_btn:hover, #create_btn:hover\n"
"{\n"
"		color: #FAA307;\n"
"}\n"
"\n"
"#submit_btn:pressed, #submit_btn_2:pressed, #submit_btn_3:pressed, #edit_graph_btn:pressed,  #create_graph_btn:pressed, #create_btn:pressed\n"
"{\n"
"	color: #90e0ef;\n"
"}\n"
"\n"
"#colors\n"
"{\n"
"	border: 2px solid #FAA307;\n"
"	border-radius: 10px;\n"
"	padding: 0px 5px\n"
"}\n"
"\n"
"#colors:focus\n"
"{\n"
"	border: 2px solid #90e0ef;\n"
"}\n"
"\n"
"#colors::drop-down {\n"
"    border: none;\n"
"    width: 15px;  /* keep some width so it can receive clicks */\n"
"    background: transparent;\n"
"}\n"
"\n"
"#colors::down-arrow {\n"
"    image: none;\n"
"    width: 0px;\n"
"    height: 0px;\n"
"}\n"
"\n"
"QRadioButton::indica"
                        "tor {\n"
"    width: 18px;\n"
"    height: 18px;\n"
"    border-radius: 9px;   /* half of width/height */\n"
"    border: 2px solid #FAA307;\n"
"    background-color: none;\n"
"}\n"
"\n"
"QRadioButton::indicator:checked {\n"
"    background-color: #FAA307;\n"
"    border: 2px solid #FAA307;\n"
"}")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setSpacing(0)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 5)
        self.header = QWidget(self.centralwidget)
        self.header.setObjectName(u"header")
        self.header.setStyleSheet(u"#left_section\n"
"{\n"
"	background: #1b263b;\n"
"}\n"
"\n"
"#right_section, #exit_btn\n"
"{\n"
"	background: #1b263b;\n"
"}\n"
"")
        self.horizontalLayout = QHBoxLayout(self.header)
        self.horizontalLayout.setSpacing(0)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(2, 2, 2, 2)
        self.left_section = QFrame(self.header)
        self.left_section.setObjectName(u"left_section")
        self.left_section.setStyleSheet(u"")
        self.left_section.setFrameShape(QFrame.StyledPanel)
        self.left_section.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_3 = QHBoxLayout(self.left_section)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.app_name = QLabel(self.left_section)
        self.app_name.setObjectName(u"app_name")
        self.app_name.setMaximumSize(QSize(32, 32))
        self.app_name.setPixmap(QPixmap(u":/icons/Icons/pixela logo.png"))
        self.app_name.setScaledContents(True)

        self.horizontalLayout_3.addWidget(self.app_name, 0, Qt.AlignVCenter)

        self.app_icon = QLabel(self.left_section)
        self.app_icon.setObjectName(u"app_icon")

        self.horizontalLayout_3.addWidget(self.app_icon, 0, Qt.AlignVCenter)


        self.horizontalLayout.addWidget(self.left_section, 0, Qt.AlignLeft)

        self.right_section = QFrame(self.header)
        self.right_section.setObjectName(u"right_section")
        self.right_section.setFrameShape(QFrame.StyledPanel)
        self.right_section.setFrameShadow(QFrame.Raised)
        self.verticalLayout_2 = QVBoxLayout(self.right_section)
        self.verticalLayout_2.setSpacing(0)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.exit_btn = QPushButton(self.right_section)
        self.exit_btn.setObjectName(u"exit_btn")
        icon = QIcon()
        icon.addFile(u":/icons/Icons/cross.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.exit_btn.setIcon(icon)
        self.exit_btn.setIconSize(QSize(32, 32))

        self.verticalLayout_2.addWidget(self.exit_btn)


        self.horizontalLayout.addWidget(self.right_section, 0, Qt.AlignRight)


        self.verticalLayout.addWidget(self.header, 0, Qt.AlignTop)

        self.main_area = QWidget(self.centralwidget)
        self.main_area.setObjectName(u"main_area")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.main_area.sizePolicy().hasHeightForWidth())
        self.main_area.setSizePolicy(sizePolicy)
        self.horizontalLayout_2 = QHBoxLayout(self.main_area)
        self.horizontalLayout_2.setSpacing(0)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.slide_menu_widget = QWidget(self.main_area)
        self.slide_menu_widget.setObjectName(u"slide_menu_widget")
        sizePolicy.setHeightForWidth(self.slide_menu_widget.sizePolicy().hasHeightForWidth())
        self.slide_menu_widget.setSizePolicy(sizePolicy)
        self.slide_menu_widget.setMinimumSize(QSize(0, 0))
        self.slide_menu_widget.setMaximumSize(QSize(200, 16777215))
        self.verticalLayout_5 = QVBoxLayout(self.slide_menu_widget)
        self.verticalLayout_5.setSpacing(0)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.verticalLayout_5.setContentsMargins(2, 2, 2, 2)
        self.frame_5 = QFrame(self.slide_menu_widget)
        self.frame_5.setObjectName(u"frame_5")
        self.frame_5.setFrameShape(QFrame.StyledPanel)
        self.frame_5.setFrameShadow(QFrame.Raised)
        self.verticalLayout_6 = QVBoxLayout(self.frame_5)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.verticalLayout_6.setContentsMargins(0, 0, 0, 0)
        self.menu_btn = QPushButton(self.frame_5)
        self.menu_btn.setObjectName(u"menu_btn")
        self.menu_btn.setAutoFillBackground(False)
        self.menu_btn.setStyleSheet(u"	border-bottom: 2px solid #FAA307;")
        icon1 = QIcon()
        icon1.addFile(u":/icons/Icons/menu.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.menu_btn.setIcon(icon1)
        self.menu_btn.setIconSize(QSize(48, 48))

        self.verticalLayout_6.addWidget(self.menu_btn, 0, Qt.AlignLeft|Qt.AlignTop)


        self.verticalLayout_5.addWidget(self.frame_5, 0, Qt.AlignTop)

        self.frame_6 = QFrame(self.slide_menu_widget)
        self.frame_6.setObjectName(u"frame_6")
        sizePolicy.setHeightForWidth(self.frame_6.sizePolicy().hasHeightForWidth())
        self.frame_6.setSizePolicy(sizePolicy)
        self.frame_6.setFrameShape(QFrame.StyledPanel)
        self.frame_6.setFrameShadow(QFrame.Raised)
        self.verticalLayout_7 = QVBoxLayout(self.frame_6)
        self.verticalLayout_7.setSpacing(0)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.verticalLayout_7.setContentsMargins(0, 0, 0, 0)
        self.verticalSpacer_2 = QSpacerItem(20, 28, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Preferred)

        self.verticalLayout_7.addItem(self.verticalSpacer_2)

        self.frame_7 = QFrame(self.frame_6)
        self.frame_7.setObjectName(u"frame_7")
        self.frame_7.setFrameShape(QFrame.StyledPanel)
        self.frame_7.setFrameShadow(QFrame.Raised)
        self.verticalLayout_8 = QVBoxLayout(self.frame_7)
        self.verticalLayout_8.setSpacing(10)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.verticalLayout_8.setContentsMargins(0, 0, 0, 0)
        self.home_btn = QPushButton(self.frame_7)
        self.home_btn.setObjectName(u"home_btn")
        self.home_btn.setStyleSheet(u"background-color: transparent")
        icon2 = QIcon()
        icon2.addFile(u":/icons/Icons/home.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.home_btn.setIcon(icon2)
        self.home_btn.setIconSize(QSize(32, 32))

        self.verticalLayout_8.addWidget(self.home_btn, 0, Qt.AlignLeft)

        self.my_graphs_btn = QPushButton(self.frame_7)
        self.my_graphs_btn.setObjectName(u"my_graphs_btn")
        icon3 = QIcon()
        icon3.addFile(u":/icons/Icons/graphs_menu.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.my_graphs_btn.setIcon(icon3)
        self.my_graphs_btn.setIconSize(QSize(20, 20))

        self.verticalLayout_8.addWidget(self.my_graphs_btn, 0, Qt.AlignLeft)


        self.verticalLayout_7.addWidget(self.frame_7, 0, Qt.AlignLeft)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_7.addItem(self.verticalSpacer)

        self.frame_8 = QFrame(self.frame_6)
        self.frame_8.setObjectName(u"frame_8")
        self.frame_8.setFrameShape(QFrame.StyledPanel)
        self.frame_8.setFrameShadow(QFrame.Raised)
        self.verticalLayout_9 = QVBoxLayout(self.frame_8)
        self.verticalLayout_9.setSpacing(10)
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.verticalLayout_9.setContentsMargins(0, 0, 0, 0)
        self.settings_btn = QPushButton(self.frame_8)
        self.settings_btn.setObjectName(u"settings_btn")
        icon4 = QIcon()
        icon4.addFile(u":/icons/Icons/settings.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.settings_btn.setIcon(icon4)
        self.settings_btn.setIconSize(QSize(20, 20))

        self.verticalLayout_9.addWidget(self.settings_btn)

        self.help_btn = QPushButton(self.frame_8)
        self.help_btn.setObjectName(u"help_btn")
        icon5 = QIcon()
        icon5.addFile(u":/icons/Icons/help.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.help_btn.setIcon(icon5)
        self.help_btn.setIconSize(QSize(20, 20))

        self.verticalLayout_9.addWidget(self.help_btn, 0, Qt.AlignLeft)

        self.about_btn = QPushButton(self.frame_8)
        self.about_btn.setObjectName(u"about_btn")
        icon6 = QIcon()
        icon6.addFile(u":/icons/Icons/about.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.about_btn.setIcon(icon6)
        self.about_btn.setIconSize(QSize(20, 20))

        self.verticalLayout_9.addWidget(self.about_btn, 0, Qt.AlignLeft)


        self.verticalLayout_7.addWidget(self.frame_8, 0, Qt.AlignLeft)


        self.verticalLayout_5.addWidget(self.frame_6)


        self.horizontalLayout_2.addWidget(self.slide_menu_widget)

        self.widget_2 = QWidget(self.main_area)
        self.widget_2.setObjectName(u"widget_2")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.widget_2.sizePolicy().hasHeightForWidth())
        self.widget_2.setSizePolicy(sizePolicy1)
        self.verticalLayout_10 = QVBoxLayout(self.widget_2)
        self.verticalLayout_10.setSpacing(0)
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.verticalLayout_10.setContentsMargins(0, 0, 0, 0)
        self.stackedWidget = QStackedWidget(self.widget_2)
        self.stackedWidget.setObjectName(u"stackedWidget")
        sizePolicy1.setHeightForWidth(self.stackedWidget.sizePolicy().hasHeightForWidth())
        self.stackedWidget.setSizePolicy(sizePolicy1)
        font1 = QFont()
        font1.setFamilies([u"Gugi"])
        font1.setBold(True)
        self.stackedWidget.setFont(font1)
        self.user_auth_page = QWidget()
        self.user_auth_page.setObjectName(u"user_auth_page")
        self.verticalLayout_11 = QVBoxLayout(self.user_auth_page)
        self.verticalLayout_11.setObjectName(u"verticalLayout_11")
        self.frame_9 = QFrame(self.user_auth_page)
        self.frame_9.setObjectName(u"frame_9")
        self.frame_9.setFrameShape(QFrame.StyledPanel)
        self.frame_9.setFrameShadow(QFrame.Raised)
        self.verticalLayout_12 = QVBoxLayout(self.frame_9)
        self.verticalLayout_12.setSpacing(0)
        self.verticalLayout_12.setObjectName(u"verticalLayout_12")
        self.verticalLayout_12.setContentsMargins(0, 0, 0, 0)
        self.user_icon = QLabel(self.frame_9)
        self.user_icon.setObjectName(u"user_icon")
        self.user_icon.setPixmap(QPixmap(u":/icons/Icons/user.png"))

        self.verticalLayout_12.addWidget(self.user_icon, 0, Qt.AlignHCenter)

        self.user_hint = QLabel(self.frame_9)
        self.user_hint.setObjectName(u"user_hint")
        font2 = QFont()
        font2.setFamilies([u"Gugi"])
        font2.setPointSize(15)
        font2.setBold(True)
        font2.setUnderline(True)
        self.user_hint.setFont(font2)

        self.verticalLayout_12.addWidget(self.user_hint)


        self.verticalLayout_11.addWidget(self.frame_9, 0, Qt.AlignHCenter|Qt.AlignTop)

        self.frame_11 = QFrame(self.user_auth_page)
        self.frame_11.setObjectName(u"frame_11")
        self.frame_11.setFrameShape(QFrame.StyledPanel)
        self.frame_11.setFrameShadow(QFrame.Raised)
        self.verticalLayout_13 = QVBoxLayout(self.frame_11)
        self.verticalLayout_13.setSpacing(0)
        self.verticalLayout_13.setObjectName(u"verticalLayout_13")
        self.verticalLayout_13.setContentsMargins(0, 0, 0, 0)
        self.frame_10 = QFrame(self.frame_11)
        self.frame_10.setObjectName(u"frame_10")
        sizePolicy.setHeightForWidth(self.frame_10.sizePolicy().hasHeightForWidth())
        self.frame_10.setSizePolicy(sizePolicy)
        self.frame_10.setFrameShape(QFrame.StyledPanel)
        self.frame_10.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_5 = QHBoxLayout(self.frame_10)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.username_box = QLineEdit(self.frame_10)
        self.username_box.setObjectName(u"username_box")
        font3 = QFont()
        font3.setFamilies([u"Gugi"])
        font3.setPointSize(12)
        font3.setBold(True)
        self.username_box.setFont(font3)

        self.horizontalLayout_5.addWidget(self.username_box)

        self.password_box = QLineEdit(self.frame_10)
        self.password_box.setObjectName(u"password_box")
        self.password_box.setFont(font3)

        self.horizontalLayout_5.addWidget(self.password_box)


        self.verticalLayout_13.addWidget(self.frame_10)

        self.submit_btn = QPushButton(self.frame_11)
        self.submit_btn.setObjectName(u"submit_btn")
        icon7 = QIcon()
        icon7.addFile(u":/icons/Icons/approve.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.submit_btn.setIcon(icon7)
        self.submit_btn.setIconSize(QSize(32, 32))

        self.verticalLayout_13.addWidget(self.submit_btn)


        self.verticalLayout_11.addWidget(self.frame_11)

        self.infobox = QTextBrowser(self.user_auth_page)
        self.infobox.setObjectName(u"infobox")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.infobox.sizePolicy().hasHeightForWidth())
        self.infobox.setSizePolicy(sizePolicy2)
        self.infobox.setMaximumSize(QSize(16777215, 150))
        self.infobox.setOpenExternalLinks(True)

        self.verticalLayout_11.addWidget(self.infobox)

        self.stackedWidget.addWidget(self.user_auth_page)
        self.graph_page = QWidget()
        self.graph_page.setObjectName(u"graph_page")
        self.verticalLayout_14 = QVBoxLayout(self.graph_page)
        self.verticalLayout_14.setObjectName(u"verticalLayout_14")
        self.frame_12 = QFrame(self.graph_page)
        self.frame_12.setObjectName(u"frame_12")
        self.frame_12.setFrameShape(QFrame.StyledPanel)
        self.frame_12.setFrameShadow(QFrame.Raised)
        self.verticalLayout_15 = QVBoxLayout(self.frame_12)
        self.verticalLayout_15.setSpacing(10)
        self.verticalLayout_15.setObjectName(u"verticalLayout_15")
        self.verticalLayout_15.setContentsMargins(0, 0, 0, 0)
        self.graph_icon = QLabel(self.frame_12)
        self.graph_icon.setObjectName(u"graph_icon")
        self.graph_icon.setPixmap(QPixmap(u":/icons/Icons/graphs.png"))

        self.verticalLayout_15.addWidget(self.graph_icon, 0, Qt.AlignHCenter|Qt.AlignTop)

        self.graph_hint = QLabel(self.frame_12)
        self.graph_hint.setObjectName(u"graph_hint")
        self.graph_hint.setFont(font2)

        self.verticalLayout_15.addWidget(self.graph_hint)


        self.verticalLayout_14.addWidget(self.frame_12, 0, Qt.AlignHCenter|Qt.AlignTop)

        self.frame_13 = QFrame(self.graph_page)
        self.frame_13.setObjectName(u"frame_13")
        sizePolicy.setHeightForWidth(self.frame_13.sizePolicy().hasHeightForWidth())
        self.frame_13.setSizePolicy(sizePolicy)
        self.frame_13.setFrameShape(QFrame.StyledPanel)
        self.frame_13.setFrameShadow(QFrame.Raised)
        self.verticalLayout_16 = QVBoxLayout(self.frame_13)
        self.verticalLayout_16.setObjectName(u"verticalLayout_16")
        self.user_graphs = QTableWidget(self.frame_13)
        if (self.user_graphs.columnCount() < 5):
            self.user_graphs.setColumnCount(5)
        __qtablewidgetitem = QTableWidgetItem()
        self.user_graphs.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.user_graphs.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.user_graphs.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.user_graphs.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.user_graphs.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        self.user_graphs.setObjectName(u"user_graphs")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.user_graphs.sizePolicy().hasHeightForWidth())
        self.user_graphs.setSizePolicy(sizePolicy3)
        self.user_graphs.setStyleSheet(u"font-family: \"comicsans\"")
        self.user_graphs.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.user_graphs.setSelectionMode(QAbstractItemView.SingleSelection)
        self.user_graphs.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.user_graphs.setShowGrid(True)
        self.user_graphs.setGridStyle(Qt.DashLine)
        self.user_graphs.setColumnCount(5)

        self.verticalLayout_16.addWidget(self.user_graphs)

        self.submit_btn_2 = QPushButton(self.frame_13)
        self.submit_btn_2.setObjectName(u"submit_btn_2")
        self.submit_btn_2.setIcon(icon7)
        self.submit_btn_2.setIconSize(QSize(32, 32))

        self.verticalLayout_16.addWidget(self.submit_btn_2)

        self.horizontalLayout_8 = QHBoxLayout()
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.create_graph_btn = QPushButton(self.frame_13)
        self.create_graph_btn.setObjectName(u"create_graph_btn")

        self.horizontalLayout_8.addWidget(self.create_graph_btn, 0, Qt.AlignLeft)

        self.edit_graph_btn = QPushButton(self.frame_13)
        self.edit_graph_btn.setObjectName(u"edit_graph_btn")

        self.horizontalLayout_8.addWidget(self.edit_graph_btn, 0, Qt.AlignRight)


        self.verticalLayout_16.addLayout(self.horizontalLayout_8)


        self.verticalLayout_14.addWidget(self.frame_13)

        self.stackedWidget.addWidget(self.graph_page)
        self.graph_update_page = QWidget()
        self.graph_update_page.setObjectName(u"graph_update_page")
        self.verticalLayout_17 = QVBoxLayout(self.graph_update_page)
        self.verticalLayout_17.setObjectName(u"verticalLayout_17")
        self.frame_14 = QFrame(self.graph_update_page)
        self.frame_14.setObjectName(u"frame_14")
        self.frame_14.setFrameShape(QFrame.StyledPanel)
        self.frame_14.setFrameShadow(QFrame.Raised)
        self.verticalLayout_18 = QVBoxLayout(self.frame_14)
        self.verticalLayout_18.setSpacing(0)
        self.verticalLayout_18.setObjectName(u"verticalLayout_18")
        self.verticalLayout_18.setContentsMargins(0, 0, 0, 0)
        self.label = QLabel(self.frame_14)
        self.label.setObjectName(u"label")
        self.label.setPixmap(QPixmap(u":/icons/Icons/update_graph.png"))

        self.verticalLayout_18.addWidget(self.label, 0, Qt.AlignHCenter|Qt.AlignVCenter)

        self.update_hint = QLabel(self.frame_14)
        self.update_hint.setObjectName(u"update_hint")
        self.update_hint.setFont(font2)

        self.verticalLayout_18.addWidget(self.update_hint)


        self.verticalLayout_17.addWidget(self.frame_14, 0, Qt.AlignHCenter|Qt.AlignTop)

        self.frame_15 = QFrame(self.graph_update_page)
        self.frame_15.setObjectName(u"frame_15")
        sizePolicy.setHeightForWidth(self.frame_15.sizePolicy().hasHeightForWidth())
        self.frame_15.setSizePolicy(sizePolicy)
        self.frame_15.setFrameShape(QFrame.StyledPanel)
        self.frame_15.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_6 = QHBoxLayout(self.frame_15)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.calender = QCalendarWidget(self.frame_15)
        self.calender.setObjectName(u"calender")
        self.calender.setStyleSheet(u"font-family: \"comicsans\"")

        self.horizontalLayout_6.addWidget(self.calender)

        self.frame_17 = QFrame(self.frame_15)
        self.frame_17.setObjectName(u"frame_17")
        sizePolicy4 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Maximum)
        sizePolicy4.setHorizontalStretch(0)
        sizePolicy4.setVerticalStretch(0)
        sizePolicy4.setHeightForWidth(self.frame_17.sizePolicy().hasHeightForWidth())
        self.frame_17.setSizePolicy(sizePolicy4)
        self.frame_17.setFrameShape(QFrame.StyledPanel)
        self.frame_17.setFrameShadow(QFrame.Raised)
        self.verticalLayout_20 = QVBoxLayout(self.frame_17)
        self.verticalLayout_20.setObjectName(u"verticalLayout_20")
        self.slider_value = QLabel(self.frame_17)
        self.slider_value.setObjectName(u"slider_value")
        sizePolicy4.setHeightForWidth(self.slider_value.sizePolicy().hasHeightForWidth())
        self.slider_value.setSizePolicy(sizePolicy4)
        font4 = QFont()
        font4.setFamilies([u"comicsans"])
        font4.setBold(True)
        self.slider_value.setFont(font4)

        self.verticalLayout_20.addWidget(self.slider_value, 0, Qt.AlignHCenter|Qt.AlignVCenter)

        self.slider = QSlider(self.frame_17)
        self.slider.setObjectName(u"slider")
        self.slider.setMaximum(9)
        self.slider.setPageStep(10)
        self.slider.setOrientation(Qt.Horizontal)
        self.slider.setInvertedAppearance(False)
        self.slider.setInvertedControls(False)

        self.verticalLayout_20.addWidget(self.slider, 0, Qt.AlignTop)


        self.horizontalLayout_6.addWidget(self.frame_17)


        self.verticalLayout_17.addWidget(self.frame_15)

        self.frame_16 = QFrame(self.graph_update_page)
        self.frame_16.setObjectName(u"frame_16")
        self.frame_16.setFrameShape(QFrame.StyledPanel)
        self.frame_16.setFrameShadow(QFrame.Raised)
        self.verticalLayout_19 = QVBoxLayout(self.frame_16)
        self.verticalLayout_19.setSpacing(0)
        self.verticalLayout_19.setObjectName(u"verticalLayout_19")
        self.verticalLayout_19.setContentsMargins(0, 0, 0, 0)
        self.submit_btn_3 = QPushButton(self.frame_16)
        self.submit_btn_3.setObjectName(u"submit_btn_3")
        icon8 = QIcon()
        icon8.addFile(u":/icons/Icons/update.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.submit_btn_3.setIcon(icon8)
        self.submit_btn_3.setIconSize(QSize(32, 32))

        self.verticalLayout_19.addWidget(self.submit_btn_3, 0, Qt.AlignBottom)


        self.verticalLayout_17.addWidget(self.frame_16, 0, Qt.AlignBottom)

        self.stackedWidget.addWidget(self.graph_update_page)
        self.help_page = QWidget()
        self.help_page.setObjectName(u"help_page")
        self.verticalLayout_21 = QVBoxLayout(self.help_page)
        self.verticalLayout_21.setObjectName(u"verticalLayout_21")
        self.help_page_title = QLabel(self.help_page)
        self.help_page_title.setObjectName(u"help_page_title")
        self.help_page_title.setFont(font)

        self.verticalLayout_21.addWidget(self.help_page_title, 0, Qt.AlignHCenter)

        self.tabWidget = QTabWidget(self.help_page)
        self.tabWidget.setObjectName(u"tabWidget")
        self.tabWidget.setFont(font4)
        self.tabWidget.setStyleSheet(u"font-family: \"comicsans\";\n"
"border-bottom: 1px solid #FAA307;\n"
"border-left: 1px solid #FAA307;\n"
"border-right: 1px solid #FAA307;")
        self.auth_info_page = QWidget()
        self.auth_info_page.setObjectName(u"auth_info_page")
        self.auth_info_page.setStyleSheet(u"#auth_page_btn\n"
"{\n"
"	border: none;\n"
"}\n"
"\n"
"#auth_page_btn:hover\n"
"{\n"
"	color: #FAA307;\n"
"}\n"
"\n"
"#auth_page_btn:pressed\n"
"{\n"
"	color: #90e0ef;\n"
"}")
        self.verticalLayout_22 = QVBoxLayout(self.auth_info_page)
        self.verticalLayout_22.setSpacing(0)
        self.verticalLayout_22.setObjectName(u"verticalLayout_22")
        self.verticalLayout_22.setContentsMargins(0, 0, 0, 0)
        self.auth_page_btn = QPushButton(self.auth_info_page)
        self.auth_page_btn.setObjectName(u"auth_page_btn")
        self.auth_page_btn.setStyleSheet(u"")

        self.verticalLayout_22.addWidget(self.auth_page_btn, 0, Qt.AlignHCenter)

        self.auth_page_info = QLabel(self.auth_info_page)
        self.auth_page_info.setObjectName(u"auth_page_info")
        font5 = QFont()
        font5.setFamilies([u"Qurova DEMO"])
        font5.setBold(True)
        self.auth_page_info.setFont(font5)
        self.auth_page_info.setStyleSheet(u"font-family: \"Qurova DEMO\";\n"
"font-size: 20px")
        self.auth_page_info.setWordWrap(True)

        self.verticalLayout_22.addWidget(self.auth_page_info)

        self.tabWidget.addTab(self.auth_info_page, "")
        self.grap_info_page = QWidget()
        self.grap_info_page.setObjectName(u"grap_info_page")
        self.grap_info_page.setStyleSheet(u"#graph_page_btn\n"
"{\n"
"	border: none;\n"
"}\n"
"\n"
"#graph_page_btn:hover\n"
"{\n"
"	color: #FAA307;\n"
"}\n"
"\n"
"#graph_page_btn:pressed\n"
"{\n"
"	color: #90e0ef;\n"
"}")
        self.verticalLayout_23 = QVBoxLayout(self.grap_info_page)
        self.verticalLayout_23.setSpacing(0)
        self.verticalLayout_23.setObjectName(u"verticalLayout_23")
        self.verticalLayout_23.setContentsMargins(0, 0, 0, 0)
        self.graph_page_btn = QPushButton(self.grap_info_page)
        self.graph_page_btn.setObjectName(u"graph_page_btn")
        self.graph_page_btn.setStyleSheet(u"")

        self.verticalLayout_23.addWidget(self.graph_page_btn)

        self.graph_page_info = QLabel(self.grap_info_page)
        self.graph_page_info.setObjectName(u"graph_page_info")
        self.graph_page_info.setFont(font5)
        self.graph_page_info.setStyleSheet(u"font-family: \"Qurova DEMO\";\n"
"font-size: 20px")
        self.graph_page_info.setWordWrap(True)

        self.verticalLayout_23.addWidget(self.graph_page_info)

        self.tabWidget.addTab(self.grap_info_page, "")
        self.update_info_page = QWidget()
        self.update_info_page.setObjectName(u"update_info_page")
        self.update_info_page.setStyleSheet(u"#update_page_btn\n"
"{\n"
"	border: none;\n"
"}\n"
"\n"
"#update_page_btn:hover\n"
"{\n"
"	color: #FAA307;\n"
"}\n"
"\n"
"#update_page_btn:pressed\n"
"{\n"
"	color: #90e0ef;\n"
"}")
        self.verticalLayout_26 = QVBoxLayout(self.update_info_page)
        self.verticalLayout_26.setSpacing(0)
        self.verticalLayout_26.setObjectName(u"verticalLayout_26")
        self.verticalLayout_26.setContentsMargins(0, 0, 0, 0)
        self.update_page_btn = QPushButton(self.update_info_page)
        self.update_page_btn.setObjectName(u"update_page_btn")
        self.update_page_btn.setStyleSheet(u"")

        self.verticalLayout_26.addWidget(self.update_page_btn)

        self.update_page_info = QLabel(self.update_info_page)
        self.update_page_info.setObjectName(u"update_page_info")
        self.update_page_info.setFont(font5)
        self.update_page_info.setStyleSheet(u"font-family: \"Qurova DEMO\";\n"
"font-size: 20px")
        self.update_page_info.setWordWrap(True)

        self.verticalLayout_26.addWidget(self.update_page_info)

        self.tabWidget.addTab(self.update_info_page, "")

        self.verticalLayout_21.addWidget(self.tabWidget)

        self.stackedWidget.addWidget(self.help_page)
        self.about_page = QWidget()
        self.about_page.setObjectName(u"about_page")
        self.verticalLayout_24 = QVBoxLayout(self.about_page)
        self.verticalLayout_24.setObjectName(u"verticalLayout_24")
        self.title_inf = QLabel(self.about_page)
        self.title_inf.setObjectName(u"title_inf")
        self.title_inf.setStyleSheet(u"font-family: \"comicsans\";\n"
"font-size: 20px;\n"
"color: #ffafcc")
        self.title_inf.setAlignment(Qt.AlignCenter)

        self.verticalLayout_24.addWidget(self.title_inf, 0, Qt.AlignTop)

        self.about_page_info = QLabel(self.about_page)
        self.about_page_info.setObjectName(u"about_page_info")
        sizePolicy.setHeightForWidth(self.about_page_info.sizePolicy().hasHeightForWidth())
        self.about_page_info.setSizePolicy(sizePolicy)
        self.about_page_info.setStyleSheet(u"font-family: \"comicsans\";\n"
"font-size: 18px")
        self.about_page_info.setAlignment(Qt.AlignCenter)
        self.about_page_info.setWordWrap(True)

        self.verticalLayout_24.addWidget(self.about_page_info)

        self.stackedWidget.addWidget(self.about_page)
        self.settings_page = QWidget()
        self.settings_page.setObjectName(u"settings_page")
        self.settings_page.setStyleSheet(u"#light_mode, #dark_mode\n"
"{\n"
"	font-size: 20px\n"
"}\n"
"\n"
"#light_mode:hover\n"
"{\n"
"	color: white;\n"
"	background-color: black;\n"
"}\n"
"\n"
"#dark_mode:hover\n"
"{\n"
"	color: black;\n"
"	background-color: white;\n"
"}\n"
"\n"
"#light_mode:pressed, #dark_mode:pressed\n"
"{\n"
"	color: #90e0ef;\n"
"}\n"
"\n"
"\n"
"\n"
"")
        self.verticalLayout_25 = QVBoxLayout(self.settings_page)
        self.verticalLayout_25.setObjectName(u"verticalLayout_25")
        self.label_2 = QLabel(self.settings_page)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setStyleSheet(u"font-size: 20px")
        self.label_2.setAlignment(Qt.AlignCenter)

        self.verticalLayout_25.addWidget(self.label_2, 0, Qt.AlignTop)

        self.frame = QFrame(self.settings_page)
        self.frame.setObjectName(u"frame")
        sizePolicy.setHeightForWidth(self.frame.sizePolicy().hasHeightForWidth())
        self.frame.setSizePolicy(sizePolicy)
        self.frame.setFrameShape(QFrame.StyledPanel)
        self.frame.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_7 = QHBoxLayout(self.frame)
        self.horizontalLayout_7.setSpacing(0)
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.horizontalLayout_7.setContentsMargins(0, 0, 0, 0)
        self.light_mode = QPushButton(self.frame)
        self.light_mode.setObjectName(u"light_mode")

        self.horizontalLayout_7.addWidget(self.light_mode)

        self.horizontalSpacer = QSpacerItem(589, 20, QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_7.addItem(self.horizontalSpacer)

        self.dark_mode = QPushButton(self.frame)
        self.dark_mode.setObjectName(u"dark_mode")

        self.horizontalLayout_7.addWidget(self.dark_mode)


        self.verticalLayout_25.addWidget(self.frame)

        self.stackedWidget.addWidget(self.settings_page)
        self.graph_creation_page = QWidget()
        self.graph_creation_page.setObjectName(u"graph_creation_page")
        self.graph_creation_page.setStyleSheet(u"#graph_name_box, #graph_id_box, #graph_unit\n"
"{\n"
"	background-color: transparent;\n"
"	padding: 0px 5px;\n"
"	border: none;\n"
"	border-bottom: 2px solid #FAA307;\n"
"}\n"
"\n"
"#graph_name_box:focus, #graph_id_box:focus, #graph_unit:focus\n"
"{\n"
"	border-bottom: 2px solid #90e0ef;\n"
"}")
        self.verticalLayout_27 = QVBoxLayout(self.graph_creation_page)
        self.verticalLayout_27.setObjectName(u"verticalLayout_27")
        self.frame_21 = QFrame(self.graph_creation_page)
        self.frame_21.setObjectName(u"frame_21")
        self.frame_21.setStyleSheet(u"font-size: 20px")
        self.frame_21.setFrameShape(QFrame.StyledPanel)
        self.frame_21.setFrameShadow(QFrame.Raised)
        self.verticalLayout_30 = QVBoxLayout(self.frame_21)
        self.verticalLayout_30.setObjectName(u"verticalLayout_30")
        self.label_3 = QLabel(self.frame_21)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setPixmap(QPixmap(u":/icons/Icons/add.png"))
        self.label_3.setAlignment(Qt.AlignCenter)

        self.verticalLayout_30.addWidget(self.label_3)

        self.label_4 = QLabel(self.frame_21)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setAlignment(Qt.AlignCenter)

        self.verticalLayout_30.addWidget(self.label_4)


        self.verticalLayout_27.addWidget(self.frame_21, 0, Qt.AlignTop)

        self.frame_2 = QFrame(self.graph_creation_page)
        self.frame_2.setObjectName(u"frame_2")
        sizePolicy.setHeightForWidth(self.frame_2.sizePolicy().hasHeightForWidth())
        self.frame_2.setSizePolicy(sizePolicy)
        self.frame_2.setStyleSheet(u"")
        self.frame_2.setFrameShape(QFrame.StyledPanel)
        self.frame_2.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_9 = QHBoxLayout(self.frame_2)
        self.horizontalLayout_9.setSpacing(10)
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.horizontalLayout_9.setContentsMargins(0, 0, 0, 0)
        self.graph_id_box = QLineEdit(self.frame_2)
        self.graph_id_box.setObjectName(u"graph_id_box")
        self.graph_id_box.setFont(font3)

        self.horizontalLayout_9.addWidget(self.graph_id_box)

        self.graph_name_box = QLineEdit(self.frame_2)
        self.graph_name_box.setObjectName(u"graph_name_box")
        self.graph_name_box.setFont(font3)

        self.horizontalLayout_9.addWidget(self.graph_name_box)


        self.verticalLayout_27.addWidget(self.frame_2)

        self.frame_19 = QFrame(self.graph_creation_page)
        self.frame_19.setObjectName(u"frame_19")
        sizePolicy.setHeightForWidth(self.frame_19.sizePolicy().hasHeightForWidth())
        self.frame_19.setSizePolicy(sizePolicy)
        self.frame_19.setFrameShape(QFrame.StyledPanel)
        self.frame_19.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_10 = QHBoxLayout(self.frame_19)
        self.horizontalLayout_10.setSpacing(0)
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.horizontalLayout_10.setContentsMargins(0, 0, 0, 0)
        self.frame_20 = QFrame(self.frame_19)
        self.frame_20.setObjectName(u"frame_20")
        sizePolicy1.setHeightForWidth(self.frame_20.sizePolicy().hasHeightForWidth())
        self.frame_20.setSizePolicy(sizePolicy1)
        self.frame_20.setFrameShape(QFrame.StyledPanel)
        self.frame_20.setFrameShadow(QFrame.Raised)
        self.verticalLayout_29 = QVBoxLayout(self.frame_20)
        self.verticalLayout_29.setSpacing(0)
        self.verticalLayout_29.setObjectName(u"verticalLayout_29")
        self.verticalLayout_29.setContentsMargins(0, 0, 5, 0)
        self.colors = QComboBox(self.frame_20)
        self.colors.addItem("")
        self.colors.addItem("")
        self.colors.addItem("")
        self.colors.addItem("")
        self.colors.addItem("")
        self.colors.addItem("")
        self.colors.setObjectName(u"colors")
        self.colors.setFont(font3)
        self.colors.setFrame(True)

        self.verticalLayout_29.addWidget(self.colors, 0, Qt.AlignVCenter)

        self.verticalSpacer_3 = QSpacerItem(0, 15, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Maximum)

        self.verticalLayout_29.addItem(self.verticalSpacer_3)

        self.create_btn = QPushButton(self.frame_20)
        self.create_btn.setObjectName(u"create_btn")
        self.create_btn.setFont(font3)
        self.create_btn.setIcon(icon7)
        self.create_btn.setIconSize(QSize(32, 32))

        self.verticalLayout_29.addWidget(self.create_btn, 0, Qt.AlignVCenter)


        self.horizontalLayout_10.addWidget(self.frame_20)

        self.frame_18 = QFrame(self.frame_19)
        self.frame_18.setObjectName(u"frame_18")
        sizePolicy1.setHeightForWidth(self.frame_18.sizePolicy().hasHeightForWidth())
        self.frame_18.setSizePolicy(sizePolicy1)
        self.frame_18.setMaximumSize(QSize(16777215, 500))
        self.frame_18.setFrameShape(QFrame.StyledPanel)
        self.frame_18.setFrameShadow(QFrame.Raised)
        self.verticalLayout_28 = QVBoxLayout(self.frame_18)
        self.verticalLayout_28.setSpacing(0)
        self.verticalLayout_28.setObjectName(u"verticalLayout_28")
        self.verticalLayout_28.setContentsMargins(5, 0, 0, 0)
        self.verticalSpacer_4 = QSpacerItem(20, 57, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Maximum)

        self.verticalLayout_28.addItem(self.verticalSpacer_4)

        self.graph_unit = QLineEdit(self.frame_18)
        self.graph_unit.setObjectName(u"graph_unit")
        sizePolicy5 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        sizePolicy5.setHorizontalStretch(0)
        sizePolicy5.setVerticalStretch(0)
        sizePolicy5.setHeightForWidth(self.graph_unit.sizePolicy().hasHeightForWidth())
        self.graph_unit.setSizePolicy(sizePolicy5)
        self.graph_unit.setFont(font3)

        self.verticalLayout_28.addWidget(self.graph_unit)

        self.float_type = QRadioButton(self.frame_18)
        self.float_type.setObjectName(u"float_type")
        sizePolicy6 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Preferred)
        sizePolicy6.setHorizontalStretch(0)
        sizePolicy6.setVerticalStretch(0)
        sizePolicy6.setHeightForWidth(self.float_type.sizePolicy().hasHeightForWidth())
        self.float_type.setSizePolicy(sizePolicy6)
        self.float_type.setFont(font3)

        self.verticalLayout_28.addWidget(self.float_type)

        self.int_type = QRadioButton(self.frame_18)
        self.int_type.setObjectName(u"int_type")
        sizePolicy6.setHeightForWidth(self.int_type.sizePolicy().hasHeightForWidth())
        self.int_type.setSizePolicy(sizePolicy6)
        self.int_type.setFont(font3)
        self.int_type.setChecked(True)

        self.verticalLayout_28.addWidget(self.int_type)


        self.horizontalLayout_10.addWidget(self.frame_18)


        self.verticalLayout_27.addWidget(self.frame_19)

        self.stackedWidget.addWidget(self.graph_creation_page)

        self.verticalLayout_10.addWidget(self.stackedWidget)


        self.horizontalLayout_2.addWidget(self.widget_2)


        self.verticalLayout.addWidget(self.main_area)

        self.footer = QWidget(self.centralwidget)
        self.footer.setObjectName(u"footer")
        self.horizontalLayout_4 = QHBoxLayout(self.footer)
        self.horizontalLayout_4.setSpacing(0)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.frame_3 = QFrame(self.footer)
        self.frame_3.setObjectName(u"frame_3")
        self.frame_3.setFrameShape(QFrame.StyledPanel)
        self.frame_3.setFrameShadow(QFrame.Raised)
        self.verticalLayout_3 = QVBoxLayout(self.frame_3)
        self.verticalLayout_3.setSpacing(0)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.copy_btn = QPushButton(self.frame_3)
        self.copy_btn.setObjectName(u"copy_btn")
        icon9 = QIcon()
        icon9.addFile(u":/icons/Icons/copyright.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.copy_btn.setIcon(icon9)
        self.copy_btn.setIconSize(QSize(32, 32))

        self.verticalLayout_3.addWidget(self.copy_btn, 0, Qt.AlignLeft)


        self.horizontalLayout_4.addWidget(self.frame_3, 0, Qt.AlignBottom)

        self.frame_4 = QFrame(self.footer)
        self.frame_4.setObjectName(u"frame_4")
        self.frame_4.setFrameShape(QFrame.StyledPanel)
        self.frame_4.setFrameShadow(QFrame.Raised)
        self.frame_4.setMidLineWidth(0)
        self.verticalLayout_4 = QVBoxLayout(self.frame_4)
        self.verticalLayout_4.setSpacing(0)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.created_btn = QLabel(self.frame_4)
        self.created_btn.setObjectName(u"created_btn")

        self.verticalLayout_4.addWidget(self.created_btn, 0, Qt.AlignRight|Qt.AlignBottom)


        self.horizontalLayout_4.addWidget(self.frame_4, 0, Qt.AlignBottom)


        self.verticalLayout.addWidget(self.footer, 0, Qt.AlignBottom)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)
        self.slider.valueChanged.connect(self.slider_value.setNum)

        self.stackedWidget.setCurrentIndex(3)
        self.tabWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.app_name.setText("")
        self.app_icon.setText(QCoreApplication.translate("MainWindow", u"Pixlea Graph Maker", None))
        self.exit_btn.setText("")
        self.menu_btn.setText(QCoreApplication.translate("MainWindow", u"Menu", None))
        self.home_btn.setText(QCoreApplication.translate("MainWindow", u"Home", None))
        self.my_graphs_btn.setText(QCoreApplication.translate("MainWindow", u"My Graphs", None))
        self.settings_btn.setText(QCoreApplication.translate("MainWindow", u"Settings", None))
        self.help_btn.setText(QCoreApplication.translate("MainWindow", u"Help", None))
        self.about_btn.setText(QCoreApplication.translate("MainWindow", u"About", None))
        self.user_icon.setText("")
        self.user_hint.setText(QCoreApplication.translate("MainWindow", u"Enter Username And Password To Continue", None))
        self.username_box.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Enter Username....", None))
        self.password_box.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Enter Password....", None))
        self.submit_btn.setText(QCoreApplication.translate("MainWindow", u"SUBMIT", None))
        self.graph_icon.setText("")
        self.graph_hint.setText(QCoreApplication.translate("MainWindow", u"These Are Your Graphs. Select One And Click Submit To Work With It", None))
        ___qtablewidgetitem = self.user_graphs.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("MainWindow", u"Name", None));
        ___qtablewidgetitem1 = self.user_graphs.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("MainWindow", u"Id", None));
        ___qtablewidgetitem2 = self.user_graphs.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("MainWindow", u"Unit", None));
        ___qtablewidgetitem3 = self.user_graphs.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("MainWindow", u"Type", None));
        ___qtablewidgetitem4 = self.user_graphs.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("MainWindow", u"Color", None));
        self.submit_btn_2.setText(QCoreApplication.translate("MainWindow", u"SUBMIT", None))
        self.create_graph_btn.setText(QCoreApplication.translate("MainWindow", u"Create New Graph", None))
        self.edit_graph_btn.setText(QCoreApplication.translate("MainWindow", u"Edit Graph", None))
        self.label.setText("")
        self.update_hint.setText(QCoreApplication.translate("MainWindow", u"Time To Update Your Graph. Pick a Date and a Value And Click Submit", None))
        self.slider_value.setText(QCoreApplication.translate("MainWindow", u"0", None))
        self.submit_btn_3.setText(QCoreApplication.translate("MainWindow", u"SUBMIT", None))
        self.help_page_title.setText(QCoreApplication.translate("MainWindow", u"Instructions For Use", None))
        self.auth_page_btn.setText(QCoreApplication.translate("MainWindow", u"Click Here", None))
        self.auth_page_info.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p>To Authenticate Your Account.</p><p><br/></p><p align=\"center\">Enter Your Username</p><p align=\"center\">Enter Your Password</p><p align=\"center\"><br/></p><p align=\"center\">Click on the submit button. </p><p align=\"center\">(It will login your account, or create a new one if the account does not exist.)</p></body></html>", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.auth_info_page), QCoreApplication.translate("MainWindow", u"Authentication", None))
        self.graph_page_btn.setText(QCoreApplication.translate("MainWindow", u"Click Here", None))
        self.graph_page_info.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p>After Authentication, Select The Graph You Want To Work With.</p><p align=\"center\">Pick The Graph From The Table And..</p><p align=\"center\"><br/></p><p align=\"center\">Click on the submit button. </p><p align=\"center\">This Will Pick The Graph You Want To Work With. If you Like To Create A New Graph. Use The Button Below &quot;Submit&quot;</p></body></html>", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.grap_info_page), QCoreApplication.translate("MainWindow", u"Graph Selection And Creation", None))
        self.update_page_btn.setText(QCoreApplication.translate("MainWindow", u"Click Here", None))
        self.update_page_info.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p>If you don't find any graph in &quot;My Graphs&quot; tab, you need to create one.</p><p align=\"center\">To create a table you have to give the following details.</p><p align=\"center\"><br/>Graph ID: A special id for your graph (leave empty for random id)</p><p align=\"center\">Graph Name: A name for your graph</p><p align=\"center\">Unit: The unit of measurement of your graph e.g. Km, seconds, sessions.</p><p align=\"center\">Type: The type of data for your unit. </p><p align=\"center\">int= Whole numbers</p><p align=\"center\">float= numbers with decimal</p><p align=\"center\"><br/></p><p align=\"center\">Color: The color of your graph pixels</p><p align=\"center\"><br/></p><p>After you fill out your data, press submit to create your graph. Then view it in &quot;My Graphs&quot; tab, select it and then edit.</p></body></html>", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.update_info_page), QCoreApplication.translate("MainWindow", u"Updating Graph", None))
        self.title_inf.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p><span style=\" font-size:x-large; font-weight:600;\">About This App (V 1.0.0)</span></p></body></html>", None))
        self.about_page_info.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p>This app was developed solely by me, Taleeb Raza, using PySide6 and Qt Designer. All original code and design are my work.</p><h3 style=\" margin-top:14px; margin-bottom:12px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:large; font-weight:600;\">Open Source and Third-Party Components</span></h3><ul style=\"margin-top: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px; -qt-list-indent: 1;\"><li style=\" margin-top:12px; margin-bottom:12px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\">The app is open source and licensed under <span style=\" font-weight:600;\">MIT</span> License.</li><li style=\" margin-top:12px; margin-bottom:12px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\">It uses <span style=\" font-weight:600;\">PySide6</span>, which is licensed under the LGPL.</li><li style=\" margin-top:12px; margin-bottom:12px; margin-left:0px; margin-right:0px; -qt-block-inden"
                        "t:0; text-indent:0px;\">UI layouts were designed using <span style=\" font-weight:600;\">Qt Designer</span>.</li><li style=\" margin-top:12px; margin-bottom:12px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\">Fonts are provided by <span style=\" font-weight:600;\">Google Fonts</span> and are licensed under the SIL Open Font License. For details, visit Google Fonts.</li></ul><h3 style=\" margin-top:14px; margin-bottom:12px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:large; font-weight:600;\">Copyright</span></h3><p>\u00a9 2025 Taleeb Raza. All rights reserved.</p><p>While the app is open source, the code and design remain my original work. Please respect the licenses of the third-party components used.</p></body></html>", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"Choose Your App Theme", None))
        self.light_mode.setText(QCoreApplication.translate("MainWindow", u"Light Mode", None))
        self.dark_mode.setText(QCoreApplication.translate("MainWindow", u"Dark Mode", None))
        self.label_3.setText("")
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"Fill In The Data Below To Create A Graph", None))
        self.graph_id_box.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Enter Graph ID or leave Empty For Random ID", None))
        self.graph_name_box.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Enter Graph Name", None))
        self.colors.setItemText(0, QCoreApplication.translate("MainWindow", u"shibafu", None))
        self.colors.setItemText(1, QCoreApplication.translate("MainWindow", u"momiji", None))
        self.colors.setItemText(2, QCoreApplication.translate("MainWindow", u"sora", None))
        self.colors.setItemText(3, QCoreApplication.translate("MainWindow", u"ichou", None))
        self.colors.setItemText(4, QCoreApplication.translate("MainWindow", u"ajisai", None))
        self.colors.setItemText(5, QCoreApplication.translate("MainWindow", u"kuro", None))

        self.colors.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Select A Color....", None))
        self.create_btn.setText(QCoreApplication.translate("MainWindow", u"Create Graph", None))
        self.graph_unit.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Enter Unit Of Graph (Km, cycles...)", None))
        self.float_type.setText(QCoreApplication.translate("MainWindow", u"Float", None))
        self.int_type.setText(QCoreApplication.translate("MainWindow", u"Int", None))
        self.copy_btn.setText("")
        self.created_btn.setText(QCoreApplication.translate("MainWindow", u"<html><head/><body><p>Created By: Taleeb Raza</p></body></html>", None))
    # retranslateUi

