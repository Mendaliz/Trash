import random
import os


def clear():
    return os.system('cls')


class Square:

    def __init__(self, is_bomb=False, is_flag=False, is_opened=False):
        self.count_near = 0
        self.is_bomb = is_bomb
        self.is_flag = is_flag
        self.is_opened = is_opened

    def count_bobs_near_plus(self, count):
        self.count_near += count

    def set_bomb(self):
        self.is_bomb = True

    def set_flag(self):
        self.is_flag = True

    def del_flag(self):
        self.is_flag = False

    def open(self, field, y, x):
        self.is_opened = True
        if self.is_bomb is True:
            return True
        check = self.count_near == 0
        if check is True:
            for y1 in range(-1, 2):
                if (y == 0 and y1 == -1) or (y == len(field) - 1 and y1 == 1):
                    continue
                for x1 in range(-1, 2):
                    if (x == 0 and x1 == -1) or (x == len(field[0]) - 1 and x1 == 1) \
                            or field[y + y1][x + x1].is_opened is True or field[y + y1][x + x1].is_bomb is True:
                        continue
                    field[y + y1][x + x1].open(field, y + y1, x + x1)
        return False

    def __str__(self):
        if self.is_opened is True:
            if self.is_bomb is True:
                return " * "
            return f" {self.count_near if self.count_near != 0 else ' '} "
        return f"[{'F' if self.is_flag is True else ' '}]"


def print_field(field):
    print('   ' + ''.join(str(i) + ' ' * (3 - len(str(i))) for i in range(len(field[0]))))
    for y in range(len(field)):
        print(*([str(y) + ' ' * (3 - len(str(y)))] + [field[y][x] for x in range(len(field[0]))]), sep='')


def create_bombs(field):
    bombs_are = []
    i = 0
    while i < int(40 / (16 * 16) * (len(field) * len(field[0]))):
        rand_place = (random.randrange(0, len(field)), random.randrange(0, len(field[0])))
        if rand_place in bombs_are:
            continue
        bombs_are.append(rand_place)
        field[rand_place[0]][rand_place[1]].set_bomb()
        i += 1
        for y1 in range(-1, 2):
            if (rand_place[0] == 0 and y1 == -1) or (rand_place[0] == len(field) - 1 and y1 == 1):
                continue
            for x1 in range(-1, 2):
                if (rand_place[1] == 0 and x1 == -1) or (rand_place[1] == len(field[0]) - 1 and x1 == 1):
                    continue
                field[rand_place[0] + y1][rand_place[1] + x1].count_bobs_near_plus(1)
    return i


def main():  # 16х16 40 бомб.
    nums = input("Введите размер доски по х и у (до 99) через пробел. Оптимальный вариант 16х16: ").split()
    length_field = int(nums[0])
    height_field = int(nums[1])
    field = [[Square() for __ in range(length_field)] for _ in range(height_field)]
    count_need_open = length_field * height_field - create_bombs(field)
    while True:
        print_field(field)
        print("Чтобы открыть клетку введите: open x y\n"
              "Чтобы поставить флажок введите: put x y\n"
              "")
        try:
            message = input().split()
            if (message[0] != "open" and message[0] != "put") \
                    or message[1].isdigit() is False or message[-1] is False or len(message) != 3:
                clear()
                print("Некоректный ввод. Попробуйте ещё раз.")
                print()
            elif message[0] == "put":
                field[int(message[2])][int(message[1])].set_flag()
                clear()
            else:
                if field[int(message[2])][int(message[1])].open(field, int(message[2]), int(message[1])) is True:
                    clear()
                    print("Вы проиграли!")
                    print()
                    print_field(field)
                    input()
                    break
                else:
                    count_need_open -= 1
            if count_need_open == 0:
                clear()
                print("Вы выиграли!")
                print()
                print_field(field)
                input()
        except Exception:
            clear()
            print("Некоректный ввод. Попробуйте ещё раз.")
            print()


main()
