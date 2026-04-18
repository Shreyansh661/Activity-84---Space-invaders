import pygame 
pygame.mixer.init()

shoot_sound = pygame.mixer.Sound("music and sounds/shoot_sound.mp3")
shoot_sound.set_volume(0.5)

explostion = pygame.mixer.Sound("music and sounds/enemy_explotion.mp3")
explostion.set_volume(0.5)


rows = 5
cols = 6
round_speed = 1

class Player_sprite(pygame.sprite.Sprite):
    def __init__(self,bullet_group):
        super().__init__()
        self.image = pygame.image.load("player.png").convert_alpha()
        self.image = pygame.transform.scale(self.image,(110,120))
        self.rect = self.image.get_rect(midbottom = (80,810))
        self.bullet_group = bullet_group
        self.shoot_cooldown = 350
        self.last_shoot_time = 0

    
    def shoot(self):
        self.current_time = pygame.time.get_ticks()
        if self.current_time - self.last_shoot_time >= self.shoot_cooldown:
            shoot_sound.play()
            Bullet(self.rect.centerx,self.rect.centery - 40,self.bullet_group)
            self.last_shoot_time = self.current_time
    
    def movement(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_RIGHT]:
            self.rect.right += 4
        if keys[pygame.K_LEFT]:
            self.rect.right -= 4
        if self.rect.left <= 0:
            self.rect.left = 0
        if self.rect.right >= 700:
            self.rect.right = 700

    def update(self):
        self.movement()

class Bullet(pygame.sprite.Sprite):
    def __init__(self,x,y,bullet_group):
        super().__init__()

        self.velocity = -20
        self.range = 750

        self.image = pygame.Surface((10,20))
        self.image.fill('yellow')
        self.rect = self.image.get_rect(center = (x,y))

        self.starting_y = y

        bullet_group.add(self)

    def killing(self):
        if self.rect.y <= 10:
            self.kill()

    def update(self):
        self.rect.y += -5
        self.killing()

class Alians(pygame.sprite.Sprite):
    def __init__(self,x,y):
        super().__init__()
        self.image =  pygame.transform.scale(pygame.image.load("enemy.png").convert_alpha(),(70,60))
        self.rect = self.image.get_rect(center = (x,y))
        self.move_counter = 0
        self.move_direction = 1
        self.movement_speed = 1

    def update(self):
        self.rect.x += self.move_direction
        self.move_counter += 1
        if abs(self.move_counter) > 75:
            self.movement_speed += 1*round_speed
            self.rect.y += self.movement_speed
            self.move_direction *= -1
            self.move_counter *= self.move_direction

pygame.init()

b1 = pygame.Rect( 260,400,200,50)

win = pygame.display.set_mode((700,800))

bullet_group = pygame.sprite.Group()  

player_sprite_object = Player_sprite(bullet_group)

Player = pygame.sprite.GroupSingle()

Player.add(player_sprite_object)

Alian_Group = pygame.sprite.Group()

score = 0

def alian_genaration():
    
    global alian
    for row in range(rows):
        for item in range(cols):
            alian = Alians(100+ item * 100,50 + row * 70)
            Alian_Group.add(alian)

alian_genaration()

font = pygame.font.Font(None,50)
score_text = font.render(f"SCORE:{score}",False,(255,255,255))

def Bullet_colide():
    global score, score_text
    for bullet in bullet_group:
        collided_aliens = pygame.sprite.spritecollide(bullet, Alian_Group, False)

        if collided_aliens:
            explostion.play()
            collided_aliens[0].kill()  
            bullet.kill()              
            score += 1
            break                     

    score_text = font.render(f"SCORE:{score}", False, (255,255,255))
    win.blit(score_text, (0,0))

def player_col():
    if pygame.sprite.groupcollide(Player,Alian_Group,False,False):
        return False
    else:
        return True
Game_active = False

def rounds():
    global round_speed,score
    if len(Alian_Group) == 0:
        bullet_group.empty()
        
        if round_speed >= 5:
            round_speed == 2
        else:
            round_speed += 1
        
        score += 10
        alian_genaration()

bg_music = pygame.mixer.Sound("music and sounds/bg_music.mp3")
bg_music.set_volume(1.0)

bg_music_play = False

clock = pygame.Clock()

run = True

while run:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if Game_active:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    player_sprite_object.shoot()
        else:
            if event.type == pygame.MOUSEBUTTONDOWN:
                if b1.collidepoint(event.pos):
                    Game_active = True
                    score = 0
                    Alian_Group.empty()
                    alian_genaration()                   

    if Game_active:
        if not bg_music_play:
            bg_music.play(-1)
            bg_music_play = True
        win.fill((0,0,0))

        Bullet_colide()

        Player.draw(win)
        Player.update()

        bullet_group.draw(win)
        bullet_group.update()

        Alian_Group.draw(win)
        Alian_Group.update()

        Game_active = player_col()

        rounds()
    else:
        bg_music.stop()
        bg_music_play = False
        win.fill((0,0,0))
        start_game_text = font.render("START",False,(50, 168, 82))
        end_score = font.render(F"SCORE:{score}",False,(50,168,82))
        end_score_rect = end_score.get_rect(topleft = (260,340))
        pygame.draw.rect(win,(201, 201, 201),pygame.Rect(260,400,200,50))
        pygame.draw.rect(win,(50, 168, 82),pygame.Rect(260,400,200,50),10)
        win.blit(start_game_text,(307,409))
        win.blit(end_score,end_score_rect)

    clock.tick(60)
    pygame.display.flip()
