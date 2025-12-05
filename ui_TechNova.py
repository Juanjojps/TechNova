# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'TechNova.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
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
from PySide6.QtWidgets import (QAbstractSpinBox, QApplication, QComboBox, QFormLayout,
    QHeaderView, QLabel, QLineEdit, QMainWindow,
    QMenu, QMenuBar, QPushButton, QSizePolicy,
    QSpinBox, QStatusBar, QTableView, QVBoxLayout,
    QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(858, 598)
        icon = QIcon()
        icon.addFile(u"../Imagenes/TECHNOVA.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        MainWindow.setWindowIcon(icon)
        self.actionNuevo = QAction(MainWindow)
        self.actionNuevo.setObjectName(u"actionNuevo")
        self.actionAbrir = QAction(MainWindow)
        self.actionAbrir.setObjectName(u"actionAbrir")
        self.actionGuardar = QAction(MainWindow)
        self.actionGuardar.setObjectName(u"actionGuardar")
        self.actionSalir = QAction(MainWindow)
        self.actionSalir.setObjectName(u"actionSalir")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.formLayoutWidget = QWidget(self.centralwidget)
        self.formLayoutWidget.setObjectName(u"formLayoutWidget")
        self.formLayoutWidget.setGeometry(QRect(60, 90, 191, 281))
        self.formLayout = QFormLayout(self.formLayoutWidget)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.nombre = QLabel(self.formLayoutWidget)
        self.nombre.setObjectName(u"nombre")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.nombre.sizePolicy().hasHeightForWidth())
        self.nombre.setSizePolicy(sizePolicy)
        self.nombre.setScaledContents(False)
        self.nombre.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.nombre)

        self.inputNombre = QLineEdit(self.formLayoutWidget)
        self.inputNombre.setObjectName(u"inputNombre")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.inputNombre)

        self.puesto = QLabel(self.formLayoutWidget)
        self.puesto.setObjectName(u"puesto")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.puesto)

        self.boxPuesto = QComboBox(self.formLayoutWidget)
        self.boxPuesto.setObjectName(u"boxPuesto")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.boxPuesto)

        self.label = QLabel(self.formLayoutWidget)
        self.label.setObjectName(u"label")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.label)

        self.spinSalario = QSpinBox(self.formLayoutWidget)
        self.spinSalario.setObjectName(u"spinSalario")
        font = QFont()
        font.setHintingPreference(QFont.PreferDefaultHinting)
        self.spinSalario.setFont(font)
        self.spinSalario.setAutoFillBackground(False)
        self.spinSalario.setMinimum(0)
        self.spinSalario.setMaximum(50000)
        self.spinSalario.setStepType(QAbstractSpinBox.StepType.DefaultStepType)
        self.spinSalario.setValue(0)
        self.spinSalario.setDisplayIntegerBase(10)

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.spinSalario)

        self.anadir = QPushButton(self.formLayoutWidget)
        self.anadir.setObjectName(u"anadir")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.anadir)

        self.verticalLayoutWidget = QWidget(self.centralwidget)
        self.verticalLayoutWidget.setObjectName(u"verticalLayoutWidget")
        self.verticalLayoutWidget.setGeometry(QRect(400, 90, 391, 321))
        self.verticalLayout = QVBoxLayout(self.verticalLayoutWidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.labelTabla = QLabel(self.verticalLayoutWidget)
        self.labelTabla.setObjectName(u"labelTabla")
        self.labelTabla.setScaledContents(False)
        self.labelTabla.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.labelTabla)

        self.tabla = QTableView(self.verticalLayoutWidget)
        self.tabla.setObjectName(u"tabla")

        self.verticalLayout.addWidget(self.tabla)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 858, 33))
        self.menuArchivo = QMenu(self.menubar)
        self.menuArchivo.setObjectName(u"menuArchivo")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuArchivo.menuAction())
        self.menuArchivo.addAction(self.actionNuevo)
        self.menuArchivo.addAction(self.actionAbrir)
        self.menuArchivo.addAction(self.actionGuardar)
        self.menuArchivo.addAction(self.actionSalir)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Gestor de Empleados - TechNova", None))
        self.actionNuevo.setText(QCoreApplication.translate("MainWindow", u"Nuevo", None))
        self.actionAbrir.setText(QCoreApplication.translate("MainWindow", u"Abrir", None))
        self.actionGuardar.setText(QCoreApplication.translate("MainWindow", u"Guardar", None))
        self.actionSalir.setText(QCoreApplication.translate("MainWindow", u"Salir", None))
        self.nombre.setText(QCoreApplication.translate("MainWindow", u"Nombre:", None))
        self.puesto.setText(QCoreApplication.translate("MainWindow", u"Puesto:", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"Salario:", None))
        self.anadir.setText(QCoreApplication.translate("MainWindow", u"A\u00f1adir", None))
        self.labelTabla.setText(QCoreApplication.translate("MainWindow", u"Tabla de trabajadores", None))
        self.menuArchivo.setTitle(QCoreApplication.translate("MainWindow", u"Archivo", None))
    # retranslateUi

