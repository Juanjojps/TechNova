import sys

from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QPushButton, QLabel,QLineEdit,QStatusBar,
                                QFormLayout, QWidget, QTableWidget,  QTableWidgetItem, QHeaderView)

from PySide6.QtCore import Qt
from PySide6.QtGui import QStandardItemModel, QStandardItem
from ui_TechNova import Ui_MainWindow




class Ventana(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.setWindowTitle("Gestor de Empleados - TechNova")
        

        self.configurar_tabla()

        
        
        self.boxPuesto.addItems(['Desarrollador', 'Diseñador', 'Gerente'])

        # Botón para borrar la última fila
        self.borrar = QPushButton("Borrar último")
        # Colocar el botón en la siguiente fila del formulario (FieldRole)
        # Usamos ItemRole para mantener consistencia con el diseño generado
        self.formLayout.setWidget(4, QFormLayout.ItemRole.FieldRole, self.borrar)
        self.borrar.clicked.connect(self.borrar_ultimo)

    def configurar_tabla(self):
        # Crear el modelo de datos para QTableView
        self.modelo = QStandardItemModel()

        # Configurar headers de columnas
        headers = ['Nombre', 'Puesto', 'Salario']
        self.modelo.setHorizontalHeaderLabels(headers)

        # Asignar el modelo a la tabla
        self.tabla.setModel(self.modelo)

        # Ajustar el tamaño de las columnas
        self.tabla.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

        self.anadir.clicked.connect(self.agregar_datos)

    def agregar_datos(self):
        # Leer valores
        nombre = self.inputNombre.text().strip()
        puesto = self.boxPuesto.currentText()
        salario = self.spinSalario.value()

        if not nombre:
            self.statusbar.showMessage("Error: El nombre no puede estar vacío", 3000)
            return

        # Crear QStandardItem una sola vez por celda. QStandardItem espera texto,
        # así que convertimos salario a string.
        item_nombre = QStandardItem(nombre)
        item_puesto = QStandardItem(puesto)
        item_salario = QStandardItem(str(salario))

        # Añadir la fila al modelo
        self.modelo.appendRow([item_nombre, item_puesto, item_salario])
        self.statusbar.showMessage(f"Añadido: {nombre} - {puesto} - {salario}€", 3000)

        # Limpiar/ajustar los controles de entrada para mejor UX
        self.inputNombre.clear()
        self.spinSalario.setValue(0)
        if self.boxPuesto.count() > 0:
            self.boxPuesto.setCurrentIndex(0)

        self.statusBar().showMessage("Empleado añadido.")

    def borrar_ultimo(self):
        """Eliminar la última fila del modelo si existe."""
        filas = self.modelo.rowCount()
        if filas > 0:
            # Obtener los datos de la última fila antes de borrarla
            nombre = self.modelo.data(self.modelo.index(filas - 1, 0))
            puesto = self.modelo.data(self.modelo.index(filas - 1, 1))
            salario = self.modelo.data(self.modelo.index(filas - 1, 2))
            
            self.modelo.removeRow(filas - 1)
            self.statusbar.showMessage(f"Eliminado: {nombre} - {puesto} - {salario}", 3000)
        else:
            self.statusbar.showMessage("No hay filas para eliminar", 3000)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = Ventana()
    w.show()
    sys.exit(app.exec())