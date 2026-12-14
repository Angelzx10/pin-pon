from pygame import*

img_back = "galaxy.jpg"
img_ball = "tenis_ball.png"
img_player= "racket.png"
score = 0
goal = 5


class Gamesprite(sprite.Sprite):
    def __init__(self,player_image,player_x,player_y,width,height,player_speed):
        super().__init__
            self.image = transform.scale(image.load(player_image), (width, height))
            self.rect = self.image_rect()
            self.speed = player_speed
            self.rect.x = player_x
            self.rect.y = player_y

    def reset(self):
        window.blit(self.image,(self.rect.x,self.rect.y))


class Player (Gamesprite):
    def update_r(self):
        keys = key.get_pressed()
        if keys[K_UP] and self.y > 5:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.y < win_height -80:
            self.rect.y +=self.speed
    def update_l(self):
        keys = key.get_pressed()
        if keys[K_W] and self.y >5:
            self.rect.y -= self.speed
        if keys[K_S] and self.y < win_height -80:
            self.rect.y += self.speed

#escena del videojuego:
back = (200, 255, 255) #(fondo)
win_wight= 700
win_height = 500
window = display.set_mode(win_widht,win_height)
background = transform.scale(image.load(img_back),(win_widht,win_height))


#banderas responsables por el estado del juego
game = True
finish = False
clock = time.Clock()
FPS = 60

racket1 = Player(img_player, 30, 200, 4, 50, 150) 
racket2 = Player(img_player, 520, 200, 4, 50, 150)
ball =  Gamesprite(img_ball, 200, 200, 4, 50, 50)

font.init()
font = font.Font(None, 35)
lose1 = font.render('PLAYER 1 LOSE!', True, (180, 0, 0))
lose2 = font.render('PLAYER 2 LOSE!', True, (180, 0, 0))

speed_x = 3
speed_y = 3


while game:
   for e in event.get():
       if e.type == QUIT:
           game = False


       if finish != True:
       window.fill(back)
       racket1.update_l()
       racket2.update_r()
       ball.rect.x += speed_x
       ball.rect.y += speed_y


       if sprite.collide_rect(racket1, ball) or sprite.collide_rect(racket2, ball):
           speed_x *= -1
           speed_y *= 1

       if  ball.rect.y > win_height - 50 or ball.rect.y < 0  :
            speed_y *= -1
           
       if ball.rect.x < 0:     
            finish = True
            window.blit(lose1, (200, 200))
            game_over = True

       if ball.rect.x > win_wight:     
            finish = True
            window.blit(lose2, (200, 200))
            game_over = True

        racket1.reset()
        racket2.reset()
        ball.reset()
    display.update()
    clock.tick(FPS)
    

        


