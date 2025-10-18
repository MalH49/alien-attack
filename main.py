import pygame
import math
import random
from pygame import mixer

pygame.init()

music = False

# Fonts
gameOverFont = pygame.font.Font('freesansbold.ttf', 32)
restartFont = pygame.font.Font('freesansbold.ttf', 20)
font = pygame.font.Font('freesansbold.ttf', 32)

# MENU
menuScreen = pygame.display.set_mode((600, 400))
pygame.display.set_caption('MENU')
icon = pygame.image.load('monster.png')
pygame.display.set_icon(icon)

monsterImg = pygame.transform.scale(pygame.image.load('monster.png'), (115, 115))
welcomeAstronautImg = pygame.transform.scale(pygame.image.load('astronaut.png'), (200, 200))

def show_welcome_text():
    menuScreen.blit(gameOverFont.render("WELCOME TO ALIEN ATTACK!", True, (255, 0, 0)), (40, 10))
    menuScreen.blit(gameOverFont.render("Press ENTER to start", True, (255, 255, 255)), (40, 50))
    menuScreen.blit(gameOverFont.render("Press B for background music", True, (255, 255, 255)), (0, 90))

def draw_welcome():
    menuScreen.blit(welcomeAstronautImg, (200, 150))

# Menu loop
menu = True
while menu:
    menuScreen.fill((0, 0, 0))
    show_welcome_text()
    draw_welcome()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                menu = False
            if event.key == pygame.K_b:
                music = True
    pygame.display.update()

# Game window
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("ALIEN ATTACK!")
icon = pygame.image.load('MAHASPACESHIP.png')
pygame.display.set_icon(icon)

if music:
    try:
        mixer.music.load('MUZIC!.mp3')
        mixer.music.play(-1)
    except: pass

# Spaceship
spaceshipImg = pygame.transform.scale(pygame.image.load('spaceship.png'), (64, 64))
spaceshipX, spaceshipY = 370, 480
spaceshipXChange = 0
normalSpeed = 5
devilSpeed = 7
currentSpeed = normalSpeed

# Background
spaceImg = pygame.transform.scale(pygame.image.load('space_background.png'), (800, 600))
hellImg = pygame.transform.scale(pygame.image.load('hellun.png'), (800, 600))
hellMode = False

# Aliens
alienImg, alienX, alienY, alienXChange, alienYChange = [], [], [], [], []
numberOfAliens = 6
for i in range(numberOfAliens):
    img = pygame.transform.scale(pygame.image.load('alien.png'), (64, 64))
    alienImg.append(img)
    alienX.append(random.randint(0, 735))
    alienY.append(random.randint(50, 150))
    alienXChange.append(1)
    alienYChange.append(40)

# Astronauts
astronautImg, astronautX, astronautY, astronautXChange, astronautYChange = [], [], [], [], []
numberOfAstronauts = 4
for i in range(numberOfAstronauts):
    img = pygame.transform.scale(pygame.image.load('astronaut.png'), (64, 64))
    astronautImg.append(img)
    astronautX.append(random.randint(0, 735))
    astronautY.append(random.randint(30, 150))
    astronautXChange.append(1)
    astronautYChange.append(33)

# Bullet
bulletImg = pygame.transform.scale(pygame.image.load('bullet.png'), (32, 32))
bulletX, bulletY = 0, 480
bulletYChange = 10
bulletState = "ready"

# Blast
blastImg = pygame.transform.scale(pygame.image.load('blast.png'), (125, 125))

# Monster
monsterImg = pygame.transform.scale(pygame.image.load('monster.png'), (115, 115))
monsterX = random.randint(0, 685)
monsterY = random.randint(50, 150)
monsterXChange = 5
monsterYChange = 40
monsterAlive = True

# Score
scoreValue = 0
scoreX, scoreY = 10, 10
ultraSpaceship = False

# Devil
devilImg = pygame.transform.scale(pygame.image.load('devil.png'), (115, 115))
devilX, devilY = random.randint(0, 685), 200
devilXChange = 5
devilAlive = True
devilBullets = []
devilBulletImg = pygame.transform.scale(pygame.image.load('bullet.png'), (32, 32))
devilShootTimer = 0
devilMusicPlaying = False

# Murder Hornets
beeImg, beeX, beeY, beeSpeedY, beesActive = [], [], [], [], False
numberOfBees = 10
for i in range(numberOfBees):
    img = pygame.transform.scale(pygame.image.load('bee.png'), (64, 64))
    beeImg.append(img)
    beeX.append(random.randint(0, 735))
    beeY.append(random.randint(-400, -100))
    beeSpeedY.append(random.uniform(3, 7))

# FUNCTIONS
def draw_bee(x, y, i): screen.blit(beeImg[i], (x, y))
def draw_hell(): screen.blit(hellImg, (0, 0))
def draw_monster(x, y): screen.blit(monsterImg, (x, y))
def draw_devil(x, y): screen.blit(devilImg, (x, y))
def draw_astronaut(x, y, i): screen.blit(astronautImg[i], (x, y))
def draw_blast(x, y): screen.blit(blastImg, (x, y))
def fire_bullet(x, y):
    global bulletState
    bulletState = "fire"
    screen.blit(bulletImg, (x + 16, y + 10))
def draw_alien(x, y, i): screen.blit(alienImg[i], (x, y))
def draw_spaceship(x, y): screen.blit(spaceshipImg, (x, y))
def draw_space(): screen.blit(spaceImg, (0, 0))
def is_collision(aX, aY, bX, bY): return math.sqrt((aX-bX)**2 + (aY-bY)**2) < 27
def show_score(x, y): screen.blit(font.render(f"SCORE : {scoreValue}", True, (255,255,255)), (x,y))
def show_game_over_text(): screen.blit(gameOverFont.render("GAME OVER", True, (255,0,0)), (200,250))
def show_restart_text(): screen.blit(restartFont.render("Press R to restart", True, (255,255,255)), (325,330))

# MAIN LOOP
running, gameOver = True, False
while running:
    draw_hell() if hellMode else draw_space()

    for event in pygame.event.get():
        if event.type == pygame.QUIT: running=False
        if event.type == pygame.KEYDOWN:
            if event.key==pygame.K_LEFT: spaceshipXChange=-currentSpeed
            if event.key==pygame.K_RIGHT: spaceshipXChange=currentSpeed
            if event.key in (pygame.K_SPACE, pygame.K_UP) and bulletState=="ready" and not gameOver:
                try: mixer.Sound('laser.wav').play()
                except: pass
                bulletX = spaceshipX
                fire_bullet(bulletX, bulletY)
            # Cheat X
            if event.key==pygame.K_x and devilAlive:
                try: mixer.Sound('boom.wav').play()
                except: pass
                draw_blast(devilX, devilY)
                devilAlive=False
                devilBullets.clear()
                hellMode=True
                currentSpeed=normalSpeed
                try: mixer.music.stop()
                except: pass
                print("CHEAT: Devil destroyed!")
            # Cheat M
            if event.key==pygame.K_m:
                scoreValue=50
                beesActive=True
                print("CHEAT: Score 50! MURDER HORNETS UNLEASHED!")
                try: mixer.Sound('evil.mp3').play()
                except: pass
                hellMode=True
            if event.key == pygame.K_n:
                scoreValue = 80
                beesActive = False
        if event.type==pygame.KEYUP and event.key in (pygame.K_LEFT, pygame.K_RIGHT):
            spaceshipXChange=0

    spaceshipX += spaceshipXChange
    spaceshipX = max(0, min(spaceshipX, 736))

    if not gameOver:
        # Aliens
        for i in range(numberOfAliens):
            alienX[i]+=alienXChange[i]
            if alienX[i]<=0: alienXChange[i]=3; alienY[i]+=alienYChange[i]
            elif alienX[i]>=736: alienXChange[i]=-3; alienY[i]+=alienYChange[i]
            if alienY[i]>460:
                gameOver=True
                for j in range(numberOfAliens): alienY[j]=2000
                break
            if is_collision(alienX[i], alienY[i], bulletX, bulletY):
                try: mixer.Sound('boom.wav').play()
                except: pass
                draw_blast(alienX[i], alienY[i])
                bulletY, bulletState=480,"ready"
                scoreValue += 1 if not ultraSpaceship else 2
                alienX[i]=random.randint(0,735)
                alienY[i]=random.randint(50,150)
            draw_alien(alienX[i], alienY[i], i)

        # Astronauts
        for i in range(numberOfAstronauts):
            astronautX[i]+=astronautXChange[i]
            if astronautX[i]<=0: astronautXChange[i]=2
            elif astronautX[i]>=736: astronautXChange[i]=-2
            if is_collision(astronautX[i], astronautY[i], bulletX, bulletY):
                try: mixer.Sound('boom.wav').play()
                except: pass
                draw_blast(astronautX[i], astronautY[i])
                bulletY, bulletState=480,"ready"
                scoreValue -= 1
                astronautX[i]=random.randint(0,735)
                astronautY[i]=random.randint(30,150)
            draw_astronaut(astronautX[i], astronautY[i], i)

        # Bullet movement
        if bulletState=="fire":
            fire_bullet(bulletX, bulletY)
            bulletY -= bulletYChange
        if bulletY<=0:
            bulletY=480
            bulletState="ready"

        # Monster
        if scoreValue>=10 and monsterAlive:
            monsterX+=monsterXChange
            if monsterX<=0 or monsterX>=685: monsterXChange*=-1; monsterY+=monsterYChange
            draw_monster(monsterX, monsterY)
            if is_collision(monsterX, monsterY, bulletX, bulletY):
                try: mixer.Sound('boom.wav').play()
                except: pass
                draw_blast(monsterX, monsterY)
                bulletY, bulletState=480,"ready"
                scoreValue+=10
                monsterAlive=False
                ultraSpaceship=True
                spaceshipImg=pygame.transform.scale(pygame.image.load('MAHASPACESHIP.png'),(100,100))
                bulletImg=pygame.transform.scale(pygame.image.load('nuke.png'),(30,64))

        # Devil
        if scoreValue>=30 and devilAlive:
            if not devilMusicPlaying:
                try:
                    mixer.music.stop()
                    mixer.music.load('horror.mp3')
                    mixer.music.play(-1)
                    devilMusicPlaying=True
                    currentSpeed=devilSpeed
                except: pass
            devilX+=devilXChange
            if devilX<=0 or devilX>=685: devilXChange*=-1
            draw_devil(devilX, devilY)
            devilShootTimer+=1
            if devilShootTimer>60:
                devilBullets.append([devilX+40, devilY+80])
                devilShootTimer=0
            for db in devilBullets[:]:
                db[1]+=7
                screen.blit(devilBulletImg,(db[0],db[1]))
                if db[1]>600: devilBullets.remove(db)
                elif is_collision(db[0],db[1],spaceshipX,spaceshipY): gameOver=True
            if is_collision(devilX, devilY, bulletX, bulletY):
                try: mixer.Sound('boom.wav').play()
                except: pass
                draw_blast(devilX, devilY)
                bulletY, bulletState=480,"ready"
                scoreValue+=20
                devilAlive=False
                devilBullets.clear()
                hellMode=True

        # Murder Hornets
        if scoreValue>=50 and beesActive:
            for i in range(numberOfBees):
                beeY[i]+=beeSpeedY[i]
                draw_bee(beeX[i], beeY[i], i)
                if beeY[i]>600:
                    beeX[i]=random.randint(0,735)
                    beeY[i]=random.randint(-400,-100)
                    beeSpeedY[i]=random.uniform(3,7)
                if is_collision(beeX[i], beeY[i], spaceshipX, spaceshipY):
                    try: mixer.Sound('boom.wav').play()
                    except: pass
                    draw_blast(spaceshipX, spaceshipY)
                    gameOver=True
                if is_collision(beeX[i], beeY[i], bulletX, bulletY):
                    try: mixer.Sound('boom.wav').play()
                    except: pass
                    draw_blast(beeX[i], beeY[i])
                    bulletY, bulletState=480,"ready"
                    scoreValue+=2
                    beeX[i]=random.randint(0,735)
                    beeY[i]=random.randint(-400,-100)

    else:
        show_game_over_text()
        show_restart_text()

    # Restart
    keys=pygame.key.get_pressed()
    if gameOver and keys[pygame.K_r]:
        scoreValue=0
        spaceshipX,spaceshipY=370,480
        bulletY,bulletState=480,"ready"
        alienX=[random.randint(0,735) for _ in range(numberOfAliens)]
        alienY=[random.randint(50,150) for _ in range(numberOfAliens)]
        astronautX=[random.randint(0,735) for _ in range(numberOfAstronauts)]
        astronautY=[random.randint(30,150) for _ in range(numberOfAstronauts)]
        monsterX,monsterY,monsterAlive=random.randint(0,685),random.randint(50,150),True
        devilX,devilY,devilAlive=random.randint(0,685),200,True
        devilBullets.clear()
        ultraSpaceship, gameOver, hellMode=False, False, False
        currentSpeed=normalSpeed
        spaceshipXChange=0
        spaceshipImg=pygame.transform.scale(pygame.image.load('spaceship.png'),(64,64))
        bulletImg=pygame.transform.scale(pygame.image.load('bullet.png'),(32,32))
        if music:
            try:
                mixer.music.stop()
                mixer.music.load('MUZIC!.mp3')
                mixer.music.play(-1)
            except: pass
        devilMusicPlaying=False
        beesActive=False
        for i in range(numberOfBees):
            beeX[i]=random.randint(0,735)
            beeY[i]=random.randint(-400,-100)
            beeSpeedY[i]=random.uniform(3,7)

    draw_spaceship(spaceshipX, spaceshipY)
    if not gameOver: show_score(scoreX,scoreY)

    if scoreValue >= 121:
        running = False


    pygame.display.update()

# --- Post-game drifting spaceship ---



rotated_spaceship = pygame.transform.rotate(spaceshipImg, 90)
postX, postY = 700, 300
postXChange = -5
postGame = True
clock = pygame.time.Clock()

earthImg = pygame.image.load('earth.png')
earthImg = pygame.transform.scale(earthImg, (200,200))
earthX = 0
earthY = 240

def draw_earth():
    screen.blit(earthImg, (earthX, earthY))

def victory():
    screen.blit(gameOverFont.render("BOOYEAH!", True, (255, 0, 0)), (300, 300))
while postGame:
    # Keep hell or space background from main game

    draw_space()


    # Draw drifting spaceship
    screen.blit(rotated_spaceship, (postX, postY))
    postX += postXChange

    draw_earth()


    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            postGame = False


        victory()
        mixer.Sound('victory.wav').play()

    pygame.display.update()
    clock.tick(60)

pygame.quit()

