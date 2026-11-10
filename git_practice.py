"""Works with arrays"""
import numpy as np


def input_array_size():
    """User inputs size of array"""
    width = int(input())
    height = int(input())
    return width, height


def create_array(width, height, is_random=False):
    """Create an array."""
    if not is_random:
        numbers_input = input(f'Введите целые числа через пробел в '
                              f'количестве {width * height}:\n')
        numbers = list(map(int, numbers_input.split()))
        array = np.array(numbers).reshape(height, width)
    else:
        array = np.random.randint(0, 100 + 1, size=(height, width))
    return array
