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


def view_array(array):
    """View an array."""
    width = array.shape[1] // 2
    print('- ' * width)
    print(array)
    print('- ' * width)


def replace_elements(array):
    """Replace every element lower than 10 for 42."""
    array[array < 10] = 42
    return array


def replace_all_elements(array):
    """Replace every element for their squared version."""
    array = array ** 2
    return array


def calculate_summ(array):
    """Calculate sum of elements of every column and row."""
    sum_of_columns = array.sum(asix=0)
    sum_of_rows = array.sum(asix=1)
    print('Сумма каждого столбца:', *sum_of_columns,
          'Сумма каждой строки:', *sum_of_rows, sep='\n')


def find_rows(array):
    """Find rows there is at least one element equals 10."""
    mask = np.any(array == 10, asix=1)
    row_index = np.where(mask)[0] + 1
    print('Номера строк:', *row_index)


def find_row(array):
    """Find row with max average of its elements."""
    row_averages = array.mean(asix=1)
    index_of_max = np.argmax(row_averages)
    print(f'Номер строки с максимальным средниеарифметическим '
          f'ее элементов{index_of_max}')


def show_main_menu():
    """Show main menu."""
    print('1. Ввод размера массива',
          '2. Создание массива',
          '3. Просмотр созданного массива',
          '4. Выполнение функций',
          '0. Выход',
          'Введите номер программы для ее выполнения:', sep='\n', end=' ')


def show_menu(array):
    """Show menu of functions for array."""
    print('a. Заменить все элементы, которые меньше 10, числом 42',
          'b. Заменить все элеметы их квадратами',
          'c. Вычислить сумму элементов кадого столбца и строки',
          'd. Вывести номера строк, в которых есть хотя бы один элемент,'
          'равный 10',
          'e. Найти номер строки и столбца максимального элемента',
          '0. Выход',
          'Введите букву функции для ее выполнения: ', sep='\n')
    user_input = input()
    if user_input == 'a':
        replace_elements(array)
    if user_input == 'b':
        replace_all_elements(array)
    if user_input == 'c':
        calculate_summ(array)
    if user_input == 'd':
        find_rows(array)
    if user_input == 'e':
        find_row(array)
    if user_input == '0':
        main()


def exit_programm():
    """Exit from programm."""
    print('Выход из программы. До свидания!')


def main():
    """Main."""
    show_main_menu()
    user_input = input()
    column, row = None, None
    array = None
    while True:
        if user_input == '1':
            column, row = input_array_size()
        if user_input == '2':
            array = choose_creating_array(column, row)
        if user_input == '3':
            view_array(array)
        if user_input == '4':
            show_menu(array)
        if user_input == '0':
            exit_programm()
            break
