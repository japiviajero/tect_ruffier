from pygame import *
init()
font.init()
windown = display.set_mode((700,500))
display.set_caption('mi primier juego _ laberinto')
bacrooms_color = (135,206,235)
fuente = font.SysFont('Arial',60)
texto_ganar = fuente.render('¡GANASTES!',True,(0,255,0))
texto_perder = fuente.render('¡PERDISTES!',True,(255,0,0))

class GameSprite(sprite.Sprite):
    def __init__(self,picture,w,h,x,y):
        super().__init__()
        self.image = transform.scale(image.load(picture),(w,h))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
    def reset (self):
        windown.blit(self.image,(self.rect.x,self.rect.y))

class Player (GameSprite):
    def __init__(self,picture,w,h,x,y,x_speed,y_speed):
        super().__init__(picture,w,h,x,y)
        self.x_speed = x_speed
        self.y_speed = y_speed

    def update(self,barriers):
        self.rect.x += self.x_speed
        platforms_touched = sprite.spritecollide(self,barriers,False)
        if self.x_speed > 0:
            for p in platforms_touched:
                self.rect.right = min (self.rect.right,p.rect.left)
        elif self.x_speed < 0:
            for p in platforms_touched:
                self.rect.left = max (self.rect.left,p.rect.right)

        if self.rect.left < 0:
            self.rect.left = 0
        elif self.rect.right > 700:
            self.rect.right = 700
        self.rect.y += self.y_speed
        
        platforms_touched =  sprite.spritecollide(self,barriers,False)
        if self.y_speed > 0:
            for p in platforms_touched:
                self.rect.bottom = min (self.rect.bottom,p.rect.top)
        elif self.y_speed < 0:
            for p in platforms_touched:
                self.rect.top = max (self.rect.top,p.rect.bottom)

        if self.rect.top < 0:
            self.rect.top = 0
        elif self.rect.bottom > 500:
            self.rect.bottom = 500

    def fire (self):
        bullet = Bullet('bullet.png',15,10,self.rect.right,self.rect.centery,10)
        bullets.add(bullet)


class Enemy(GameSprite):
    def __init__(self , picture, w,h,x,y,speed):
        super().__init__(picture,w,h,x,y)
        self.speed = speed
        self.direction = 'left'

    def update(self):
        if self.rect.x <= 450:
            self.direction = 'right'
        if self.rect.x >= 650:
            self.direction = 'left'
        if self.direction == 'left':
            self.rect.x -= self.speed
        else:
            self.rect.x += self.speed

class Bullet(GameSprite):
    def __init__ (self , picture, w,h,x,y,speed):
        super().__init__(picture,w,h,x,y)
        self.speed = speed

    def update(self):
        self.rect.x += self.speed
        if self.rect.x > 700 :
            self.kill()


player = Player('pac-1.png',40,40,20,400,0,0)
pared_1 = GameSprite('pared1.png',50,200,200,200)
pared_2 = GameSprite('pared1.png',50,300,400,0)
pared_3 = GameSprite('pared1.png',250,50,100,150)

barriers = sprite.Group()
barriers.add(pared_1,pared_2,pared_3)

enemy = Enemy('1-2.png',50,50,500,250,4)
'''enemy2 = Enemy('pac-2.png',50,50,600,25,4)
enemy3 = Enemy('pac-3.png',50,50,100,300,4)
enemy4 = Enemy('cyborg.png',50,50,50,350,4)'''
monsters = sprite.Group()
#monsters.add(enemy,enemy2,enemy3,enemy4)
monsters.add(enemy)
bullets = sprite.Group()

final = GameSprite('thumb_1.jpg',50,50,600,150)

run = True
finish = False
victroria = False

while run :
    time.delay(50)
    for e in event.get():
        if e.type == QUIT:
            run = False
        elif e.type == KEYDOWN:
            if e.key == K_UP: player.y_speed = -5
            elif e.key == K_DOWN: player.y_speed = 5
            elif e.key == K_LEFT: player.x_speed = -5
            elif e.key == K_RIGHT: player.x_speed = 5
            elif e.key == K_SPACE: 
                player.fire()
        elif e.type == KEYUP:
            if e.key == K_UP or e.key == K_DOWN: player.y_speed = 0
            elif e.key == K_LEFT or e.key == K_RIGHT: player.x_speed = 0

    if not finish:
        windown.fill(bacrooms_color)
        barriers.draw(windown)
        monsters.draw(windown)
        bullets.draw(windown)
        final.reset()
        #enemy.reset()
        player.reset()
        player.update(barriers)
        monsters.update()
        bullets.update()
        sprite.groupcollide(bullets,barriers,True,False)
        sprite.groupcollide(bullets,monsters,True,True)
        if sprite.collide_rect(player, final):
            finish = True
            victoria = True
        if sprite.collide_rect(player, enemy):
            if enemy.alive():
                finish = True
                victoria = False
    else:
        windown.fill((0,0,0))
        if victoria:
            windown.blit(texto_ganar,(200,200))
        else :
            windown.blit(texto_perder,(200,200))

        fuente_pequena = font.SysFont('Arial', 25)
        texto_salir = fuente_pequena.render('Cierra la ventana para salir', True, (255, 255, 255))
        windown.blit(texto_salir, (220, 300))
    display.update()
quit()

