import turtle as t
import pygame   # for music

class Doraemon:
    def __init__(self):
        self.s = t.Screen()
        self.s.setup(width=1000, height=800)

    def my_goto(self, x, y):
        t.penup()
        t.goto(x, y)
        t.pendown()

    def eyes(self):
        t.fillcolor("white")
        t.begin_fill()
        t.tracer(False)
        a = 2.5
        for i in range(120):
            if 0 <= i < 30 or 60 <= i < 90:
                a -= 0.05
                t.lt(3)
                t.fd(a)
            else:
                a += 0.05
                t.lt(3)
                t.fd(a)
        t.tracer(True)
        t.end_fill()

    def beard(self):
        self.my_goto(-32,135); t.seth(165); t.fd(60)
        self.my_goto(-32,125); t.seth(180); t.fd(60)
        self.my_goto(-32,115); t.seth(193); t.fd(60)
        self.my_goto(37,135); t.seth(15); t.fd(60)
        self.my_goto(37,125); t.seth(0); t.fd(60)
        self.my_goto(37,115); t.seth(-13); t.fd(60)

    def mouth(self):
        self.my_goto(5,148)
        t.seth(270); t.fd(100)
        t.seth(0); t.circle(120,50)
        t.seth(230); t.circle(-120,100)

    def scarf(self):
        t.fillcolor("red")
        t.begin_fill()
        t.seth(0); t.fd(200)
        t.circle(-5,90); t.fd(10)
        t.circle(-5,90); t.fd(207)
        t.circle(-5,90); t.fd(10)
        t.circle(-5,90)
        t.end_fill()

    def nose(self):
        self.my_goto(-10,158)
        t.seth(315)
        t.fillcolor("red")
        t.begin_fill()
        t.circle(20)
        t.end_fill()

    def pupil(self):
        t.seth(0)
        self.my_goto(-20,195)
        t.fillcolor("black")
        t.begin_fill()
        t.circle(13)
        t.end_fill()
        t.pensize(6)
        self.my_goto(20,205)
        t.seth(75); t.circle(-10,150)
        t.pensize(4)
        self.my_goto(-17,200)
        t.seth(0)
        t.fillcolor("white")
        t.begin_fill()
        t.circle(5)
        t.end_fill()
        self.my_goto(0,0)

    def face(self):
        t.fd(183)
        t.lt(45)
        t.fillcolor("white")
        t.begin_fill()
        t.circle(120,100)
        t.seth(180)
        t.fd(121)
        t.seth(215)
        t.circle(120,100)
        t.end_fill()
        self.my_goto(63.56,218.24)
        t.seth(90); self.eyes()
        t.seth(180); t.penup(); t.fd(60); t.pendown()
        t.seth(90); self.eyes()
        t.penup(); t.seth(180); t.fd(64)

    def head(self):
        t.penup()
        t.circle(150,40)
        t.pendown()
        t.fillcolor("blue")
        t.begin_fill()
        t.circle(150,280)
        t.end_fill()

    def start(self):
        # Head + face parts
        self.head()
        self.scarf()
        self.face()
        self.pupil()
        self.nose()
        self.mouth()
        self.beard()

        # Body
        self.my_goto(0,0)
        t.seth(0)
        t.penup()
        t.circle(150,50)
        t.pendown()
        t.seth(30); t.fd(40)
        t.seth(70); t.circle(-30,270)
        t.fillcolor("blue")
        t.begin_fill()
        t.seth(230); t.fd(80)
        t.seth(90); t.circle(1000,1)
        t.seth(-89); t.circle(-1000,10)
        t.seth(180); t.fd(70)
        t.seth(90); t.circle(30,180)
        t.seth(180); t.fd(70)
        t.seth(100); t.circle(-1000,9)
        t.seth(-86); t.circle(1000,2)
        t.seth(230); t.fd(40); t.circle(-30,230)
        t.seth(45); t.fd(81)
        t.seth(0); t.fd(203)
        t.circle(5,90); t.fd(10)
        t.circle(5,90); t.fd(7)
        t.seth(40); t.circle(150,10)
        t.seth(30); t.fd(40)
        t.end_fill()

        # Left hand
        t.seth(70)
        t.fillcolor("white")
        t.begin_fill()
        t.circle(-30)
        t.end_fill()

        # Right hand
        self.my_goto(103.74,-182.59)
        t.seth(0)
        t.fillcolor("white")
        t.begin_fill()
        t.fd(15)
        t.circle(-15,180)
        t.fd(90)
        t.circle(-15,180)
        t.fd(10)
        t.end_fill()

        self.my_goto(-96.26,-182.59)
        t.seth(180)
        t.fillcolor("white")
        t.begin_fill()
        t.fd(15)
        t.circle(15,180)
        t.fd(90)
        t.circle(15,180)
        t.fd(10)
        t.end_fill()

        # Pocket
        self.my_goto(-133.97,-91.81)
        t.seth(50)
        t.fillcolor("white")
        t.begin_fill()
        t.circle(30)
        t.end_fill()
        self.my_goto(-103.42,15.09)
        t.seth(0); t.fd(38)
        t.seth(230)
        t.begin_fill()
        t.circle(90,260)
        t.end_fill()

        # Belly
        self.my_goto(5,-40)
        t.seth(0); t.fd(70)
        t.seth(-90); t.circle(-70,180)
        t.seth(0); t.fd(70)
        self.my_goto(-103.42,15.09); t.fd(90)

        # Bell
        t.seth(70)
        t.fillcolor("yellow")
        t.begin_fill()
        t.circle(-20)
        t.end_fill()

        # Bell line
        t.seth(170)
        t.fillcolor("green")
        t.begin_fill()
        t.circle(-2,180)
        t.seth(10)
        t.circle(-100,22)
        t.circle(-2,180)
        t.seth(180-10)
        t.circle(100,22)
        t.end_fill()

        # Bell center
        t.goto(-13.42,15.09)
        t.seth(250); t.circle(20,110)
        t.seth(90); t.fd(15)
        t.dot(10)

        # Reset position
        self.my_goto(0,-150)


if __name__ == '__main__':
    # Initialize and play music
    pygame.mixer.init()
    pygame.mixer.music.load(r"C:\Users\Priya\Downloads\Python Programming\doremon.mp3")  
    pygame.mixer.music.play(-1)  # -1 = play forever in loop

    # Draw Doraemon
    t.pensize(5)
    t.speed(9)
    d = Doraemon()
    d.start()
    t.mainloop()

    # Stop music when turtle window closes
    pygame.mixer.music.stop()