import turtle
import os
import random

turtle.fd(0)
turtle.speed(0)#Hareket hızı
turtle.bgpic("space.gif")#Arkaplan görseli belirleme sadece gif
turtle.ht()#Turtle gizleme
turtle.setundobuffer(1)#Ramden tasarruf sağlar
turtle.tracer(1)#Çizim hızını arttırır
screen = turtle.Screen()
screen.register_shape("ship.gif")
class Sprite(turtle.Turtle):
    def __init__(self,spriteshape,color,startx,starty):
        turtle.Turtle.__init__(self, shape=spriteshape )#Nesne görünümünü belirleme
        self.speed(0)#Animasyon Hareket hızı
        self.penup()#Kalemi kaldırma
        self.color(color)#Nesne rengi değiştirme
        self.fd(0)# Nesneyi belirtilen mesafeye kadar hareket ettirme
        self.goto(startx,starty)#Nesnenin kordinatlarını ayarlama
        self.speed = 1

    def move(self):
        self.fd(self.speed)

        if self.xcor() > 290:
            self.setx(290)
            self.rt(60)
        if self.xcor() < -290:
            self.setx(-290)
            self.rt(60)
        if self.ycor() > 290:
            self.setx(290)
            self.rt(60)
        if self.ycor() < -290:
            self.setx(-290)
            self.rt(60)

    def is_collision(self,other):
        if (self.xcor() >= (other.xcor() - 20)) and \
        (self.xcor() <= (other.xcor() + 20)) and \
        (self.ycor() >= (other.ycor() - 20)) and \
        (self.ycor() <= (other.ycor() + 20)):
            return True
        else:
            return False

class Player(Sprite):
    def __init__(self, spriteshape, color, startx, starty):
        Sprite.__init__(self,spriteshape,color,startx,starty)
        self.speed = 4
        self.lives = 3

    def turn_left(self):
        self.lt(45)#Sola dondürme komutu

    def turn_right(self):
        self.rt(45)#Sağa dondürme komutu

    def accelerate(self):#Hızlanma komutu
        self.speed += 1

    def decelerate(self):#Yavaşlama komutu
        self.speed -= 1

class Enemy(Sprite):
    def __init__(self, spriteshape, color, startx, starty):
        Sprite.__init__(self,spriteshape,color,startx,starty)
        self.speed = 6
        self.setheading(random.randint(0,360))

class Ally(Sprite):
    def __init__(self, spriteshape, color, startx, starty):
        Sprite.__init__(self,spriteshape,color,startx,starty)
        self.speed = 8
        self.setheading(random.randint(0,360))
    def move(self):
        self.fd(self.speed)

        if self.xcor() > 290:
            self.setx(290)
            self.lt(60)
        if self.xcor() < -290:
            self.setx(-290)
            self.lt(60)
        if self.ycor() > 290:
            self.setx(290)
            self.lt(60)
        if self.ycor() < -290:
            self.setx(-290)
            self.lt(60)


class Missile(Sprite):
    def __init__(self, spriteshape, color, startx, starty):
        Sprite.__init__(self,spriteshape,color,startx,starty)
        self.shapesize(stretch_wid=0.3, stretch_len=0.3, outline=None)
        self.speed = 20
        self.status = "ready"
        self.goto(-1000, 1000)

    def fire(self):
        if self.status == "ready":
            os.system('cls')
            self.goto(player.xcor(), player.ycor())
            self.setheading(player.heading())
            self.status = "firing"

    def move(self):

        if self.status == "ready":
            self.goto(-1000, 1000)

        if self.status == "firing":
            self.fd(self.speed)

        if self.xcor() < -290 or self.xcor() > 290 or \
                self.ycor() < -290 or self.ycor() > 290:
            self.goto(-1000, 1000)
            self.status = "ready"

class Game:
    def __init__(self):
        self.level = 1
        self.score = 0
        self.state = "playing"
        self.pen = turtle.Turtle()
        self.lives = 3

    def draw_border(self):
        self.pen.speed(0)
        self.pen.color("white")
        self.pen.pensize(3)
        self.pen.penup()
        self.pen.goto(-300, 300)
        self.pen.pendown()

        for side in range(4):
            self.pen.fd(600)
            self.pen.rt(90)

        self.pen.penup()
        self.pen.ht()
        self.pen.pendown()

    def show_status(self):
        self.pen.undo()
        msg = "Score: %s" % (self.score)
        self.pen.penup()
        self.pen.goto(-300, 310)
        self.pen.write(msg, font=("Arial", 16, "normal"))
game = Game()

game.draw_border()
game.show_status()

player = Player("ship.gif",'white',0,0)
enemy = Enemy("circle",'red',-100,0)
missile = Missile("triangle",'yellow',0,0)
ally = Ally("square",'blue',0,0)

turtle.onkey(player.turn_left,'Left')#Class içerisindeki fonksiyonu aktif etmek için tuş ataması
turtle.onkey(player.turn_right,'Right')
turtle.onkey(player.accelerate,'Up')
turtle.onkey(player.decelerate,'Down')
turtle.onkey(missile.fire,'space')
turtle.listen()

while True:
    player.move()
    enemy.move()
    missile.move()
    ally.move()
    if player.is_collision(enemy):
        x = random.randint(-250,250)
        y = random.randint(-250, 250)
        enemy.goto(x, y)
        game.score -= 100
        game.show_status()
    if missile.is_collision(enemy):
        x = random.randint(-250, 250)
        y = random.randint(-250, 250)
        enemy.goto(x, y)
        missile.status = "ready"
        game.score += 100
        game.show_status()
    if missile.is_collision(ally):
        x = random.randint(-250, 250)
        y = random.randint(-250, 250)
        ally.goto(x, y)
        missile.status = "ready"
        game.score += 50
        game.show_status()

delay = raw_input("Press enter to finish. > ")