import cv2
import mediapipe as mp
import pygame
import random

cap = cv2.VideoCapture(0)

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1)
mp_draw = mp.solutions.drawing_utils

pygame.init()

WIDTH, HEIGHT = 700, 700
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Gesture Controlled Snake")

clock = pygame.time.Clock()

snake_pos = [WIDTH//2, HEIGHT//2]

# ⭐ BIG LINKEDIN SNAKE ⭐
snake_body = []
start_length = 8  # make bigger

for i in range(start_length):
    snake_body.append([WIDTH//2 - i*10, HEIGHT//2])

snake_direction = "RIGHT"
SNAKE_SPEED = 4

food_pos = [random.randrange(1, 69) * 10, random.randrange(1, 69) * 10]
food_spawn = True

score = 0

def draw_game():
    win.fill((20, 20, 20))

    for pos in snake_body:
        pygame.draw.rect(win, (0, 255, 0), pygame.Rect(pos[0], pos[1], 10, 10))

    pygame.draw.rect(win, (255, 50, 50), pygame.Rect(food_pos[0], food_pos[1], 10, 10))

    pygame.display.update()

running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    success, img = cap.read()
    img = cv2.flip(img, 1)
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(img_rgb)

    img_h, img_w, _ = img.shape
    center_x = img_w // 2
    center_y = img_h // 2

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(img, hand_landmarks, mp_hands.HAND_CONNECTIONS)

            index_finger = hand_landmarks.landmark[8]
            x = int(index_finger.x * img_w)
            y = int(index_finger.y * img_h)

            cv2.circle(img, (x, y), 12, (255, 0, 0), cv2.FILLED)

            dx = x - center_x
            dy = y - center_y
            THRESH = 70

            if abs(dx) > abs(dy) and abs(dx) > THRESH:
                snake_direction = "LEFT" if dx < 0 else "RIGHT"
            elif abs(dy) > THRESH:
                snake_direction = "UP" if dy < 0 else "DOWN"

    cv2.imshow("Hand Tracking", cv2.resize(img, (400, 300)))
    if cv2.waitKey(1) & 0xFF == 27:
        break

    if snake_direction == "UP":
        snake_pos[1] -= SNAKE_SPEED
    if snake_direction == "DOWN":
        snake_pos[1] += SNAKE_SPEED
    if snake_direction == "LEFT":
        snake_pos[0] -= SNAKE_SPEED
    if snake_direction == "RIGHT":
        snake_pos[0] += SNAKE_SPEED

    snake_body.insert(0, list(snake_pos))

    if snake_pos == food_pos:
        score += 1
        snake_body.append([0, 0])
        food_spawn = False
    else:
        snake_body.pop()

    if not food_spawn:
        food_pos = [random.randrange(1, 69) * 10, random.randrange(1, 69) * 10]
    food_spawn = True

    if snake_pos[0] < 0 or snake_pos[0] > WIDTH - 10:
        running = False
    if snake_pos[1] < 0 or snake_pos[1] > HEIGHT - 10:
        running = False

    for block in snake_body[1:]:
        if snake_pos == block:
            running = False

    draw_game()
    clock.tick(20)

pygame.quit()
cap.release()
cv2.destroyAllWindows()
