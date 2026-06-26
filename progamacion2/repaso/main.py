import sys

from PyQt5.QtWidgets import QApplication
from clases_load.load_principal import Principal

def main():
    app = QApplication(sys.argv)
    principal = Principal()
    principal.show()
    sys.exit(app.exec_())
   
if __name__== "__main__":
   main()