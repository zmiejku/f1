import platform
import random
import turtle

# Próba załadowania dźwięku dla Windows
if platform.system() == "Windows":
    import winsound


def zagraj_dzwiek():
    if platform.system() == "Windows":
        winsound.Beep(587, 90)  # Dźwięk D5 (wyższy, bardziej wyścigowy ton)
        winsound.Beep(880, 140)  # Dźwięk A5
    else:
        print("\a", end="", flush=True)


# Konfiguracja okna
okno = turtle.Screen()
okno.title("Wyścig F1 - Zbieranie Gwiazdek")
okno.bgcolor("#ECEFF1")  # Jasnoszare tło przypominające tor asfaltowy
okno.setup(width=700, height=700)

# Rejestracja kształtu bolidu F1 (PIONOWO - przód skierowany w górę osi Y)
f1_ksztalt = turtle.Shape("compound")

# Tylny spojler (szeroki prostokąt na dole)
tylny_spojler = ((-16, -28), (16, -28), (16, -22), (-16, -22))
f1_ksztalt.addcomponent(tylny_spojler, "#B71C1C", "black")

# Główny kadłub bolidu (zwężający się ku przodowi nos)
kadlub = (
    (-11, -22),
    (11, -22),
    (11, -2),
    (4, 24),
    (-4, 24),
    (-11, -2),
)
f1_ksztalt.addcomponent(kadlub, "#E53935", "black")

# Przedni spojler (wąski element na samym szczycie nosa)
przedni_spojler = ((-15, 22), (15, 22), (15, 27), (-15, 27))
f1_ksztalt.addcomponent(przedni_spojler, "#FFFFFF", "black")

# Kokpit (czarne wnętrze)
kokpit = ((-5, -10), (5, -10), (4, 4), (-4, 4))
f1_ksztalt.addcomponent(kokpit, "#212121", "black")

# Kask kierowcy (żółta kropka w kokpicie)
kask = ((-3, -5), (3, -5), (3, 1), (-3, 1))
f1_ksztalt.addcomponent(kask, "#FFEB3B", "black")

# Koła F1 (szerokie z tyłu, nieco węższe z przodu, odsłonięte)
kolo_pt = ((12, -21), (19, -21), (19, -9), (12, -9))  # Prawe tylne
kolo_lt = ((-19, -21), (-12, -21), (-12, -9), (-19, -9))  # Lewe tylne
kolo_pp = ((10, 9), (16, 9), (16, 19), (10, 19))  # Prawe przednie
kolo_lp = ((-16, 9), (-10, 9), (-10, 19), (-16, 19))  # Lewe przednie

for k in [kolo_pt, kolo_lt, kolo_pp, kolo_lp]:
    f1_ksztalt.addcomponent(k, "#212121", "black")

okno.register_shape("bolid_f1", f1_ksztalt)

# Postać gracza (Bolid F1)
gracz = turtle.Turtle()
gracz.shape("bolid_f1")
gracz.shapesize(2.2, 2.2)
gracz.penup()
gracz.speed(0)
gracz.setheading(90)  # Ustawienie bolidu przodem do góry na starcie

# Cel do zebrania (np. puchar / paliwo / gwiazdka)
nagroda = turtle.Turtle()
nagroda.shape("circle")
nagroda.color("#FFC107")
nagroda.shapesize(2.5, 2.5)
nagroda.penup()
nagroda.speed(0)
nagroda.goto(120, 120)

# Licznik punktów
punkty = 0
napis = turtle.Turtle()
napis.hideturtle()
napis.penup()
napis.goto(0, 290)
napis.write(
    f"Punkty F1: {punkty}", align="center", font=("Arial", 24, "bold")
)

KROK = 45


def w_gore():
    gracz.setheading(90)
    if gracz.ycor() < 250:
        gracz.forward(KROK)
    sprawdz_kolizje()


def w_dol():
    gracz.setheading(270)
    if gracz.ycor() > -250:
        gracz.forward(KROK)
    sprawdz_kolizje()


def w_lewo():
    gracz.setheading(180)
    if gracz.xcor() > -250:
        gracz.forward(KROK)
    sprawdz_kolizje()


def w_prawo():
    gracz.setheading(0)
    if gracz.xcor() < 250:
        gracz.forward(KROK)
    sprawdz_kolizje()


def sprawdz_kolizje():
    global punkty
    if gracz.distance(nagroda) < 60:
        punkty += 1
        zagraj_dzwiek()

        x = random.randint(-230, 230)
        y = random.randint(-230, 230)
        nagroda.goto(x, y)

        kolory = ["#FFC107", "#00BCD4", "#8BC34A", "#FF5722", "#E91E63"]
        nagroda.color(random.choice(kolory))

        napis.clear()
        pochwaly = [
            "Wziuuu!",
            "Super wyścig!",
            "Mistrz F1!",
            "Ale szybko!",
            "Brawo!",
        ]
        napis.write(
            f"{random.choice(pochwaly)} Wynik: {punkty}",
            align="center",
            font=("Arial", 24, "bold"),
        )


# Podpięcie strzałek
okno.listen()
okno.onkey(w_gore, "Up")
okno.onkey(w_dol, "Down")
okno.onkey(w_lewo, "Left")
okno.onkey(w_prawo, "Right")

okno.mainloop()
