import random
import pygame
import sys

# Ініціалізація
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Битва Змійок")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 30)

def load_sprite(name, size=(20, 20)):
  try:
    img = pygame.image.load(name).convert_alpha()
    return pygame.transform.scale(img, size)
  except:
    surf = pygame.Surface(size)
    surf.fill((0, 255, 0))
    return surf

GRID_SIZE = 20

player_head = load_sprite('head.png', (GRID_SIZE, GRID_SIZE))
player_body = load_sprite('body.png', (GRID_SIZE, GRID_SIZE))
apple_img = load_sprite('apple.png', (GRID_SIZE, GRID_SIZE))
bot_img = load_sprite('body.png', (GRID_SIZE, GRID_SIZE)) # Бот поки що з тілом того ж типу

snake_body = [[100, 100], [80, 100], [60, 100]]
direction = "RIGHT"
change_to = "RIGHT"

food_pos = [random.randrange(2, (WIDTH // GRID_SIZE) - 2) * GRID_SIZE, 
            random.randrange(2, (HEIGHT // GRID_SIZE) - 2) * GRID_SIZE]

bot_body = [[400, 300], [380, 300], [360, 300]]
bot_dir = "LEFT"

score = 0

running = True
while running:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False
    elif event.type == pygame.KEYDOWN:
      if event.key == pygame.K_UP and direction != "DOWN":
        change_to = "UP"
      elif event.key == pygame.K_DOWN and direction != "UP":
        change_to = "DOWN"
      elif event.key == pygame.K_LEFT and direction != "RIGHT":
        change_to = "LEFT"
      elif event.key == pygame.K_RIGHT and direction != "LEFT":
        change_to = "RIGHT"

  direction = change_to

  # Рух гравця
  head = list(snake_body[0])
  if direction == "UP": head[1] -= GRID_SIZE
  elif direction == "DOWN": head[1] += GRID_SIZE
  elif direction == "LEFT": head[0] -= GRID_SIZE
  elif direction == "RIGHT": head[0] += GRID_SIZE
  
  snake_body.insert(0, head)

  if snake_body[0] == food_pos:
    score += 10
    food_pos = [random.randrange(2, (WIDTH // GRID_SIZE) - 2) * GRID_SIZE, 
                random.randrange(2, (HEIGHT // GRID_SIZE) - 2) * GRID_SIZE]
  else:
    snake_body.pop()

  if random.randint(1, 20) == 1:
    bot_dir = random.choice(["UP", "DOWN", "LEFT", "RIGHT"])
  
  bot_head = list(bot_body[0])
  if bot_dir == "UP": bot_head[1] -= GRID_SIZE
  elif bot_dir == "DOWN": bot_head[1] += GRID_SIZE
  elif bot_dir == "LEFT": bot_head[0] -= GRID_SIZE
  elif bot_dir == "RIGHT": bot_head[0] += GRID_SIZE

  if 0 <= bot_head[0] < WIDTH and 0 <= bot_head[1] < HEIGHT:
    bot_body.insert(0, bot_head)
    bot_body.pop()
  else:
    bot_dir = random.choice(["UP", "DOWN", "LEFT", "RIGHT"])

  for segment in bot_body:
    if snake_body[0] == segment:
      if len(snake_body) >= len(bot_body):
        score += 50
        for _ in range(len(bot_body)):
          snake_body.append(list(snake_body[-1]))
        bot_body = [[300, 300], [280, 300], [260, 300]]
      else:
        running = False  # Бот більший — поразка

  if not (0 <= snake_body[0][0] < WIDTH and 0 <= snake_body[0][1] < HEIGHT):
    running = False

  screen.fill((30, 30, 30))

  screen.blit(apple_img, (food_pos[0], food_pos[1]))

  for pos in bot_body:
    screen.blit(bot_img, (pos[0], pos[1]))

  for i, pos in enumerate(snake_body):
    if i == 0:
      screen.blit(player_head, (pos[0], pos[1]))
    else:
      screen.blit(player_body, (pos[0], pos[1]))

  score_text = font.render(f"Очки: {score} | Довжина: {len(snake_body)}", True, (255, 255, 255))
  screen.blit(score_text, (10, 10))

  pygame.display.update()
  clock.tick(10)

pygame.quit()

sys.exit()