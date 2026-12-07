# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'player.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QDockWidget, QGridLayout, QHBoxLayout,
    QMainWindow, QMenu, QMenuBar, QPushButton,
    QScrollArea, QSizePolicy, QSlider, QSpacerItem,
    QStatusBar, QToolButton, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(726, 599)
        self.actionFrom_Computer = QAction(MainWindow)
        self.actionFrom_Computer.setObjectName(u"actionFrom_Computer")
        self.actionFrom_link = QAction(MainWindow)
        self.actionFrom_link.setObjectName(u"actionFrom_link")
        self.actionAudio_output_device = QAction(MainWindow)
        self.actionAudio_output_device.setObjectName(u"actionAudio_output_device")
        self.actionHide_playback_bar_after_seconds = QAction(MainWindow)
        self.actionHide_playback_bar_after_seconds.setObjectName(u"actionHide_playback_bar_after_seconds")
        self.actionAuto_detect_BPM = QAction(MainWindow)
        self.actionAuto_detect_BPM.setObjectName(u"actionAuto_detect_BPM")
        self.actionDetect_and_set_BPM = QAction(MainWindow)
        self.actionDetect_and_set_BPM.setObjectName(u"actionDetect_and_set_BPM")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.scroll_bar = QWidget(self.centralwidget)
        self.scroll_bar.setObjectName(u"scroll_bar")
        self.gridLayout_2 = QGridLayout(self.scroll_bar)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.timeline = QWidget(self.scroll_bar)
        self.timeline.setObjectName(u"timeline")
        self.horizontalSlider = QSlider(self.timeline)
        self.horizontalSlider.setObjectName(u"horizontalSlider")
        self.horizontalSlider.setGeometry(QRect(0, 0, 881, 16))
        self.horizontalSlider.setOrientation(Qt.Orientation.Horizontal)

        self.gridLayout_2.addWidget(self.timeline, 0, 0, 1, 5)


        self.verticalLayout.addWidget(self.scroll_bar)

        self.playbackcontrols = QWidget(self.centralwidget)
        self.playbackcontrols.setObjectName(u"playbackcontrols")
        self.gridLayout = QGridLayout(self.playbackcontrols)
        self.gridLayout.setObjectName(u"gridLayout")
        self.horizontalSpacer_2 = QSpacerItem(79, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout.addItem(self.horizontalSpacer_2, 0, 6, 1, 1)

        self.skipbackwardbutton = QToolButton(self.playbackcontrols)
        self.skipbackwardbutton.setObjectName(u"skipbackwardbutton")

        self.gridLayout.addWidget(self.skipbackwardbutton, 0, 2, 1, 1)

        self.set_volume = QToolButton(self.playbackcontrols)
        self.set_volume.setObjectName(u"set_volume")

        self.gridLayout.addWidget(self.set_volume, 0, 7, 1, 1)

        self.change_playback_speed = QToolButton(self.playbackcontrols)
        self.change_playback_speed.setObjectName(u"change_playback_speed")

        self.gridLayout.addWidget(self.change_playback_speed, 0, 5, 1, 1)

        self.skipforwardbutton = QToolButton(self.playbackcontrols)
        self.skipforwardbutton.setObjectName(u"skipforwardbutton")

        self.gridLayout.addWidget(self.skipforwardbutton, 0, 4, 1, 1)

        self.open_loop_queue = QToolButton(self.playbackcontrols)
        self.open_loop_queue.setObjectName(u"open_loop_queue")

        self.gridLayout.addWidget(self.open_loop_queue, 0, 9, 1, 1)

        self.pause_play = QToolButton(self.playbackcontrols)
        self.pause_play.setObjectName(u"pause_play")
        self.pause_play.setStyleSheet(u"font: 14pt \"Comic Sans MS\";")

        self.gridLayout.addWidget(self.pause_play, 0, 3, 1, 1)

        self.fullscreen = QToolButton(self.playbackcontrols)
        self.fullscreen.setObjectName(u"fullscreen")

        self.gridLayout.addWidget(self.fullscreen, 0, 10, 1, 1)

        self.horizontalSpacer_3 = QSpacerItem(241, 28, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout.addItem(self.horizontalSpacer_3, 0, 1, 1, 1)


        self.verticalLayout.addWidget(self.playbackcontrols)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menu_bar = QMenuBar(MainWindow)
        self.menu_bar.setObjectName(u"menu_bar")
        self.menuFile = QMenu(self.menu_bar)
        self.menuFile.setObjectName(u"menuFile")
        self.menuImport = QMenu(self.menuFile)
        self.menuImport.setObjectName(u"menuImport")
        self.menuSettings = QMenu(self.menu_bar)
        self.menuSettings.setObjectName(u"menuSettings")
        self.menuTools = QMenu(self.menu_bar)
        self.menuTools.setObjectName(u"menuTools")
        self.menuMetronome = QMenu(self.menuTools)
        self.menuMetronome.setObjectName(u"menuMetronome")
        MainWindow.setMenuBar(self.menu_bar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)
        self.queue_panel = QDockWidget(MainWindow)
        self.queue_panel.setObjectName(u"queue_panel")
        self.dockWidgetContents = QWidget()
        self.dockWidgetContents.setObjectName(u"dockWidgetContents")
        self.horizontalLayout = QHBoxLayout(self.dockWidgetContents)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.scrollArea = QScrollArea(self.dockWidgetContents)
        self.scrollArea.setObjectName(u"scrollArea")
        self.scrollArea.setWidgetResizable(True)
        self.scrollAreaWidgetContents = QWidget()
        self.scrollAreaWidgetContents.setObjectName(u"scrollAreaWidgetContents")
        self.verticalLayout_2 = QVBoxLayout(self.scrollAreaWidgetContents)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.add_loop = QPushButton(self.scrollAreaWidgetContents)
        self.add_loop.setObjectName(u"add_loop")

        self.verticalLayout_2.addWidget(self.add_loop)

        self.verticalSpacer = QSpacerItem(20, 446, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_2.addItem(self.verticalSpacer)

        self.scrollArea.setWidget(self.scrollAreaWidgetContents)

        self.horizontalLayout.addWidget(self.scrollArea)

        self.queue_panel.setWidget(self.dockWidgetContents)
        MainWindow.addDockWidget(Qt.DockWidgetArea.RightDockWidgetArea, self.queue_panel)

        self.menu_bar.addAction(self.menuFile.menuAction())
        self.menu_bar.addAction(self.menuSettings.menuAction())
        self.menu_bar.addAction(self.menuTools.menuAction())
        self.menuFile.addAction(self.menuImport.menuAction())
        self.menuImport.addAction(self.actionFrom_Computer)
        self.menuImport.addAction(self.actionFrom_link)
        self.menuSettings.addAction(self.actionAudio_output_device)
        self.menuSettings.addAction(self.actionHide_playback_bar_after_seconds)
        self.menuTools.addAction(self.menuMetronome.menuAction())
        self.menuMetronome.addAction(self.actionAuto_detect_BPM)
        self.menuMetronome.addAction(self.actionDetect_and_set_BPM)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.actionFrom_Computer.setText(QCoreApplication.translate("MainWindow", u"From file", None))
        self.actionFrom_link.setText(QCoreApplication.translate("MainWindow", u"From link", None))
        self.actionAudio_output_device.setText(QCoreApplication.translate("MainWindow", u"Audio output device", None))
        self.actionHide_playback_bar_after_seconds.setText(QCoreApplication.translate("MainWindow", u"Hide playback bar after _ seconds", None))
        self.actionAuto_detect_BPM.setText(QCoreApplication.translate("MainWindow", u"Input BPM Manually", None))
        self.actionDetect_and_set_BPM.setText(QCoreApplication.translate("MainWindow", u"Detect and set BPM", None))
        self.skipbackwardbutton.setText(QCoreApplication.translate("MainWindow", u"<<", None))
        self.set_volume.setText(QCoreApplication.translate("MainWindow", u"vol", None))
        self.change_playback_speed.setText(QCoreApplication.translate("MainWindow", u"Speed", None))
        self.skipforwardbutton.setText(QCoreApplication.translate("MainWindow", u">>", None))
        self.open_loop_queue.setText(QCoreApplication.translate("MainWindow", u"q", None))
        self.pause_play.setText(QCoreApplication.translate("MainWindow", u"\u25b6", None))
        self.fullscreen.setText(QCoreApplication.translate("MainWindow", u"[ ]", None))
        self.menuFile.setTitle(QCoreApplication.translate("MainWindow", u"File", None))
        self.menuImport.setTitle(QCoreApplication.translate("MainWindow", u"Import", None))
        self.menuSettings.setTitle(QCoreApplication.translate("MainWindow", u"Preferences", None))
        self.menuTools.setTitle(QCoreApplication.translate("MainWindow", u"Tools", None))
        self.menuMetronome.setTitle(QCoreApplication.translate("MainWindow", u"Metronome", None))
        self.add_loop.setText(QCoreApplication.translate("MainWindow", u"add loop", None))
    # retranslateUi

