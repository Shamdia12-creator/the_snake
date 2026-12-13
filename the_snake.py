import random
import pygame

SCREEN_WIDTH, SCREEN_HEIGHT = 640, 480
GRID_SIZE = 20
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE

UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

BOARD_BACKGROUND_COLOR = (0, 0, 0)
BORDER_COLOR = (93, 216, 228)
APPLE_COLOR = (255, 0, 0)
SNAKE_COLOR = (0, 255, 0)
SPEED = 10


class Snake:
    def __init__(self):
        self.body = [(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)]
        self.direction = RIGHT
        self.length = 1

    def move(self):
        head_x, head_y = self.body[0]
        dx, dy = self.direction
        new_head = (head_x + dx * GRID_SIZE, head_y + dy * GRID_SIZE)

        out_of_bounds = (
            new_head[0] < 0
            or new_head[0] >= SCREEN_WIDTH
            or new_head[1] < 0
            or new_head[1] >= SCREEN_HEIGHT
        )

        if out_of_bounds:
            return False

        if new_head in self.body:
            return False

        self.body.insert(0, new_head)

        if len(self.body) > self.length:
            self.body.pop()

        return True

    def grow(self):
        self.length += 1

    def change_direction(self, new_dir):
        dx, dy = new_dir
        curr_dx, curr_dy = self.direction
        if (dx * -1, dy * -1) == (curr_dx, curr_dy):
            return
        self.direction = new_dir

    def draw(self, screen):
        for segment in self.body:
            rect = (segment[0], segment[1], GRID_SIZE, GRID_SIZE)
            pygame.draw.rect(screen, SNAKE_COLOR, rect)


class Food:
    def __init__(self):
        self.position = self.spawn()

    def spawn(self):
        x = random.randrange(0, SCREEN_WIDTH, GRID_SIZE)
        y = random.randrange(0, SCREEN_HEIGHT, GRID_SIZE)
        return (x, y)

    def draw(self, screen):
        rect = (self.position[0], self.position[1], GRID_SIZE, GRID_SIZE)
        pygame.draw.rect(screen, APPLE_COLOR, rect)


def handle_keys(snake):
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                snake.change_direction(UP)
            elif event.key == pygame.K_DOWN:
                snake.change_direction(DOWN)
            elif event.key == pygame.K_LEFT:
                snake.change_direction(LEFT)
            elif event.key == pygame.K_RIGHT:
                snake.change_direction(RIGHT)
    return True


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Змейка")
    clock = pygame.time.Clock()

    snake = Snake()
    food = Food()
    running = True

    while running:
        running = handle_keys(snake)

        if not snake.move():
            running = False

        if snake.body[0] == food.position:
            snake.grow()
            food = Food()

        screen.fill(BOARD_BACKGROUND_COLOR)
        snake.draw(screen)
        food.draw(screen)
        pygame.display.flip()

        clock.tick(SPEED)

    pygame.quit()


if __name__ == "__main__":
    main()
