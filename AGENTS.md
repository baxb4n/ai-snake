# AGENTS.md - AI Snake Game

## Project Overview
- **Project**: AI Snake Game - a classic Snake game implemented in Python using pygame
- **Language**: Python 3.11
- **Framework**: pygame
- **Entry point**: `src/main.py`

## Project Structure
```
src/
  main.py      - Entry point
  game.py      - Main game loop and state management
  snake.py     - Snake movement and collision logic
  food.py      - Food generation and rendering
  config.py    - Settings and constants (window size, colors, FPS)
  utils.py     - Helper functions (logging, highscore)
data/          - Data storage (highscores.json)
logs/          - Application logs (app.log)
```

## Build & Run Commands

### Running the Game
```bash
pip install -r requirements.txt
python src/main.py
```

### Testing
**No test framework is currently configured.** To add tests:
```bash
pip install pytest pytest-cov
pytest                    # Run all tests
pytest -v               # Verbose output
pytest src/tests/       # Run specific test directory
pytest -k snake        # Run tests matching "snake"
pytest --cov=src       # With coverage report
```

### Linting & Type Checking
**No linting/type checking is currently configured.** To add:
```bash
pip install ruff mypy
ruff check src/                    # Lint code
ruff check src/ --fix             # Auto-fix issues
mypy src/                         # Type checking
```

## Code Style Guidelines

### General Principles
- Keep code simple and readable
- Use meaningful, descriptive names
- Follow existing conventions in the codebase
- Write docstrings in Russian (matching project language)

### Naming Conventions
- **Classes**: PascalCase (e.g., `Game`, `Snake`, `Food`)
- **Functions/methods**: snake_case (e.g., `change_direction`, `check_collision`)
- **Constants**: SCREAMING_SNAKE_CASE (e.g., `WINDOW_WIDTH`, `COLOR_GREEN`)
- **Variables**: snake_case (e.g., `snake_body`, `highscore`)
- **Files**: snake_case (e.g., `game.py`, `utils.py`)

### Import Organization
1. Standard library imports first
2. Third-party imports (e.g., pygame)
3. Local imports from project

Example (from `game.py`):
```python
import sys
import pygame

from config import (...)
from snake import Snake
from food import Food
from utils import setup_logger, load_highscore, save_highscore
```

### Type Hints
**Currently not used in codebase.** If adding:
```python
def move(self) -> None:
    ...

def check_collision(self) -> bool:
    ...
```

### Docstrings
Use Russian docstrings matching the existing style:
```python
class Snake:
    """Класс, представляющий змейку"""

    def change_direction(self, new_direction):
        """Изменение направления с проверкой на разворот на 180 градусов"""
```

### Formatting
- Maximum line length: 100 characters (soft guideline)
- Use 4 spaces for indentation (not tabs)
- Use blank lines to separate logical sections
- No trailing whitespace

### Error Handling
Follow the pattern in `utils.py`:
```python
try:
    with open(HIGHSCORE_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)
        return int(data.get("highscore", 0))
except (json.JSONDecodeError, OSError, ValueError):
    save_highscore(0)
    return 0
```
- Catch specific exceptions
- Provide fallback values
- Log errors when appropriate

### Configuration
- All constants go in `config.py`
- Use `pathlib.Path` for file paths (as shown in config.py)
- Colors as tuples: `(R, G, B)`
- Directions as tuples: `(dx, dy)`

### Logging
- Use the logger from `utils.py`: `setup_logger()`
- Log important events: game start, score changes, game over
- Use Russian log messages to match project language

### Game Loop Pattern
Follow the existing pattern in `Game.run()`:
```python
def run(self):
    running = True
    while running:
        running = self.handle_events()
        self.update()
        self.draw()
        self.clock.tick(FPS)
```

## Additional Notes
- The project is in Russian; maintain Russian comments and UI text
- pygame is initialized in `config.py` - do not reinitialize
- Use `pygame.event.get()` for event handling
- Draw order: background -> grid -> food -> snake -> UI

## Adding New Features
1. Keep the modular structure (separate files for separate concerns)
2. Add constants to `config.py`
3. Use existing logging pattern
4. Test thoroughly before committing
