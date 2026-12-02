import os

from PyQt6.QtCore import QTimer, Qt
from PyQt6.QtGui import QPixmap



class AnimationController:


    def __init__(self,label):

        self.label = label

        self.timer = QTimer()

        self.timer.timeout.connect(
            self.next_frame
        )


        self.frames=[]

        self.index=0



    def play(self,name):


        folder=os.path.join(
            "assets",
            "character",
            name
        )


        self.frames=[]


        if not os.path.exists(folder):

            print(
                "找不到动画:",
                folder
            )

            return



        for file in sorted(
            os.listdir(folder)
        ):

            if file.endswith(".png"):

                self.frames.append(
                    os.path.join(
                        folder,
                        file
                    )
                )


        self.index=0


        self.timer.start(
            150
        )



    def next_frame(self):


        if not self.frames:

            return



        img=QPixmap(
            self.frames[self.index]
        )


        img=img.scaled(
            300,
            300,
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation
        )


        self.label.setPixmap(
            img
        )


        self.index+=1


        if self.index>=len(self.frames):

            self.index=0