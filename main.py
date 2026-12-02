import sys

from PyQt6.QtWidgets import QApplication

from pet_window import PetWindow


if __name__ == "__main__":

    app = QApplication(sys.argv)

    pet = PetWindow()

    pet.show()

    sys.exit(app.exec())