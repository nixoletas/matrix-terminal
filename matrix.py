import os
import sys
import time
import random

chars = "abcdefghijklmnopqrstuvwxyz0123456789@#$%&*!?><{}[]|/\\~^"

GREEN = "\033[32m"
BRIGHT_GREEN = "\033[92m"
WHITE = "\033[97;1m"
DIM = "\033[2;32m"
RESET = "\033[0m"

def get_size():
    try:
        cols, rows = os.get_terminal_size()
    except OSError:
        cols, rows = 80, 24
    return rows, cols

def main():
    # Enable ANSI on Windows
    if sys.platform == "win32":
        os.system("")

    height, width = get_size()

    # Hide cursor, clear screen
    sys.stdout.write("\033[?25l\033[2J")
    sys.stdout.flush()

    columns = [random.randint(-height, 0) for _ in range(width)]
    lengths = [random.randint(8, 25) for _ in range(width)]
    speeds = [random.randint(1, 3) for _ in range(width)]
    ticks = [0] * width

    # Screen buffer
    screen = [[' '] * width for _ in range(height)]
    colors = [[0] * width for _ in range(height)]  # 0=off, 1=dim, 2=green, 3=bright

    try:
        while True:
            height, width = get_size()

            # Resize buffers if needed
            while len(screen) < height:
                screen.append([' '] * width)
                colors.append([0] * width)
            while len(columns) < width:
                columns.append(random.randint(-height, 0))
                lengths.append(random.randint(8, 25))
                speeds.append(random.randint(1, 3))
                ticks.append(0)

            for i in range(min(width, len(columns))):
                ticks[i] += 1
                if ticks[i] < speeds[i]:
                    continue
                ticks[i] = 0

                y = columns[i]
                trail_len = lengths[i]

                # Draw head
                if 0 <= y < height:
                    ch = random.choice(chars)
                    screen[y][i] = ch
                    colors[y][i] = 3  # white/bright head

                # Previous becomes green
                if 0 <= y - 1 < height:
                    if colors[y - 1][i] == 3:
                        colors[y - 1][i] = 2
                        screen[y - 1][i] = random.choice(chars)

                # Dim older chars
                if 0 <= y - 2 < height:
                    if colors[y - 2][i] >= 2:
                        colors[y - 2][i] = 1

                # Erase tail
                tail_y = y - trail_len
                if 0 <= tail_y < height:
                    screen[tail_y][i] = ' '
                    colors[tail_y][i] = 0

                columns[i] += 1
                if columns[i] - trail_len > height:
                    columns[i] = random.randint(-height, -1)
                    lengths[i] = random.randint(8, 25)
                    speeds[i] = random.randint(1, 3)

            # Render frame
            buf = ["\033[H"]  # cursor home
            for r in range(height - 1):
                for c in range(min(width, len(screen[r]))):
                    clr = colors[r][c]
                    ch = screen[r][c]
                    if clr == 0:
                        buf.append(" ")
                    elif clr == 1:
                        buf.append(f"{DIM}{ch}")
                    elif clr == 2:
                        buf.append(f"{BRIGHT_GREEN}{ch}")
                    else:
                        buf.append(f"{WHITE}{ch}")
                buf.append(RESET)
                if r < height - 2:
                    buf.append("\n")

            sys.stdout.write("".join(buf))
            sys.stdout.flush()
            time.sleep(0.04)

    except KeyboardInterrupt:
        pass
    finally:
        # Show cursor, reset colors, clear screen
        sys.stdout.write(f"\033[?25h{RESET}\033[2J\033[H")
        sys.stdout.flush()

if __name__ == "__main__":
    main()
