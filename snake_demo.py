import sys
import os


import webcurses as curses
#import curses as webcurses
import random
import time

def is_quit_key(key):
    return key == curses.KEY_ESCAPE or key == ord('q')

def update_direction(cur_dir, key):
    if not ((cur_dir == curses.KEY_DOWN and key == curses.KEY_UP) or
            (cur_dir == curses.KEY_UP and key == curses.KEY_DOWN) or
            (cur_dir == curses.KEY_LEFT and key == curses.KEY_RIGHT) or
            (cur_dir == curses.KEY_RIGHT and key == curses.KEY_LEFT)):
        return key
    return cur_dir

def show_game_over(stdscr):
    screen_height, screen_width = stdscr.getmaxyx()
    stdscr.addstr(screen_height//2, screen_width//2 - 5, "GAME OVER")
    stdscr.addstr(screen_height//2 + 1, screen_width//2 - 10, "Press any key to restart")
    stdscr.refresh()
    # Wait for key press
    while True:
        key = stdscr.getch()
        if key != -1:
            return is_quit_key(key)
        time.sleep(0.1)
    return False

def init_snake(screen_height, screen_width):
    snk_x = screen_width // 4
    snk_y = screen_height // 2
    snake = [
        [snk_y, snk_x],
        [snk_y, snk_x - 1],
        [snk_y, snk_x - 2]
    ]
    return snake


def main(stdscr):
    print("Starting main loop")
    # Turn off cursor blinking (not implemented in webcurses but good practice)
    curses.curs_set(0) 
    stdscr.nodelay(1) # none Blocking
    stdscr.clear()
    quit_game = False

    while not quit_game:
        screen_height, screen_width = stdscr.getmaxyx()
        snake = init_snake(screen_height, screen_width)

        # Initial food position
        food = [screen_height // 2, screen_width // 2]
        stdscr.addstr(food[0], food[1], '*')

        direction = curses.KEY_RIGHT

        while True:
            key = stdscr.getch()
            direction = update_direction(direction, key)
            quit_game = is_quit_key(key)
            if quit_game:
                break

            # Calculate new head position
            head = snake[0]
            new_head = [head[0], head[1]]

            if direction == curses.KEY_DOWN:
                new_head[0] += 1
            elif direction == curses.KEY_UP:
                new_head[0] -= 1
            elif direction == curses.KEY_LEFT:
                new_head[1] -= 1
            elif direction == curses.KEY_RIGHT:
                new_head[1] += 1

            # Wrap around screen
            new_head[0] = new_head[0] % screen_height
            new_head[1] = new_head[1] % screen_width
            
            # Or game over on boundary
            if new_head in snake:
                quit_game = show_game_over(stdscr)
                break

            snake.insert(0, new_head)

            # Check if food eaten
            if snake[0] == food:
                food = None
                while food is None:
                    nf = [
                        random.randint(1, screen_height - 2),
                        random.randint(1, screen_width - 2)
                    ]
                    if nf not in snake:
                        food = nf
                stdscr.addstr(food[0], food[1], '*')
            else:
                tail = snake.pop()
                stdscr.addstr(tail[0], tail[1], ' ')

            stdscr.addstr(snake[0][0], snake[0][1], '#')
            stdscr.refresh()
            
            # Control game speed
            time.sleep(0.1)

os.environ['WEBCURSES_PORT'] = '9014'
curses.wrapper(main)
