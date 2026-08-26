# PARAMETERS
WIDTH, HEIGHT = 800, 600
CELL_SIZE = 20
GRID_COLOR = (30, 30, 40)

# COLORS
BLACK = (10, 10, 15)
WHITE = (255, 255, 255)
GREEN = (50, 255, 50)
GREEN_DARK = (30, 180, 30)
RED = (255, 50, 50)
BLUE = (50, 150, 255)
GOLD = (255, 215, 0)
PURPLE = (180, 100, 255)
GRAY = (100, 100, 120)

# DIFFICULTY SETTINGS
DIFFICULTIES = {
    "easy": {"speed": 5, "name": "Easy", "color": GREEN},
    "normal": {"speed": 10, "name": "Normal", "color": GOLD},
    "hard": {"speed": 18, "name": "Hard", "color": RED},
}

# BONUS FOOD
BONUS_CHANCE = 0.15  # 15% chance to spawn bonus food
BONUS_DURATION = 5000  # 5 seconds to eat bonus food
BONUS_SCORE = 5

# PROGRESSIVE SPEED — +1 tick every N points, capped at max bonus
SPEED_BONUS_INTERVAL = 5
MAX_SPEED_BONUS = 8

# COUNTDOWN
COUNTDOWN_SECONDS = 3
