import pgzrun
import random
WIDTH=800
HEIGHT=600
TITLE="Shoot the fruit"
apple=Actor("apple_small")
bat=Actor("bat_small")
score=0
speed_apple=4
sound_played=False
gameover=False
win=False
start=False
start_button=Rect((320,400),(150,50))
retry_button=Rect((320,400),(150,50))
quit_button=Rect((320,490),(150,50))
def draw():
    if not start:
        screen.clear()
        screen.fill("black")
        screen.draw.filled_rect(start_button,color="red")
        screen.draw.textbox("Start",start_button,color="white",gcolor="black")
        screen.draw.filled_rect(quit_button,color="red")
        screen.draw.textbox("Quit",quit_button,color="white",gcolor="black")
    if start:
        if not gameover:
            screen.clear()
            screen.fill("grey")
            apple.draw()
            bat.draw()
            screen.draw.text(f"Score:{score}",(10,10),color="black")
        if gameover:
            screen.clear()
            screen.fill("black")
            screen.draw.text("GAME OVER",fontname="font",fontsize=60,center=(WIDTH/2,HEIGHT/2),color="white",gcolor="red")
            screen.draw.filled_rect(quit_button,color="red")
            screen.draw.textbox("Quit",quit_button,color="white",gcolor="black")
            screen.draw.filled_rect(retry_button,color="red")
            screen.draw.textbox("Retry",retry_button,color="white",gcolor="black")
def win_game():
    global win,sound_played
    win=True
    music.stop()
    if not sound_played:
        sounds.snopp.play()
        sound_played=True
def end_game():
    global gameover,sound_played
    gameover=True
    music.stop()
    if not sound_played:
        sounds.emotional_damage.play()
        sound_played=True
def on_mouse_down(pos):
    global score,gameover,start,sound_played,win
    if not start:
        if start_button.collidepoint(pos):
            start=True
            music.stop()
            music.play("aura")
        if quit_button.collidepoint(pos):
            quit()
    if gameover:
        if retry_button.collidepoint(pos):
            gameover=False
            sound_played=False
            win=False
            music.play("aura")
        if quit_button.collidepoint(pos):
            quit()
    if start:
        if apple.collidepoint(pos):
            score+=10
            apple.pos=(random.randint(0,WIDTH),random.randint(0,HEIGHT))
            bat.pos=(random.randint(0,WIDTH),random.randint(0,HEIGHT))
        if bat.collidepoint(pos):
            end_game()
        else:
            score-=5
def update():
    apple.x+=speed_apple
    bat.x+=5
    if apple.x>WIDTH:
        apple.y=random.randint(0,HEIGHT)
        apple.x=0
    if bat.x>WIDTH:
        bat.y=random.randint(0,HEIGHT)
        bat.x=0
    if keyboard.Q:
        quit()
music.play("background")
pgzrun.go()