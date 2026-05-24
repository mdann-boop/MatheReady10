from .database import Base, engine, SessionLocal
from .models import Task

Base.metadata.create_all(bind=engine)

db = SessionLocal()

tasks = [

    # ======================================
    # LINEARE FUNKTIONEN
    # ======================================

    Task(
        topic="Lineare Funktionen",
        question="Bestimme die Steigung der Funktion y = -3x + 7.",
        answer="-3",
        hint="Die Steigung steht vor dem x."
    ),

    Task(
        topic="Lineare Funktionen",
        question="Bestimme den y-Achsenabschnitt von y = 4x - 9.",
        answer="-9",
        hint="Der konstante Term gibt den Achsenabschnitt an."
    ),

    # ======================================
    # GLEICHUNGSSYSTEME
    # ======================================

    Task(
        topic="Gleichungssysteme",
        question="Löse: y = x + 2 und y = 2x - 1. Gib x an.",
        answer="3",
        hint="Setze beide Gleichungen gleich."
    ),

    Task(
        topic="Gleichungssysteme",
        question="Löse: y = 3x und y = x + 8. Gib x an.",
        answer="4",
        hint="Beide Gleichungen beschreiben denselben y-Wert."
    ),

    # ======================================
    # PYTHAGORAS
    # ======================================

    Task(
        topic="Pythagoras",
        question="Ein Rechteck ist 6 cm breit und 8 cm lang. Berechne die Diagonale.",
        answer="10 cm",
        hint="Die Diagonale bildet die Hypotenuse."
    ),

    Task(
        topic="Pythagoras",
        question="Ein rechtwinkliges Dreieck hat Katheten von 9 cm und 12 cm. Berechne die Hypotenuse.",
        answer="15 cm",
        hint="Nutze a² + b² = c²."
    ),

    # ======================================
    # ZINSRECHNUNG
    # ======================================

    Task(
        topic="Zinsrechnung",
        question="1000 € werden mit 3% verzinst. Wie hoch sind die Zinsen nach einem Jahr?",
        answer="30 €",
        hint="Berechne den Prozentwert."
    ),

    Task(
        topic="Zinsrechnung",
        question="500 € werden mit 4% verzinst. Wie hoch ist das Kapital nach einem Jahr?",
        answer="520 €",
        hint="Addiere die Zinsen zum Kapital."
    ),

    # ======================================
    # PROZENTRECHNUNG
    # ======================================

    Task(
        topic="Prozentrechnung",
        question="Ein Fahrrad kostet 800 €. Es gibt 15% Rabatt. Wie viel kostet das Fahrrad danach?",
        answer="680 €",
        hint="Berechne zuerst den Rabatt."
    ),

    Task(
        topic="Prozentrechnung",
        question="Der Preis eines Pullovers steigt von 50 € auf 60 €. Um wie viel Prozent steigt der Preis?",
        answer="20 %",
        hint="Vergleiche die Preisänderung mit dem ursprünglichen Preis."
    ),

    # ======================================
    # QUADRATISCHE FUNKTIONEN
    # ======================================

    Task(
        topic="Quadratische Funktionen",
        question="Berechne 4² - 3².",
        answer="7",
        hint="Berechne zuerst die Potenzen."
    ),

    Task(
        topic="Quadratische Funktionen",
        question="Berechne den Wert von x² bei x = -5.",
        answer="25",
        hint="Auch negative Zahlen können quadriert werden."
    ),

    # ======================================
    # VOLUMEN
    # ======================================

    Task(
        topic="Volumen",
        question="Ein Würfel hat die Kantenlänge 4 cm. Berechne das Volumen.",
        answer="64 cm³",
        hint="Volumen Würfel = a³."
    ),

    Task(
        topic="Volumen",
        question="Ein Quader ist 5 cm lang, 3 cm breit und 2 cm hoch. Berechne das Volumen.",
        answer="30 cm³",
        hint="Multipliziere Länge, Breite und Höhe."
    ),

    # ======================================
    # WAHRSCHEINLICHKEIT
    # ======================================

    Task(
        topic="Wahrscheinlichkeit",
        question="Ein Würfel wird einmal geworfen. Wie groß ist die Wahrscheinlichkeit für eine gerade Zahl?",
        answer="50 %",
        hint="Wie viele günstige Ergebnisse gibt es?"
    ),

    Task(
        topic="Wahrscheinlichkeit",
        question="Wie groß ist die Wahrscheinlichkeit, bei einem Würfel eine 1 zu würfeln?",
        answer="16.7 %",
        hint="1 von 6 Möglichkeiten."
    ),

    # ======================================
    # TERME
    # ======================================

    Task(
        topic="Terme",
        question="Vereinfache: 3x + 2x - x",
        answer="4x",
        hint="Fasse gleichartige Terme zusammen."
    ),

    Task(
        topic="Terme",
        question="Vereinfache: 5a - 2a + 7a",
        answer="10a",
        hint="Addiere die Koeffizienten."
    ),

]

db.add_all(tasks)
db.commit()

print("LehrplanPLUS Klasse 9 Aufgaben gespeichert 🚀")