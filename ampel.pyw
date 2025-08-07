import tkinter as tk

#------------------------------------------------------------------------------
# Klasse
#------------------------------------------------------------------------------

class Ampel(tk.Frame):
    __slots__ = ("__zustand", "labelRot", "labelGelb", "labelGruen")

    def __init__(self, master, anfangszustand, **kwargs):
        super().__init__(master, **kwargs)
        self.__zustand = anfangszustand
        self.configure(background='darkgray')

        # Erzeuge die drei Labels für die Lampen
        self.labelRot = tk.Label(self, background='gray')
        self.labelRot.place(x=10, y=10, width=20, height=20)
        self.labelGelb = tk.Label(self, background='gray')
        self.labelGelb.place(x=10, y=40, width=20, height=20)
        self.labelGruen = tk.Label(self, background='gray')
        self.labelGruen.place(x=10, y=70, width=20, height=20)

        # Initiale Anzeige
        self.anzeigeAktualisieren()

    def schalten(self):
        if self.__zustand == 'rot':
            self.__zustand = 'rotgelb'
        elif self.__zustand == 'rotgelb':
            self.__zustand = 'gruen'
        elif self.__zustand == 'gruen':
            self.__zustand = 'gelb'
        elif self.__zustand == 'gelb':
            self.__zustand = 'rot'
        self.anzeigeAktualisieren()

    def getLampen(self):
        if self.__zustand == 'rot':
            return (True, False, False)
        elif self.__zustand == 'rotgelb':
            return (True, True, False)
        elif self.__zustand == 'gruen':
            return (False, False, True)
        elif self.__zustand == 'gelb':
            return (False, True, False)

    def getZustand(self):
        return self.__zustand

    def aendereZustand(self, z):
        self.__zustand = z
        self.anzeigeAktualisieren()

    def anzeigeAktualisieren(self):
        lampeRot, lampeGelb, lampeGruen = self.getLampen()
        self.labelRot.config(background='red' if lampeRot else 'gray')
        self.labelGelb.config(background='yellow' if lampeGelb else 'gray')
        self.labelGruen.config(background='green' if lampeGruen else 'gray')

#------------------------------------------------------------------------------
# Hauptprogramm
#------------------------------------------------------------------------------

def buttonWeiterClick():
    ampel1.schalten()
    ampel2.schalten()

if __name__ == '__main__':
    root = tk.Tk()
    root.title("Ampel")
    root.geometry("200x200")

    # Erzeuge Ampeln
    ampel1 = Ampel(root, 'rot')
    ampel1.place(x=40, y=20, width=40, height=100)
    ampel2 = Ampel(root, 'gruen')
    ampel2.place(x=120, y=20, width=40, height=100)

    # Button, der die Ampeln schaltet
    buttonWeiter = tk.Button(root, text="weiter", command=buttonWeiterClick)
    buttonWeiter.place(x=50, y=150, width=100, height=20)

    root.mainloop()
