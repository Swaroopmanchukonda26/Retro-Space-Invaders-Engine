import turtle
import math
import random

# --- Core Canvas Layout Setup ---
screen = turtle.Screen()
screen.bgcolor("#0B0C10")
screen.title("Retro Space Invaders Studio")
screen.setup(width=800, height=600)
screen.tracer(0)  # Disables automatic animation reflows for smooth manual refreshes

# Draw Outer Perimeter Boundary
border = turtle.Turtle()
border.speed(0)
border.color("#45A29E")
border.penup()
border.goto(-350, -250)
border.pendown()
border.pensize(3)
for _ in range(2):
    border.forward(700)
    border.left(90)
    border.forward(500)
border.hideturtle()

# --- Entities & Actor Parameters ---
# 1. Player Cannon Ship
player = turtle.Turtle()
player.color("#66FCF1")
player.shape("triangle")
player.penup()
player.speed(0)
player.setheading(90)  # Point upward
player.goto(0, -220)
player_speed = 20

# 2. Alien Invader Fleet
aliens = []
alien_rows = 3
alien_cols = 6
alien_speed = 2

for row in range(alien_rows):
    for col in range(alien_cols):
        alien = turtle.Turtle()
        alien.color("#FF5A5F")
        alien.shape("turtle")
        alien.penup()
        alien.speed(0)
        alien.setheading(270)  # Point downward
        # Space out elements in grid layout matrix positions
        x = -250 + (col * 100)
        y = 200 - (row * 40)
        alien.goto(x, y)
        aliens.append(alien)

# 3. Defensive Weapon Lasers
bullet = turtle.Turtle()
bullet.color("#FFFF00")
bullet.shape("square")
bullet.shapesize(stretch_wid=0.2, stretch_len=0.8)  # Thin line layout
bullet.penup()
bullet.speed(0)
bullet.setheading(90)
bullet.hideturtle()
bullet_speed = 35
bullet_state = "ready"  # "ready" = on ship, "fire" = ascending space

# --- Input Callback Systems ---
def move_left():
    x = player.xcor() - player_speed
    if x > -340:
        player.setx(x)

def move_right():
    x = player.xcor() + player_speed
    if x < 340:
        player.setx(x)

def fire_bullet():
    global bullet_state
    if bullet_state == "ready":
        bullet_state = "fire"
        # Snapshot current location vector coordinates
        bullet.goto(player.xcor(), player.ycor() + 10)
        bullet.showturtle()

# Keyboard Event Listener Registers
screen.listen()
screen.onkeypress(move_left, "Left")
screen.onkeypress(move_right, "Right")
screen.onkeypress(fire_bullet, "space")

# --- Mathematical Collision Core ---
def check_collision(t1, t2):
    # Standard Euclidean distance formula 
    distance = math.sqrt(math.pow(t1.xcor() - t2.xcor(), 2) + math.pow(t1.ycor() - t2.ycor(), 2))
    return distance < 20

# --- Production Runtime Loop Engine ---
game_running = True
while game_running:
    screen.update()  # Redraw canvas buffers manually
    
    # Move Weapon Lasers Upward
    if bullet_state == "fire":
        bullet.sety(bullet.ycor() + bullet_speed)
        # Check if laser leaves top ceiling perimeter
        if bullet.ycor() > 240:
            bullet.hideturtle()
            bullet_state = "ready"
            
    # Move Alien Fleet Waves
    move_down_and_reverse = False
    for alien in aliens:
        alien.setx(alien.xcor() + alien_speed)
        # Check if single alien asset hits side bounds
        if alien.xcor() > 340 or alien.xcor() < -340:
            move_down_and_reverse = True

    if move_down_and_reverse:
        alien_speed *= -1  # Reverse direction vector coordinate steps
        for alien in aliens:
            alien.sety(alien.ycor() - 15)  # Advance down toward planet surface boundary

    # Run Matrix Collision and Condition Sweeps
    for alien in aliens:
        # Check laser intersections
        if bullet_state == "fire" and check_collision(bullet, alien):
            bullet.hideturtle()
            bullet_state = "ready"
            bullet.goto(0, -400)
            alien.goto(1000, 1000)  # Move dead tracking node out of active view plane
            aliens.remove(alien)
            break
            
        # Check Game Over loss limits
        if check_collision(player, alien) or alien.ycor() < -230:
            print("💥 Game Over! Invaders cracked defense vectors!")
            game_running = False
            break

    if not aliens:
        print("🏆 Victory! Sector completely cleared.")
        game_running = False
