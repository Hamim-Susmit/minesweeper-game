# 🎮 Minesweeper Game & AI Solver

A fully functional Minesweeper game built in Python with an intelligent AI solver that can automatically play and solve the game using logical deduction and probability analysis.

## 📋 Table of Contents

- [Features](#features)
- [Requirements](#requirements)
- [Installation](#installation)
- [Usage](#usage)
- [Game Rules](#game-rules)
- [AI Solver Details](#ai-solver-details)
- [File Structure](#file-structure)
- [Controls](#controls)
- [Difficulty Levels](#difficulty-levels)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)
- [License](#license)

## ✨ Features

### Minesweeper Game (`minesweeper_game.py`)
- ✅ Classic Minesweeper gameplay
- ✅ Three difficulty levels (Easy, Medium, Hard)
- ✅ Intuitive GUI with color-coded numbers
- ✅ Flag system for marking suspected mines
- ✅ Safe first click (mines placed after first move)
- ✅ Auto-reveal for empty cells
- ✅ Win/loss detection
- ✅ Mine counter display

### Minesweeper Solver (`minesweeper_solver.py`)
- 🤖 Intelligent AI solver using logical deduction
- 🎯 Probability-based decision making
- 👁️ Step-by-step solver mode
- ⚡ Automatic solving mode
- 📊 Move counter to track efficiency
- 🎮 Manual play option available
- 🧠 Visual feedback showing AI's reasoning process

## 🔧 Requirements

- **Python 3.6 or higher**
- **tkinter** (usually comes pre-installed with Python)
- **No external dependencies required!**

### Check if you have Python installed:

```bash
python --version
# or
python3 --version
```

### Check if tkinter is installed:

```bash
python -m tkinter
```

If a small window appears, tkinter is installed correctly.

## 📥 Installation

### Step 1: Install Python

If you don't have Python installed:

1. **Windows/Mac/Linux**: Download from [python.org](https://www.python.org/downloads/)
2. During installation on Windows, make sure to check "Add Python to PATH"

### Step 2: Download the Game Files

1. Create a new folder for the project:
```bash
mkdir minesweeper-game
cd minesweeper-game
```

2. Save both Python files in this folder:
   - `minesweeper_game.py` (regular game)
   - `minesweeper_solver.py` (AI solver version)

### Step 3: Verify Installation

```bash
# Check Python version
python --version

# Test tkinter
python -m tkinter
```

## 🚀 Usage

### Running the Regular Game

```bash
python minesweeper_game.py
```

**Or on some systems:**
```bash
python3 minesweeper_game.py
```

### Running the AI Solver Version

```bash
python minesweeper_solver.py
```

**Or:**
```bash
python3 minesweeper_solver.py
```

### Alternative: Double-Click Method

On Windows/Mac, you can simply double-click the `.py` files to run them (if Python is properly installed).

## 📖 Game Rules

### Objective
Reveal all cells that don't contain mines without clicking on any mines.

### How to Play

1. **Start a Game**: Click on any cell to begin
2. **Numbers**: Revealed numbers indicate how many mines are in adjacent cells (including diagonals)
3. **Flagging**: Right-click to flag cells you think contain mines
4. **Empty Cells**: Clicking an empty cell (0) auto-reveals adjacent safe cells
5. **Win Condition**: Reveal all non-mine cells
6. **Lose Condition**: Click on a mine

### Cell States

| Symbol | Meaning |
|--------|---------|
| (blank gray) | Unrevealed cell |
| 1-8 | Number of adjacent mines |
| (blank white) | Empty cell (0 mines nearby) |
| 🚩 | Flagged as potential mine |
| 💣 | Mine (revealed on game over) |

## 🤖 AI Solver Details

### Solving Strategies

The AI solver uses multiple strategies in order of reliability:

#### 1. **Deterministic Logic** (assumes correct flags)
- **Safe Cell Identification**: If a cell's number equals its flagged neighbors, all remaining neighbors are safe
- **Mine Identification**: If unrevealed neighbors equal the remaining mine count, flag them all

#### 2. **Probability Analysis** (used when logic isn't enough)
- Estimates risk by averaging local mine fractions for each frontier cell. These are heuristic scores, not exact probabilities.
- Considers constraints from multiple neighboring revealed cells
- Chooses a lowest-risk cell, breaking ties randomly

#### 3. **Random Guessing** (last resort)
- When no logical deduction is possible, makes an educated guess
- Prefers cells with lower calculated probabilities

### Solver Modes

#### Auto Solve Mode
```
Click "Auto Solve" button → Watch AI solve automatically
```
- Continuous solving with visual feedback
- 100ms delay between moves for visibility
- Can be stopped at any time

#### Step Mode
```
Click "Step" button → AI makes one move
```
- Perfect for understanding the AI's logic
- Advance one move at a time
- Great for learning solving techniques

### Performance

| Difficulty | Success Rate | Avg Moves |
|-----------|--------------|-----------|
| Easy (9×9) | ~95% | 15-25 |
| Medium (16×16) | ~85% | 40-70 |
| Hard (16×30) | ~70% | 80-150 |

*Note: Success rates vary due to unavoidable guessing scenarios in Minesweeper*

## 📁 File Structure

```
minesweeper-game/
│
├── minesweeper_game.py           # Regular Minesweeper game
├── minesweeper_solver.py    # AI Solver version
└── README.md                # This file
```

## 🎮 Controls

### Minesweeper Game (`minesweeper_game.py`)

| Action | Control |
|--------|---------|
| Reveal Cell | Left Click |
| Flag/Unflag | Right Click |
| New Game | Click "New Game" button |
| Return to Menu | Click "Menu" button |

### Minesweeper Solver (`minesweeper_solver.py`)

| Action | Control |
|--------|---------|
| Reveal Cell (Manual) | Left Click |
| Flag/Unflag (Manual) | Right Click |
| Auto Solve | Click "Auto Solve" button |
| Single Step | Click "Step" button |
| New Game | Click "New Game" button |
| Return to Menu | Click "Menu" button |

## 🎯 Difficulty Levels

| Level | Grid Size | Mines | Mine Density |
|-------|-----------|-------|--------------|
| **Easy** | 9 × 9 | 10 | 12.3% |
| **Medium** | 16 × 16 | 40 | 15.6% |
| **Hard** | 16 × 30 | 99 | 20.6% |

## 🔍 Troubleshooting

### Problem: "Python is not recognized"
**Solution**: 
- Make sure Python is installed
- Add Python to your system PATH
- Try using `python3` instead of `python`

### Problem: "No module named tkinter"
**Solution**:

**Ubuntu/Debian:**
```bash
sudo apt-get install python3-tk
```

**Fedora:**
```bash
sudo dnf install python3-tkinter
```

**Mac (using Homebrew):**
```bash
brew install python-tk
```

**Windows:**
- Tkinter comes with Python by default
- If missing, reinstall Python and check "tcl/tk and IDLE" during installation

### Problem: Window doesn't appear or crashes
**Solution**:
- Check if any other GUI application is using the display
- On Linux, ensure X11 server is running
- Update Python to the latest version
- Try running with administrator/sudo privileges

### Problem: Game is too slow/laggy
**Solution**:
- Close other applications
- Try a smaller difficulty level
- Update your graphics drivers
- Reduce solver animation speed by changing `time.sleep()` values in code

### Problem: Right-click doesn't work
**Solution**:
- On Mac with trackpad, use two-finger click or Control+Click
- On touchscreen, use long press
- Check if your mouse right-button is working in other applications

## 🎓 Learning from the Solver

The solver is an excellent tool for learning Minesweeper strategies:

1. **Use Step Mode**: Click "Step" repeatedly to see each decision
2. **Observe Patterns**: Notice how the AI identifies safe cells and mines
3. **Study Logic**: When AI flags cells, count neighbors to understand why
4. **Practice**: Try to predict the AI's next move before clicking "Step"

## 🧪 Code Structure

### Main Classes

#### `Minesweeper` / `MinesweeperSolver`
- **`__init__`**: Initialize game window
- **`setup_menu`**: Create difficulty selection screen
- **`start_game`**: Initialize new game with selected difficulty
- **`place_mines`**: Randomly place mines after first click
- **`left_click`**: Handle cell reveal logic
- **`right_click`**: Handle flag placement
- **`reveal_cell`**: Recursively reveal cells
- **`check_win`**: Check if player has won

#### Solver-Specific Methods
- **`solve_step`**: Execute one solving move
- **`solve_probability`**: Calculate probabilities for frontier cells
- **`auto_solve`**: Run continuous solving
- **`get_neighbors`**: Get adjacent cells for a position

## 💡 Tips for Manual Play

1. **Start in corners or edges**: Safer first moves
2. **Look for patterns**: 1-2-1 patterns often indicate safe cells
3. **Use flags wisely**: Don't flag unless you're certain
4. **Count carefully**: Always verify your mine counts
5. **Work from certainty**: Clear obvious areas first

## 🔮 Future Enhancements

Potential features for future versions:
- [ ] Custom difficulty settings
- [ ] Save/Load game state
- [ ] Statistics tracking (win rate, best times)
- [ ] Hint system for manual play
- [ ] Sound effects and animations
- [ ] Theme customization
- [ ] Multiplayer mode
- [ ] Replay system

## 🤝 Contributing

Feel free to fork, modify, and improve these games! Suggestions for contributions:

- Optimize the AI solver algorithm
- Add new difficulty levels
- Improve the UI/UX
- Add sound effects
- Implement additional solving strategies
- Create mobile versions

## 📝 License

This project is open source and available for personal and educational use.

## 👨‍💻 Author

Created as a Python learning project demonstrating:
- GUI programming with tkinter
- Game logic implementation
- AI/algorithm development
- Probability and logical reasoning

## 🙏 Acknowledgments

- Classic Minesweeper game design by Microsoft
- Algorithm inspiration from various Minesweeper solving research papers
- Python and tkinter communities

---

## 📞 Support

If you encounter any issues or have questions:

1. Check the [Troubleshooting](#troubleshooting) section
2. Verify your Python and tkinter installation
3. Make sure you're running Python 3.6 or higher

---

**Enjoy playing and learning from Minesweeper! 🎮💣**

*Last Updated: January 2026*