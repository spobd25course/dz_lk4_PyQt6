import sys
from PyQt6.QtWidgets import QApplication, QWidget, QLabel
from PyQt6.QtGui import QPixmap, QFont


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.initializeUI()

    def initializeUI(self):
        """Настройте графический интерфейс приложения."""
        self.setGeometry(100, 100, 630, 640)
        self.setWindowTitle("Приветствие")
        self.setUpMainWindow()
        self.show()

    def setUpMainWindow(self):
        """Создайте QLabel для отображения в главном окне."""
        hello_label = QLabel(self)
        hello_label.setText("всем привееет!")
        hello_label.move(250, 23)

        image = r"C:/Users/user/Pictures/мопсик.jpg"
        try:
            with open(image):
                world_label = QLabel(self)
                pixmap = QPixmap(image)
                world_label.setPixmap(pixmap)
                world_label.move(0, 40)
        except FileNotFoundError as error:
            print(f"Image not found.\nError: {error}")


class MainWindo(QWidget):
    def __init__(self):
        super().__init__()
        self.initializeUI()

    def initializeUI(self):
        """Настройки графического интерфейса приложения."""
        self.setGeometry(550, 100, 1000, 1000)
        self.setWindowTitle("профиль юзера")
        self.setUpMainWindow()
        self.show()

    def createImageLabels(self):
        """Открывает файлы изображений и создаёт метки изображений."""
        images = ["C:/Users/user\Pictures\фоткамоя.jpg"]
        x_position = 0
        y_position = 0

        for image in images:
            try:
                with open(image):
                    label = QLabel(self)
                    pixmap = QPixmap(image)
                    label.setPixmap(pixmap)
                    label.move(x_position, y_position)
                    x_position += 125  # увеличиваем позицию для следующего изображения по x
                    y_position += 10  # увеличиваем позицию для следующего изображения по y
            except FileNotFoundError:
                print(f"Файл {image} не найден")
            except Exception as e:
                print(f"Ошибка при загрузке изображения {image}: {e}")

    def setUpMainWindow(self):
        """Создайте метки, которые будут отображаться в окне."""
        self.createImageLabels()
        user_label = QLabel(self)
        user_label.setText("Камилла Хаитова")
        user_label.setFont(QFont("Montserrat", 32))
        user_label.move(300, 60)

        bio_label = QLabel(self)
        bio_label.setText("Биография")
        bio_label.setFont(QFont("Montserrat", 25))
        bio_label.move(40, 720)

        about_label = QLabel(self)
        about_label.setText("Студентка 2 курса МАИ, М3О-236БВ-24")
        about_label.setWordWrap(True)
        about_label.setFont(QFont("Montserrat", 18))
        about_label.move(40, 755)

        skills_label = QLabel(self)
        skills_label.setText("Умения")
        skills_label.setFont(QFont("Montserrat", 25))
        skills_label.move(40, 810)

        languages_label = QLabel(self)
        languages_label.setText("учимся ещё..")
        languages_label.setFont(QFont("Montserrat", 18))
        languages_label.move(40, 845)

        experience_label = QLabel(self)
        experience_label.setText("Опыт")
        experience_label.setFont(QFont("Montserrat", 25))
        experience_label.move(40, 870)

        developer_label = QLabel(self)
        developer_label.setText("монтажёр в продакшене")
        developer_label.setFont(QFont("Montserrat", 18))
        developer_label.move(40, 905)

        dev_dates_label = QLabel(self)
        dev_dates_label.setText("декабрь '22 - январь '25")
        dev_dates_label.setFont(QFont("Montserrat", 18))
        dev_dates_label.move(40, 925)

        driver_label = QLabel(self)




if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window1 = MainWindo()
    sys.exit(app.exec())

