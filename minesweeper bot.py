import pyautogui, time
import mss, numpy as np, cv2

pyautogui.PAUSE = 0.02
pyautogui.FAILSAFE = True    

print("Hover over the CENTER of the top-left cell...")
time.sleep(3)
pos = pyautogui.position()
x1, y1 = pos.x, pos.y
print("Now hover over the CENTER of the bottom-right cell...")
time.sleep(3)
pos = pyautogui.position()
x2, y2 = pos.x, pos.y

diff=str(input("sellect deffeculty e , m , h = "))

while not(diff=="e" or diff=="m" or diff=="h") :
    diff=str(input("sellect deffeculty e , m , h"))

match(diff):
    case "e":COLS, ROWS, MINES = 10, 8, 10
    case "m":COLS, ROWS, MINES = 18, 14, 40
    case "h":COLS, ROWS, MINES = 24, 20, 99

cell_w = (x2 - x1) / (COLS - 1)
cell_h = (y2 - y1) / (ROWS - 1)

def cell_center(row, col):
    return int(x1 + col * cell_w), int(y1 + row * cell_h)

NUMBER_COLORS = {
    1: (25, 118, 210), 2: (56, 142, 60), 3: (211, 47, 47), 4: (123, 31, 162),
    5: (255, 143, 0), 6: (0, 151, 167), 7: (66, 66, 66), 8: (158, 158, 158),
}

def grab():
    with mss.MSS() as sct:
        return np.array(sct.grab(sct.monitors[1]))[:, :, :3].copy()

def read_cell(img, row, col):
    cx, cy = cell_center(row, col)
    px, py = int(cx + cell_w * 0.3), int(cy + cell_h * 0.3)
    b, g, r = img[py, px]
    if r <= g:
        return "#"                                 
    bg = np.array([r, g, b], dtype=int)
    hw, hh = int(cell_w * 0.3), int(cell_h * 0.3)
    crop = img[cy - hh:cy + hh, cx - hw:cx + hw][:, :, ::-1]
    pixels = crop.reshape(-1, 3).astype(int)
    far = pixels[np.linalg.norm(pixels - bg, axis=1) > 50]
    if len(far) < 8:
        return "."                                 
    color = np.median(far, axis=0)
    best = min(NUMBER_COLORS, key=lambda n: np.linalg.norm(color - NUMBER_COLORS[n]))
    return str(best)

def read_board():
    img = grab()
    return [[read_cell(img, r, c) for c in range(COLS)] for r in range(ROWS)]

def neighbors(r, c):
    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            if (dr or dc) and 0 <= r + dr < ROWS and 0 <= c + dc < COLS:
                yield r + dr, c + dc

def find_moves(board):
    mines, safe = set(), set()
    changed = True
    while changed:
        changed = False
        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] not in "12345678":
                    continue
                n = int(board[r][c])
                hidden = [p for p in neighbors(r, c) if board[p[0]][p[1]] == "#"]
                known = [p for p in hidden if p in mines]
                if len(hidden) == n:
                    for p in hidden:
                        if p not in mines:
                            mines.add(p)
                            changed = True
                if len(known) == n:
                    for p in hidden:
                        if p not in mines and p not in safe:
                            safe.add(p)
                            changed = True
    return safe, mines

def guess(board, mines):
    """No sure move: click the cell that looks least likely to be a mine."""
    hidden = [(r, c) for r in range(ROWS) for c in range(COLS)
              if board[r][c] == "#" and (r, c) not in mines]
    if not hidden:
        return None
    density = (MINES - len(mines)) / len(hidden)
    risk = {p: density for p in hidden}
    for r in range(ROWS):
        for c in range(COLS):
            if board[r][c] in "12345678":
                unknown = [p for p in neighbors(r, c)
                           if board[p[0]][p[1]] == "#" and p not in mines]
                left = int(board[r][c]) - sum(1 for p in neighbors(r, c) if p in mines)
                for p in unknown:
                    risk[p] = max(risk[p], left / len(unknown))
    return min(risk, key=risk.get)

def click_cell(r, c):
    x, y = cell_center(r, c)
    pyautogui.click(x, y)

print("Click on the game window now! Starting in 5 seconds...")
time.sleep(5)

previous = None
stuck = 0
while True:
    board = read_board()
    hidden_count = sum(row.count("#") for row in board)

    if hidden_count == MINES:
        print("All safe cells revealed - I think we won!")
        break

    stuck = stuck + 1 if board == previous else 0
    if stuck >= 3:
        print("Board stopped changing (game over?). Stopping.")
        break
    previous = board

    if hidden_count == ROWS * COLS:                 
        click_cell(ROWS // 2, COLS // 2)
    else:
        safe, mines = find_moves(board)
        if safe:
            print("Clicking", len(safe), "safe cells")
            for r, c in safe:
                click_cell(r, c)
        else:
            g = guess(board, mines)
            print("No sure move, guessing", g)
            click_cell(*g)

    pyautogui.moveTo(x2 + 50, y1)
    time.sleep(0.5)