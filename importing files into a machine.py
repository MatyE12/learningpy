#drinks to access drinks snacks to access snacks pick from the list or not it gives you an answer.
import lista
import Snacks
run = True
while run != False:
    run = True
    sord = (input("Snacks or Drink?"))
    if sord == ("Drinks".lower(). strip()):
        print(lista.Sodas)
    elif sord == ("Snacks".lower(). strip()):
        print(Snacks.snacks)
    choice = input("Which one?")
    if choice == ("Back"):
        run = False
    if choice == ("MARS" or "SNICKERS" or "LION" or "MUEZLI BAR").lower() .strip():
        print("Here you go!")
    if choice == ("COLA" or "FANTA" or "APPLE JUICE").lower() .strip():
        print("Here you go!")
    if choice != ("MARS" or "SNICKERS" or "LION" or "MUEZLI BAR" or "COLA" or "FANTA" or "APPLE JUICE").lower() .strip():
        print("Sorry i couldn't understand i'm still in development")
        run = False
        run = True