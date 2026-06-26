import sys
from clases_load.load_dialogo import Dialogo
from PyQt5.QtWidgets import QApplication
from clases_load_dialogo_suma import DialogoSuma
def main():
    app = QApplication(sys.argv)
    dialogo = Dialogo()
    dialogo.show()
    sys.exit(app.exec_())

if __name__ == "__main__": elif
    main()