# Vul hier de namen van je duo in (of enkel je eigen naam als je alleen werkt)
# Naam 1: Kees Knol
# Naam 2: Finn Ooteman

# Imports
import random # importeert de random module voor het gooien van een dobbelsteen
import pygame # importeert de pygame module voor het maken van een GUI
import time
# --------------- Globale variabelen ---------------
#bord afbeelding laden
bord_afbeelding = pygame.image.load("Ganzenbord.png")
#alle mogelijke vakjes
vakjes = [[160, 683], [286, 683], [356, 683], [415, 683], [482, 683], [545, 683],
[618, 683], [692, 683], [758, 683], [828, 643], [895, 598], [937, 549], [965, 489],
[982, 430], [982, 353], [968, 283], [944, 220], [905, 167], [833, 111], [744, 66],
[664, 62], [597, 62], [536, 62], [464, 62], [398, 62], [335, 62], [265, 66], [198, 94],
[142, 129], [104, 174], [83, 227], [65, 283], [65, 367], [83, 435], [116, 491], [160, 535],
[216, 570], [282, 587], [342, 587], [405, 587], [468, 587], [536, 587], [615, 587],
[692, 587], [755, 578], [816, 528], [863, 458], [877, 402], [874, 335], [856, 283],
[804, 202], [737, 160], [632, 157], [545, 157], [468, 157], [394, 157], [328, 157],
[265, 167], [195, 223], [167, 325], [188, 403], [221, 454], [282, 482], [413, 456]]

ganzen =[5, 9, 14, 18, 23, 27, 32, 36, 41, 45, 50, 54, 59]
speciale_tekst=""
#pion posities
pion_positie = [0, 0]

#wie is er aan de beurt (0 is speler 1, 1 is speler 2)
beurt=0
oude_beurt=0 #houdt vorige beurt bij

#bepaald of er een winnaar is (none als er geen winnaar is anders 1 of 0)
winnaar = None

#bepaalt worp waarde van de dobbelsteen (0 als nog niet gegoid is)
worp = 0
# ---------- Pygame Initialisatie ----------
#Initialiseert Pygame
pygame.init()
pygame.mixer.init()

#bepaalt groote scherm
WINDOW_SIZE = [1200, 800]

#maakt het speelscherm aan met de groote van WINDOW_SIZE
screen = pygame.display.set_mode(WINDOW_SIZE)

#geeft de screen een naam
pygame.display.set_caption("Ganzenborden")

#zorgt dat totdat er op een kruisje wordt geklikt het spel niet eindigt
done = False
# --------------- Functies ---------------
#defenieert de functie voor het doorgeven van de beurt
def beurt_doorgeven(beurt):
    if beurt == 1: #geeft de beurt door aan de andere speler
        beurt =0
    else:
        beurt =1
    return beurt #geeft beurt terug
#defenieert de functie voor het bewegen van de pion
def beweeg_pion(speler, aantal_stappen):
    global pion_positie
    turn_around = False #houdt bij of we moeten eruglopen
    for stap in range(0,aantal_stappen): #herhaalt voor elke stap die we moeten zetten 
        if pion_positie[speler] < len(vakjes) -1 and not turn_around: #als we niet op het laatste vakje staan en niet moeten teruglopen
            pion_positie[speler] += 1 #beweeg pion 1 naar voren
        else: #anders wel terugdraaien
            turn_around=True

        if turn_around: #zet stapjes terug als we moeten omdraaien
            pion_positie[speler] -= 1

        update_screen("Bewegend") #tekent het scherm tijdens de beweging
#defenieert de functie voor het updaten van het scherm
def update_screen(situatie):
    screen.fill((255,255,255))

    bord_rect = bord_afbeelding.get_rect()
    screen.blit(bord_afbeelding, bord_rect)

    speler0_x = vakjes[pion_positie[0]][0] #de coördinaten van speler 0 oftewel de eerste speler
    speler0_y = vakjes[pion_positie[0]][1]
    kleur_speler0 = (255,0,0) #de kleur van de pion van speler 0
    pygame.draw.circle(screen, kleur_speler0, (speler0_x, speler0_y), 10) #tekent speler 1
    speler1_x = vakjes[pion_positie[1]][0]+5 #hetzelfde principe als wat gebeurde bij speler 1 alleen +5 zodat je speler 2 kan zien als het vakje wordt gedeelt
    speler1_y = vakjes[pion_positie[1]][1]+5
    kleur_speler1 = (0, 0, 255)
    pygame.draw.circle(screen, kleur_speler1, (speler1_x, speler1_y), 10)
    



    myfont = pygame.font.SysFont(None, 30) #update de tekst


    if situatie == "Bewegend":
        beurt_display = beurt
    else:
        beurt_display=oude_beurt

    if pion_positie == [0,0]:
        text = "Druk op spatie om speler 1 te laten beginnen"
        label = myfont.render(text, 1, (0, 0, 0))
        screen.blit(label, (400, 470))

    elif winnaar == None:
            text = "Speler" + str(beurt_display+1) + "gooide:" + str(worp[0]) + "en " + str(worp[1])
            label = myfont.render(text, 1, (0,0,0))
            screen.blit(label, (400, 470))
            #plaats tekst in het midden van het scherm
            text = "Speler" + str(beurt+1) + "Is aan de beurt"
            label = myfont.render(text, 1, (0,0,0))
            screen.blit(label, (400, 495))

            label = myfont.render(speciale_tekst,1, (0,0,0))
            screen.blit(label, (250, 260))


    else:
            text = "Speler" + str(winnaar+1) + "heeft gewonnen"
            label = myfont.render(text, 1, (0,0,0))
            screen.blit(label, (370, 470))
            text = "Druk op backspace voor een rematch"
            label = myfont.render(text, 1, (0,0,0))
            screen.blit(label, (370, 495))

    pygame.display.flip()
    pygame.time.wait(120)
# --------------- Hoofdloop van het spel ---------------
#zorgt dat het scherm begint ook als er nog geen toets is ingedrukt
update_screen("Normaal")

#bevat de hoofdloop
while not done:
    #check gebeurtenissen en verwerk de logica van het spel
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
        elif event.type == pygame.KEYDOWN: #als er een toets wordt ingedrukt als event
            if event.key == pygame.K_SPACE and winnaar == None: #als de ingedrukte toets spatie is 
                speciale_tekst=""
                
                print("Spatiebalk ingedrukt -- Hier komt de worp en pionverplaatsing")

                teleport=False
                worp = [random.randint(1,6), random.randint(1,6)] #gooit de dobbelsteen       
                if pion_positie[beurt] == 0 and sum(worp) == 9:
                    if 3 in worp:
                        pion_positie[beurt]=26
                        teleport=True
                    elif 4 in worp:
                        teleport=True
                        pion_positie[beurt]=53
                if teleport==False:
                    beweeg_pion(beurt, sum(worp)) #zet de speler aan de beurt worp keer vooruit                


                if pion_positie[beurt] in ganzen:
                    time.sleep(0.5)
                    beweeg_pion(beurt, sum(worp))
                

                if pion_positie[beurt] == 6:
                    pion_positie[beurt] =12
                if pion_positie[beurt] ==58:
                    pion_positie[beurt] =0


                


                if pion_positie[beurt] == 63:
                    winnaar = beurt
                else:
                    oude_beurt = beurt #slaat de huidige beurt op als de vorige beurt
                    beurt = beurt_doorgeven(beurt) #geeft de beurt aan de volgende speler

            #reset alles terg naar startwaardes
            elif event.key == pygame.K_BACKSPACE:
                print("Backspace ingerdukt reset het spel")
                pion_positie=[0, 0]
                beurt=0
                oude_beurt=0
                winnaar = None
                worp=0

            update_screen("Normaal") #update het scherm na elke actie


# --------------- Afsluiten van Pygame ---------------
pygame.quit() # sluit Pygame en het spel netjes af