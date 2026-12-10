import pgzrun
import random
gameOver=False
speed=5
WIDTH=500
HEIGHT=500
TITLE="Coin Collector"
bg="background"
animations=[]
fox=Actor("fox")
coin=Actor("coin")
fox.pos=WIDTH/2,HEIGHT/2
score=0
count_down=20
def counter():
    global count_down
    count_down-=1
def timeUp():
    global gameOver
    gameOver=True
    music.stop()
def draw():
    global count_down,gameOver,score
    if not gameOver:
        screen.clear()
        screen.blit(bg,(0,0))
        screen.draw.text("Collect the coins",(WIDTH/2-100,10),fontname="wonder",fontsize=20,color="black",gcolor="green")
        screen.draw.text(f"Coins: {score}",(0,10))
        fox.draw()
        coin.draw()
        screen.draw.text(f"Time: {count_down}",(430,10))
    else:
        screen.clear()
        screen.fill("black")
        screen.draw.text("Game Over",(200,200),fontname="wonder",fontsize=30,color="grey",gcolor="red",center=(WIDTH/2,HEIGHT/2))
        screen.draw.text(f"Score:{score}",(200,350))
        screen.draw.text("Press R to Retry",(200,300),center=(WIDTH/2,HEIGHT/2+50))
def update():
    global score,gameOver,count_down
    if count_down<=0:
        timeUp()
    if not gameOver:
        if fox.colliderect(coin):
            sounds.coin.play()
            count_down+=1
            score+=1
            coin.pos=random.randint(0,500),random.randint(0,500)
    if keyboard.Right:
        if fox.x<WIDTH:
            fox.x+=speed
        else:
            fox.x=0
    elif keyboard.Left:
        if fox.x>0:
            fox.x-=speed
        else:
            fox.x=WIDTH
    elif keyboard.Up:
        if fox.y>0:
            fox.y-=speed
        else:
            fox.y=HEIGHT
    elif keyboard.Down:
        if fox.y<HEIGHT:
            fox.y+=speed
        else:
            fox.y=0
    if gameOver:
        if keyboard.R:
            gameOver=False
            count_down=20
            fox.pos=random.randint(0,500),random.randint(0,500)
            coin.pos=random.randint(0,500),random.randint(0,500)
            score=0
            music.play("background")

    elif keyboard.Q:
        quit()
clock.schedule_interval(counter, 1.0)
music.play("background")
pgzrun.go()