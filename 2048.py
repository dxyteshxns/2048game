import random


size = 4

def new_board():
    """ создаёт и возвращает пустое поле."""
    return [[0] * size for _ in range(size)]

def add_random_tile(board):
    """находит пустые клетки, случайно выбирает одну и ставит туда 2 (с вероятностью 90%)
     или 4 (10%); возвращает False, если пустых нет."""
    empties = [(r,c) for r in range(size) for c in range(size) if board[r][c] == 0]
    if not empties:
        return False
    r,c = random.choice(empties)
    board[r][c] = 4 if random.random() < 0.1 else 2
    return True

def transpose(board):
    """ меняет строки и столбцы местами (нужно для сдвига вверх/вниз)."""
    return [list(row) for row in zip(*board)]

def reverse_rows(board):
    """ переворачивает каждую строку (нужно для сдвига вправо)."""
    return [list(reversed(row)) for row in board]

def compress_row(row):
    """ убирает нули из строки, сдвигая числа влево, и дополняет справа нулями."""
    new = [v for v in row if v!=0]
    new += [0]*(size - len(new))
    return new

def merge_row(row):
    """ сначала сжимает строку, затем проходит по соседним парам;
    если две одинаковые плитки стоят рядом, объединяет их в левую (умножает на 2), добавляет это значение к локальному счёту и обнуляет правую;
    после прохода снова сжимает. Возвращает новую строку, набранные очки и флаг, был ли эффект объединения."""
    row = compress_row(row)
    score = 0
    changed = False
    for i in range(size - 1):
        if row[i] != 0 and row[i] == row[i+1]:
            row[i] *= 2
            score += row[i]
            row[i+1] = 0
            changed = True
    row = compress_row(row)
    return row, score, changed

def move_left(board):
    """применяет merge_row к каждой строке, собирает новый список строк, суммирует очки и возвращает новый board, очки за ход и флаг был ли ход (массивы сравниваются с исходными строками)."""
    new = []
    total_score = 0
    moved = False
    for row in board:
        merged_row, score, changed = merge_row(row)
        new.append(merged_row)
        total_score += score
        if merged_row != row:
            moved = True
    return new, total_score, moved

def move_right(board):
    """переворачивает строки, вызывает move_left и снова переворачивает результат."""
    rev = reverse_rows(board)
    moved_board, score, moved = move_left(rev)
    return reverse_rows(moved_board), score, moved

def move_up(board):
    """транспонирует (строки↔столбцы), вызывает move_left и транспонирует назад."""
    trans = transpose(board)
    moved_board, score, moved = move_left(trans)
    return transpose(moved_board), score, moved

def move_down(board):
    """транспонирует, вызывает move_right и транспонирует назад."""
    trans = transpose(board)
    moved_board, score, moved = move_right(trans)
    return transpose(moved_board), score, moved

def any_moves_left(board):
    """возвращает True, если есть пустая клетка или есть хотя бы одна пара одинаковых соседних плиток по горизонтали или вертикали; иначе False."""
    for r in range(size):
        for c in range(size):
            if board[r][c] == 0:
                return True
    for r in range(size):
        for c in range(size - 1):
            if board[r][c] == board[r][c+1]:
                return True
    for c in range(size):
        for r in range(size - 1):
            if board[r][c] == board[r+1][c]:
                return True
    return False

def print_board(board, score):
    """ показывает текущее поле и счёт в аккуратном виде:
    рисует рамки, выравнивает числа и подсказку с клавишами."""

    print(f"Score: {score}\n")
    width = max(5, max((len(str(v)) for row in board for v in row), default=1)+1)
    line = '+' + ('-'*width + '+') * size
    print(line)
    for row in board:
        row_str = '|'.join(f"{str(v).center(width)}" if v!=0 else ' '.center(width) for v in row)
        print('|' + row_str + '|')
        print(line)
    print("\nControls: W up  S down  A left  D right  Q quit")

def read_move():
    """ читает ввод от пользователя, берёт первый символ в нижнем регистре (w, a, s, d или q)."""
    ch = input("Your move: ").strip().lower()
    return ch[:1] if ch else ''

def main():
    """перед каждым ходом проверяется any_moves_left; если ходов нет, игра заканчивается сообщением "Game Over"."""
    board = new_board()
    score = 0
    add_random_tile(board)
    add_random_tile(board)
    print_board(board, score)

    while True:
        if not any_moves_left(board):
            print_board(board, score)
            print("Game Over! No moves left.")
            break

        move = read_move()
        if move == 'q':
            print("Quit. Bye.")
            break
        if move not in ('w','a','s','d'):
            continue

        if move == 'a':
            new_board_state, gained, moved = move_left(board)
        elif move == 'd':
            new_board_state, gained, moved = move_right(board)
        elif move == 'w':
            new_board_state, gained, moved = move_up(board)
        elif move == 's':
            new_board_state, gained, moved = move_down(board)
        else:
            continue

        if moved:
            board = new_board_state
            score += gained
            add_random_tile(board)
        print_board(board, score)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nInterrupted. Exiting.")