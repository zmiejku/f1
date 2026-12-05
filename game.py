import random
import turtle

# Konfiguracja okna
okno = turtle.Screen()
okno.title("Głodny Żółwik - Nauka Strzałek")
okno.bgcolor("#E0F7FA")  # Jasnoniebieskie, spokojne tło
okno.setup(width=700, height=700)

# Postać gracza (Żółw)
gracz = turtle.Turtle()
gracz.shape("turtle")
gracz.color("green")
gracz.shapesize(3, 3)  # Bardzo duży rozmiar dla 4-latka
gracz.penup()
gracz.speed(0)

# Cel do zebrania (Jabłko)
jablko = turtle.Turtle()
jablko.shape("circle")
jablko.color("red")
jablko.shapesize(2.5, 2.5)
jablko.penup()
jablko.speed(0)
jablko.goto(100, 100)

# Licznik punktów i komunikaty
punkty = 0
napis = turtle.Turtle()
napis.hideturtle()
napis.penup()
napis.goto(0, 290)
napis.write(f"Zebrane jabłka: {punkty}", align="center", font=("Arial", 24, "bold"))

# Krok ruchu (duży, żeby dziecko widziało efekt pojedynczego kliknięcia)
KROK = 40

def w_gore():
    gracz.setheading(90)
    if gracz.ycor() < 260:
        gracz.forward(KROK)
    sprawdz_kolizje()

def w_dol():
    gracz.setheading(270)
    if gracz.ycor() > -260:
        gracz.forward(KROK)
    sprawdz_kolizje()

def w_lewo():
    gracz.setheading(180)
    if gracz.xcor() > -260:
        gracz.forward(KROK)
    sprawdz_kolizje()

def w_prawo():
    gracz.setheading(0)
    if gracz.xcor() < 260:
        gracz.forward(KROK)
    sprawdz_kolizje()

def sprawdz_kolizje():
    global punkty
    # Sprawdza, czy żółw jest blisko jabłka (duży margines błędu dla malucha)
    if gracz.distance(jablko) < 55:
        punkty += 1
        
        # Przeniesienie jabłka w nowe miejsce
        x = random.randint(-240, 240)
        y = random.randint(-240, 240)
        jablko.goto(x, y)
        
        # Aktualizacja wyniku i zachęta
        napis.clear()
        pochwaly = ["Super!", "Brawo!", "Mniam!", "Świetnie!", "Pycha!"]
        napis.write(f"{random.choice(pochwaly)} Jabłka: {punkty}", align="center", font=("Arial", 24, "bold"))

# Podpięcie strzałek
okno.listen()
okno.onkey(w_gore, "Up")
okno.onkey(w_dol, "Down")
okno.onkey(w_lewo, "Left")
okno.onkey(w_prawo, "Right")

okno.mainloop()
