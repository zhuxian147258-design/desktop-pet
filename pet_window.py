import random


from PyQt6.QtWidgets import QWidget,QLabel,QMenu

from PyQt6.QtCore import Qt,QPoint,QTimer

from PyQt6.QtGui import QAction


from animation import AnimationController



class PetWindow(QWidget):


    def __init__(self):

        super().__init__()



        # 窗口

        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.WindowStaysOnTopHint |
            Qt.WindowType.Tool
        )


        self.setAttribute(
            Qt.WidgetAttribute.WA_TranslucentBackground
        )


        self.resize(
            300,
            300
        )


        self.setMouseTracking(True)



        # 图片

        self.label=QLabel(self)


        self.label.setGeometry(
            0,
            0,
            300,
            300
        )


        # 鼠标穿透图片

        self.label.setAttribute(
            Qt.WidgetAttribute.WA_TransparentForMouseEvents
        )



        # 动画

        self.animation=AnimationController(
            self.label
        )


        self.animation.play(
            "idle"
        )



        # 拖动

        self.drag_position=QPoint()



        # 自动动作

        self.time=0


        self.timer=QTimer()

        self.timer.timeout.connect(
            self.auto_action
        )

        self.timer.start(
            1000
        )



        # 默认位置

        self.move(
            1500,
            600
        )




    # 拖动

    def mousePressEvent(self,event):

        if event.button()==Qt.MouseButton.LeftButton:

            self.drag_position=(
                event.globalPosition().toPoint()
                -
                self.frameGeometry().topLeft()
            )



    def mouseMoveEvent(self,event):

        if event.buttons()==Qt.MouseButton.LeftButton:

            self.move(
                event.globalPosition().toPoint()
                -
                self.drag_position
            )



    # 双击

    def mouseDoubleClickEvent(self,event):

        self.animation.play(
            "wave"
        )



    # 靠近

    def enterEvent(self,event):

        self.animation.play(
            "peek"
        )



    def leaveEvent(self,event):

        self.animation.play(
            "idle"
        )



    # 自动

    def auto_action(self):

        self.time+=1


        if self.time>=30:


            action=random.choice(
                [
                    "sleep",
                    "jump"
                ]
            )


            self.animation.play(
                action
            )


            self.time=0



    # 右键

    def contextMenuEvent(self,event):


        menu=QMenu(self)


        close=QAction(
            "退出",
            self
        )


        close.triggered.connect(
            self.close
        )


        menu.addAction(
            close
        )


        menu.exec(
            event.globalPos()
        )