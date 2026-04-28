import pygame
import random
import json
from config import WIDTH, HEIGHT, BLOCK_SIZE, FPS_BASE

class SnakeGame:
    def __init__(self, db, username):
        self.db = db
        self.username = username
        self.player_id = db.get_or_create_player(username)

        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        self.clock = pygame.time.Clock()

        self.load_settings()
        self.reset()

    def load_settings(self):
        with open("settings.json") as f:
            self.settings = json.load(f)

    def reset(self):
        self.snake = [(100, 100)]
        self.direction = (BLOCK_SIZE, 0)

        self.food = self.spawn_food()
        self.poison = self.spawn_food()
        self.power = self.spawn_food()

        self.score = 0
        self.level = 1
        self.speed = FPS_BASE

        self.obstacles = []

        # ⭐ power-ups system
        self.active_power = None
        self.power_end_time = 0
        self.shield = False

    def spawn_food(self):
        return (random.randrange(0, WIDTH, BLOCK_SIZE),
                random.randrange(0, HEIGHT, BLOCK_SIZE))

    def spawn_obstacles(self):
        self.obstacles = []
        for _ in range(10 + self.level * 3):
            self.obstacles.append(self.spawn_food())

    def run(self):
        running = True
        while running:
            self.clock.tick(self.speed)
            self.handle_events()
            self.update()
            self.draw()

        self.db.save_game(self.player_id, self.score, self.level)

    def handle_events(self):
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                exit()

            if e.type == pygame.KEYDOWN:

            # ➡ оңға
                if e.key == pygame.K_RIGHT or e.key == pygame.K_d:
                    if self.direction != (-BLOCK_SIZE, 0):
                        self.direction = (BLOCK_SIZE, 0)

            # ⬅ солға
                if e.key == pygame.K_LEFT or e.key == pygame.K_a:
                    if self.direction != (BLOCK_SIZE, 0):
                        self.direction = (-BLOCK_SIZE, 0)

            # ⬆ жоғары
                if e.key == pygame.K_UP or e.key == pygame.K_w:
                    if self.direction != (0, BLOCK_SIZE):
                        self.direction = (0, -BLOCK_SIZE)

            # ⬇ төмен
                if e.key == pygame.K_DOWN or e.key == pygame.K_s:
                    if self.direction != (0, -BLOCK_SIZE):
                        self.direction = (0, BLOCK_SIZE)

    # ⭐ POWER UPS LOGIC
    def activate_power(self, kind):
        self.active_power = kind
        self.power_end_time = pygame.time.get_ticks() + 5000

        if kind == "speed":
            self.speed += 5
        elif kind == "slow":
            self.speed = max(5, self.speed - 5)
        elif kind == "shield":
            self.shield = True

    def update_power(self):
        if self.active_power and pygame.time.get_ticks() > self.power_end_time:
            self.active_power = None
            self.speed = FPS_BASE + (self.level - 1)

    def update(self):
        self.update_power()

        head = self.snake[0]
        new_head = (head[0] + self.direction[0],
                    head[1] + self.direction[1])

        # wall collision
        if new_head[0] < 0 or new_head[1] < 0 or \
           new_head[0] >= WIDTH or new_head[1] >= HEIGHT:

            if self.shield:
                self.shield = False
            else:
                self.game_over()

        # self collision
        if new_head in self.snake:
            if self.shield:
                self.shield = False
            else:
                self.game_over()

        # obstacle
        if self.level >= 3 and new_head in self.obstacles:
            self.game_over()

        self.snake.insert(0, new_head)

        # food
        if new_head == self.food:
            self.score += 1
            self.food = self.spawn_food()
            self.level_up()
        else:
            self.snake.pop()

        # poison
        if new_head == self.poison:
            self.snake = self.snake[:-2]
            if len(self.snake) <= 1:
                self.game_over()
            self.poison = self.spawn_food()

        # power-up
        if new_head == self.power:
            self.activate_power(random.choice(["speed", "slow", "shield"]))
            self.power = self.spawn_food()

    def level_up(self):
        if self.score % 5 == 0:
            self.level += 1
            self.speed += 1
            if self.level >= 3:
                self.spawn_obstacles()

    def draw(self):
        self.screen.fill((0, 0, 0))

        for x, y in self.snake:
            pygame.draw.rect(self.screen,
                             self.settings["snake_color"],
                             (x, y, BLOCK_SIZE, BLOCK_SIZE))

        pygame.draw.rect(self.screen, (0, 255, 0), (*self.food, BLOCK_SIZE, BLOCK_SIZE))
        pygame.draw.rect(self.screen, (139, 0, 0), (*self.poison, BLOCK_SIZE, BLOCK_SIZE))
        pygame.draw.rect(self.screen, (0, 0, 255), (*self.power, BLOCK_SIZE, BLOCK_SIZE))

        for ox, oy in self.obstacles:
            pygame.draw.rect(self.screen, (100, 100, 100),
                              (ox, oy, BLOCK_SIZE, BLOCK_SIZE))

        pygame.display.flip()

    def game_over(self):
        self.db.save_game(self.player_id, self.score, self.level)
        raise SystemExit