import random
import time
import pyautogui

pyautogui.FAILSAFE = True

screen_width, screen_height = pyautogui.size()
print(screen_width, screen_height)

def move_mouse():
    num_steps = random.randint(1, 5)
    random_time = random.randint(1, 5)

    print(f"random time: {random_time} sec, random_steps: {num_steps}")

    time.sleep(random_time)
    print("move in 2 sec")
    time.sleep(2)

    for i in range(num_steps):
        x_movement = int(screen_width * (random.random() - 0.5))
        y_movement = int(screen_height * (random.random() - 0.5))
        x, y = pyautogui.position()
        if (x_movement + x) > screen_width:
            x_movement = -x_movement * 0.5
        if (x_movement + x) <= 0:
            x_movement = -x_movement * 0.5
        if (y_movement + y) > screen_height:
            y_movement = -y_movement*0.5
        if (y_movement + y) <= 0:
            y_movement = -y_movement *0.5
        pyautogui.moveRel(x_movement, y_movement, duration=0.5)
        print(f"moved to: {x_movement}, {y_movement}")

if __name__ == "__main__":
    while True:
        move_mouse()