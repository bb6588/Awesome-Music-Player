# -*- coding: utf-8 -*-

################################################################################
# Form generated from reading UI file 'player.ui'
##
# Created by: Qt User Interface Compiler version 6.12.1
##
# WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
                            QMetaObject, QObject, QPoint, QRect,
                            QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
                           QCursor, QFont, QFontDatabase, QGradient,
                           QIcon, QImage, QKeySequence, QLinearGradient,
                           QPainter, QPalette, QPixmap, QRadialGradient,
                           QTransform)
from PySide6.QtWidgets import (QApplication, QDockWidget, QHBoxLayout, QLabel,
                               QMainWindow, QMenu, QMenuBar, QPushButton,
                               QScrollArea, QSizePolicy, QSlider, QSpacerItem,
                               QStatusBar, QToolButton, QVBoxLayout, QWidget)


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(730, 554)
        self.actionFrom_Computer = QAction(MainWindow)
        self.actionFrom_Computer.setObjectName(u"actionFrom_Computer")
        self.actionFrom_link = QAction(MainWindow)
        self.actionFrom_link.setObjectName(u"actionFrom_link")
        self.actionAudio_output_device = QAction(MainWindow)
        self.actionAudio_output_device.setObjectName(
            u"actionAudio_output_device")
        self.actionHide_playback_bar_after_seconds = QAction(MainWindow)
        self.actionHide_playback_bar_after_seconds.setObjectName(
            u"actionHide_playback_bar_after_seconds")
        self.actionAuto_detect_BPM = QAction(MainWindow)
        self.actionAuto_detect_BPM.setObjectName(u"actionAuto_detect_BPM")
        self.actionDetect_and_set_BPM = QAction(MainWindow)
        self.actionDetect_and_set_BPM.setObjectName(
            u"actionDetect_and_set_BPM")
        self.actionnone = QAction(MainWindow)
        self.actionnone.setObjectName(u"actionnone")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setSpacing(0)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.video_widget = QWidget(self.centralwidget)
        self.video_widget.setObjectName(u"video_widget")
        sizePolicy = QSizePolicy(
            QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(1)
        sizePolicy.setHeightForWidth(
            self.video_widget.sizePolicy().hasHeightForWidth())
        self.video_widget.setSizePolicy(sizePolicy)
        self.video_widget.setMinimumSize(QSize(320, 180))
        self.video_widget.setAutoFillBackground(False)
        self.video_widget.setStyleSheet(u"background-color:rgb(13, 13, 13)")
        self.horizontalLayout_2 = QHBoxLayout(self.video_widget)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.label = QLabel(self.video_widget)
        self.label.setObjectName(u"label")
        self.label.setStyleSheet(u"color: rgb(241, 241, 241);\n"
                                 "font-size: 16px;\n"
                                 "background-color: transparent")

        self.horizontalLayout_2.addWidget(
            self.label, 0, Qt.AlignmentFlag.AlignHCenter)

        self.verticalLayout.addWidget(self.video_widget)

        self.containerformain = QWidget(self.centralwidget)
        self.containerformain.setObjectName(u"containerformain")
        sizePolicy1 = QSizePolicy(
            QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Maximum)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(
            self.containerformain.sizePolicy().hasHeightForWidth())
        self.containerformain.setSizePolicy(sizePolicy1)
        self.verticalLayout_3 = QVBoxLayout(self.containerformain)
        self.verticalLayout_3.setSpacing(2)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(6, 2, 6, 4)
        self.timeline = QWidget(self.containerformain)
        self.timeline.setObjectName(u"timeline")
        sizePolicy2 = QSizePolicy(
            QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(
            self.timeline.sizePolicy().hasHeightForWidth())
        self.timeline.setSizePolicy(sizePolicy2)
        self.timelineLayout = QHBoxLayout(self.timeline)
        self.timelineLayout.setObjectName(u"timelineLayout")
        self.timelineLayout.setContentsMargins(0, 0, 0, 0)
        self.horizontalSlider = QSlider(self.timeline)
        self.horizontalSlider.setObjectName(u"horizontalSlider")
        self.horizontalSlider.setOrientation(Qt.Orientation.Horizontal)

        self.timelineLayout.addWidget(self.horizontalSlider)

        self.verticalLayout_3.addWidget(self.timeline)

        self.playbackcontrols = QWidget(self.containerformain)
        self.playbackcontrols.setObjectName(u"playbackcontrols")
        sizePolicy2.setHeightForWidth(
            self.playbackcontrols.sizePolicy().hasHeightForWidth())
        self.playbackcontrols.setSizePolicy(sizePolicy2)
        self.gridLayout = QHBoxLayout(self.playbackcontrols)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.horizontalSpacer_3 = QSpacerItem(
            40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout.addItem(self.horizontalSpacer_3)

        self.skipbackwardbutton = QToolButton(self.playbackcontrols)
        self.skipbackwardbutton.setObjectName(u"skipbackwardbutton")

        self.gridLayout.addWidget(self.skipbackwardbutton)

        self.pause_play = QToolButton(self.playbackcontrols)
        self.pause_play.setObjectName(u"pause_play")
        self.pause_play.setStyleSheet(u"font: 14pt ")
        self.pause_play.setCheckable(True)

        self.gridLayout.addWidget(self.pause_play)

        self.skipforwardbutton = QToolButton(self.playbackcontrols)
        self.skipforwardbutton.setObjectName(u"skipforwardbutton")

        self.gridLayout.addWidget(self.skipforwardbutton)

        self.change_playback_speed = QToolButton(self.playbackcontrols)
        self.change_playback_speed.setObjectName(u"change_playback_speed")

        self.gridLayout.addWidget(self.change_playback_speed)

        self.set_volume = QToolButton(self.playbackcontrols)
        self.set_volume.setObjectName(u"set_volume")

        self.gridLayout.addWidget(self.set_volume)

        self.horizontalSpacer_2 = QSpacerItem(
            0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout.addItem(self.horizontalSpacer_2)

        self.AB_loop = QToolButton(self.playbackcontrols)
        self.AB_loop.setObjectName(u"AB_loop")
        self.AB_loop.setCheckable(True)

        self.gridLayout.addWidget(self.AB_loop)

        self.loop_video = QToolButton(self.playbackcontrols)
        self.loop_video.setObjectName(u"loop_video")
        self.loop_video.setCheckable(True)

        self.gridLayout.addWidget(self.loop_video)

        self.fullscreen = QToolButton(self.playbackcontrols)
        self.fullscreen.setObjectName(u"fullscreen")

        self.gridLayout.addWidget(self.fullscreen)

        self.verticalLayout_3.addWidget(self.playbackcontrols)

        self.verticalLayout.addWidget(self.containerformain)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menu_bar = QMenuBar(MainWindow)
        self.menu_bar.setObjectName(u"menu_bar")
        self.menuFile = QMenu(self.menu_bar)
        self.menuFile.setObjectName(u"menuFile")
        self.menuImport = QMenu(self.menuFile)
        self.menuImport.setObjectName(u"menuImport")
        self.menuOpen_recent = QMenu(self.menuFile)
        self.menuOpen_recent.setObjectName(u"menuOpen_recent")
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
        self.queue_panel.setMinimumSize(QSize(148, 100))
        self.dockWidgetContents = QWidget()
        self.dockWidgetContents.setObjectName(u"dockWidgetContents")
        self.horizontalLayout = QHBoxLayout(self.dockWidgetContents)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.scrollArea = QScrollArea(self.dockWidgetContents)
        self.scrollArea.setObjectName(u"scrollArea")
        self.scrollArea.setWidgetResizable(True)
        self.scrollAreaWidgetContents = QWidget()
        self.scrollAreaWidgetContents.setObjectName(
            u"scrollAreaWidgetContents")
        self.verticalLayout_2 = QVBoxLayout(self.scrollAreaWidgetContents)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.add_loop = QPushButton(self.scrollAreaWidgetContents)
        self.add_loop.setObjectName(u"add_loop")

        self.verticalLayout_2.addWidget(self.add_loop)

        self.label_2 = QLabel(self.scrollAreaWidgetContents)
        self.label_2.setObjectName(u"label_2")

        self.verticalLayout_2.addWidget(self.label_2)

        self.verticalSpacer = QSpacerItem(
            20, 446, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_2.addItem(self.verticalSpacer)

        self.scrollArea.setWidget(self.scrollAreaWidgetContents)

        self.horizontalLayout.addWidget(self.scrollArea)

        self.queue_panel.setWidget(self.dockWidgetContents)
        MainWindow.addDockWidget(
            Qt.DockWidgetArea.RightDockWidgetArea, self.queue_panel)

        self.menu_bar.addAction(self.menuFile.menuAction())
        self.menu_bar.addAction(self.menuSettings.menuAction())
        self.menu_bar.addAction(self.menuTools.menuAction())
        self.menuFile.addAction(self.menuImport.menuAction())
        self.menuFile.addAction(self.menuOpen_recent.menuAction())
        self.menuImport.addAction(self.actionFrom_Computer)
        self.menuImport.addAction(self.actionFrom_link)
        self.menuSettings.addAction(self.actionAudio_output_device)
        self.menuTools.addAction(self.menuMetronome.menuAction())
        self.menuMetronome.addAction(self.actionAuto_detect_BPM)
        self.menuMetronome.addAction(self.actionDetect_and_set_BPM)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate(
            "MainWindow", u"MainWindow", None))
        self.actionFrom_Computer.setText(
            QCoreApplication.translate("MainWindow", u"From file", None))
        self.actionFrom_link.setText(
            QCoreApplication.translate("MainWindow", u"From link", None))
        self.actionAudio_output_device.setText(
            QCoreApplication.translate("MainWindow", u"Audio output device", None))
        self.actionHide_playback_bar_after_seconds.setText(QCoreApplication.translate(
            "MainWindow", u"Hide playback bar after _ seconds", None))
        self.actionAuto_detect_BPM.setText(QCoreApplication.translate(
            "MainWindow", u"Input BPM Manually", None))
        self.actionDetect_and_set_BPM.setText(
            QCoreApplication.translate("MainWindow", u"Detect and set BPM", None))
        self.actionnone.setText(
            QCoreApplication.translate("MainWindow", u"none", None))
        self.label.setText(QCoreApplication.translate(
            "MainWindow", u"No video media loaded.", None))
        self.skipbackwardbutton.setText(
            QCoreApplication.translate("MainWindow", u"<<", None))
        self.pause_play.setText(QCoreApplication.translate(
            "MainWindow", u"\u25b6", None))
        self.skipforwardbutton.setText(
            QCoreApplication.translate("MainWindow", u">>", None))
        self.change_playback_speed.setText(
            QCoreApplication.translate("MainWindow", u"Speed", None))
        self.set_volume.setText(
            QCoreApplication.translate("MainWindow", u"Vol", None))
        self.AB_loop.setText(
            QCoreApplication.translate("MainWindow", u"AB", None))
        self.loop_video.setText(QCoreApplication.translate(
            "MainWindow", u"\u2940", None))
        self.fullscreen.setText(
            QCoreApplication.translate("MainWindow", u"[ ]", None))
        self.menuFile.setTitle(
            QCoreApplication.translate("MainWindow", u"File", None))
        self.menuImport.setTitle(
            QCoreApplication.translate("MainWindow", u"Import", None))
        self.menuOpen_recent.setTitle(QCoreApplication.translate(
            "MainWindow", u"Open recent...", None))
        self.menuSettings.setTitle(QCoreApplication.translate(
            "MainWindow", u"Preferences", None))
        self.menuTools.setTitle(
            QCoreApplication.translate("MainWindow", u"Tools", None))
        self.menuMetronome.setTitle(
            QCoreApplication.translate("MainWindow", u"Metronome", None))
        self.queue_panel.setWindowTitle(QCoreApplication.translate(
            "MainWindow", u"Loop Sections Queue", None))
        self.add_loop.setText(QCoreApplication.translate(
            "MainWindow", u"add loop", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"[This feature will  be \n"
                                                        "been added in a \n"
                                                        "future release]", None))
    # retranslateUi
