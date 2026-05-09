from pygame import *
from ball import Ball
init()

WINDOW_SIZE = 1000, 700     #розмір вікна
FPS = 60    #кількість кадрів

screen = display.set_mode(WINDOW_SIZE)
display.set_caption("Arkanoid")      #створюємо вікно
clk = time.Clock()       #годдиник кадрів регулює кількість оновлень в секунду

running = True  #прапорець роботи гри
lose = False    #Прапорець програшу

b = Ball(50,50,20,(255,0,0)4,4)

player = Rect(0,0,100,100) #Створили прямокутник
player.center = (600,400) #Розташували його центр в центрі екрану

g_block = image.load("asset_level/full_g_block.png") #завантаження картинки
g_block = transform.scale(g_block,(200,100)) #зміна розмірів картинки

'''====== Ігровий цикл ======'''
while running:
    for e in event.get():       #Цикл подій
        if e.type == QUIT:          #Якщо тип події це вихід
            running = False         #зупиняємо ігровий цикл

    '''==== ВІДМАЛЬОВКА ===='''
    screen.fill((180,180,180))  #Заливка екрну
    screen.blit(g_block,(0,600)) #Відмальовка картинки
    
    draw.rect(screen, (255,0,0), player) #Відмальовка гравця на екрані

    
    '''==== ЛОГІКА ГРИ ===='''
    
    '''==== Пересування прямокутника ===='''
    keys = key.get_pressed()
    if keys[K_w]:
        player.y -= 5
    if keys[K_s]:
        player.y += 5

    if keys[K_a]:
        player.x -= 5
    if keys[K_d]:
        player.x += 5
    
    display.update()    #Оновлення Екрану
    clk.tick(FPS)   #Задаємо тікрейт (швидкість оновлення екрану)