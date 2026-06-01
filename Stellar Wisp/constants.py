PLAYER_SPEED = 200
PLAYER_RADIUS = 20
LINE_WIDTH = 2
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
PLAYER_TURN_SPEED = 300
ASTEROID_MIN_RADIUS = 20
ASTEROID_KINDS = 3
ASTEROID_SPAWN_RATE_SECONDS = 0.8
ASTEROID_MAX_RADIUS = ASTEROID_MIN_RADIUS * ASTEROID_KINDS
SHOT_RADIUS = 5
PLAYER_SHOOT_SPEED = 500
PLAYER_SHOOT_COOLDOWN_SECONDS = 0.3


def rotate(self, dt):
    self.rotation += PLAYER_TURN_SPEED * dt

def update(self, dt: float) -> None:
    keys = pygame.key.get_pressed()
    if keys[pygame.K_a]:
        self.rotate(-dt)
    if keys[pygame.K_d]:
        self.rotate(dt)