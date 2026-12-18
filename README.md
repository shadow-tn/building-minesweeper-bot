# Minesweeper Bot
 
A Python bot that plays Minesweeper on its own. It takes screenshots of your screen, reads the board by looking at the colors of the cells, works out which cells are safe or mines, and clicks them with your mouse.
 
It is built for the **Google Minesweeper** look (green hidden cells and the standard blue, green, red, purple... number colors).
 
## How it works
 
1. **Calibration:** you hover over the center of the top-left cell and then the bottom-right cell, so the bot knows where the grid is and how big each cell is.
2. **Reading the board:** every loop it grabs a screenshot and classifies each cell as hidden (`#`), empty (`.`) or a number (`1`-`8`) from its pixel colors.
3. **Solving:** it uses the classic logic rules:
   - If a number equals the count of hidden neighbors, all of them are mines.
   - If a number equals the count of mines already found around it, all other hidden neighbors are safe.
4. **Guessing:** when there is no sure move, it clicks the hidden cell with the lowest estimated chance of being a mine. Guesses can fail, so it does not win every game.
5. **Stopping:** it stops when only mine cells are left hidden, or when the board stops changing (for example after a loss).
 
## Requirements
 
- Python 3.10 or newer (the script uses `match` statements)
- A screen on which the whole Minesweeper board is visible
- These Python packages:
 
```bash
pip install pyautogui mss numpy opencv-python
```
 
## How to use
 
1. Open Minesweeper in your browser and start a new game. Keep the **whole board visible** on your **main monitor**.
2. Run the script:
   ```bash
   python minesweeper_bot.py
   ```
   (Use whatever your file is named.)
3. **Calibrate.** You have 3 seconds for each step:
   - Put your mouse over the **center of the top-left cell** and leave it there.
   - When prompted, put your mouse over the **center of the bottom-right cell** and leave it there.
4. **Choose the difficulty** when asked:
 
   | Key | Difficulty | Grid (columns x rows) | Mines |
   | --- | --- | --- | --- |
   | `e` | Easy | 10 x 8 | 10 |
   | `m` | Medium | 18 x 14 | 40 |
   | `h` | Hard | 24 x 20 | 99 |
 
   The difficulty must match the one selected in the game.
5. **Click on the game window** so it has focus. The bot starts after 5 seconds.
6. Watch it play. Do not move or scroll the browser window while it runs.
 
### Stopping the bot
 
Move your mouse quickly to the **top-left corner of the screen**. PyAutoGUI's fail-safe will stop the script immediately.
 
## Tips and troubleshooting
 
- **Clicks land in the wrong place:** redo the calibration, and make sure the mouse is exactly on the center of the two corner cells. On Windows, set display scaling to 100% if the clicks are off, because scaling can mismatch screenshot and mouse coordinates.
- **Cells are read wrongly:** the colors are tuned for Google Minesweeper's default theme. Other themes or dark mode will need changes to `NUMBER_COLORS` and the hidden-cell check in `read_cell`.
- **Only the main monitor is captured:** play on your primary screen.
- **It stops early:** if the board does not change for 3 loops in a row, the bot assumes the game is over. The game might be lagging, in which case just run it again.
- **It lost:** guessing is sometimes unavoidable in Minesweeper, so losses are normal, especially on hard.
 
## Configuration
 
You can adjust these in the script:
 
| Setting | Where | What it does |
| --- | --- | --- |
| `pyautogui.PAUSE` | top of file | Delay after each mouse action |
| `time.sleep(0.5)` | end of main loop | Wait for the game to animate before the next screenshot |
| `NUMBER_COLORS` | near the top | RGB colors used to recognize numbers 1-8 |
 
## Disclaimer
 
This project is for learning and fun, to practice screen capture, image processing and logic solving. Use it only on games where automation is allowed.
 
## Author
 
Made by **Mouhamed** (aka shadow)
GitHub: [@shadow-tn](https://github.com/shadow-tn)
 
