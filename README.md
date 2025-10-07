# Connect4 Python CLI

A fully configurable command-line implementation of **Connect Four** — supporting adjustable board size, player count, and win condition length.

---

## 🧩 Features
- Adjustable **rows**, **columns**, and **win length**  
- Supports **any number of players**  
- Clean, dependency-free CLI interface  
- Tested and linted with **Ruff** and **Pytest**

---

## ⚙️ Setup

1. Clone the repository:
   ```bash
   git clone git@github.com:enkelii6/connect4.git
   cd connect4
   ```
2. Make sure you have uv installed:
    ```bash
    curl -LsSf https://astral.sh/uv/install.sh | sh
    ```
3. Install dependencies
   ```bash
   uv sync
   ```
4. Run the game:
    ```bash
    uv run python -m main
    ```
---
## 💡 Usage
Start the game with default settings:
```bash
uv run python -m main
```
To see available options:
```bash
uv run python -m main --help
```
You can customize the board and gameplay:
```bash
uv run python -m main --rows 8 --cols 10 --win 5 --players 3 --names Alice Bob Carol
```
---
## 🧪 Testing & Linting
Run tests:
```bash
uv run pytest
```
Lint the code:
```bash
uv run ruff check
```
---

## 📁 Project Structure
```
core/
  ├── board.py
  ├── game.py
  ├── player.py
helpers/
  ├── printer.py
  ├── validator.py
tests/
  ├── test_board.py
  ├── test_game.py
main.py
config.py
```
---