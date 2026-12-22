"""Work with arrays."""
import numpy as np


def get_array_dimension(prompt):
    """Get an integer dimension of at least 2."""
    while True:
        try:
            value = int(input(prompt))
            if value < 2:
                raise ValueError
            return value
        except ValueError:
            print('Размеры для массива должны быть заданы '
                  'положительными числами. Массив должен быть двумерным')


def input_integer_list(prompt):
    """Input a list of integers."""
    while True:
        user_input = input(prompt)
        try:
            return list(map(int, user_input.split()))
        except ValueError:
            print('Введите целые числа через пробел.')


def get_function_choice(prompt):
    """Input a function choice."""
    while True:
        user_input = input(prompt)
        if user_input in ('a', 'b', 'c', 'd', 'e', 'f', 'g', '0'):
            return user_input
        else:
            print('Введите один из представленных символов.')


def get_menu_choice(prompt, allowed=('0', '1', '2', '3', '4')):
    """Input a menu choice from the allowed values."""
    while True:
        user_input = input(prompt)
        if user_input in allowed:
            return user_input
        else:
            print('Введите одно из представленных чисел.')


def get_array_size():
    """Input size of array."""
    width = get_array_dimension('Введите ширину массива. ')
    height = get_array_dimension('Введите высоту массива. ')
    return width, height


def create_array(width, height, is_random=False):
    """Create an array."""
    if not is_random:
        required_count = width * height
        numbers_input = (f'Введите целые числа через пробел в '
                         f'количестве {required_count}:\n')

        while True:
            numbers = input_integer_list(numbers_input)
            if len(numbers) == required_count:
                array = np.array(numbers).reshape(height, width)
                break
            else:
                print(f'Ошибка! Вы ввели {len(numbers)} чисел, '
                      f'а нужно ровно {required_count}. Попробуйте снова.\n')
    else:
        array = np.random.randint(0, 100 + 1, size=(height, width))
    return array


def choose_array_creation(width, height):
    """Choose a method of array creation."""
    print('1. Создать массив вручную',
          '2. Создать массив автоматически',
          '0. Назад', sep='\n')
    user_input = get_menu_choice('Введите номер программы '
                                 'для ее выполнения: ',
                                 ('0', '1', '2'))
    if user_input == '1':
        return create_array(width, height)
    elif user_input == '2':
        return create_array(width, height, True)
    elif user_input == '0':
        return None


def display_array(array):
    """View an array."""
    print(array)


def replace_elements_below_ten(array):
    """Replace every element lower than 10 for 42."""
    array[array < 10] = 42
    display_array(array)


def square_elements(array):
    """Square all elements of the array."""
    array[:] = array ** 2
    display_array(array)


def calculate_row_column_sums(array):
    """Calculate the sum of each row and column."""
    sum_of_columns = array.sum(axis=0)
    sum_of_rows = array.sum(axis=1)
    print('Сумма каждого столбца: ', *sum_of_columns)
    print('Сумма каждой строки: ', *sum_of_rows)


def find_rows_with_ten(array):
    """Find rows containing at least one element equal to 10."""
    mask = np.any(array == 10, axis=1)
    row_indices = np.where(mask)[0]
    if row_indices.size == 0:
        print('В массиве нет строк, содержащих число 10.')
    else:
        print('Номера строк: ', *row_indices)


def find_max_element_position(array):
    """Find all positions of the maximum element."""
    max_value = array.max()
    positions = np.argwhere(array == max_value)
    print(f'Максимальный элемент: {max_value}')
    for row, column in positions:
        print(f'Номер строки: {row}, номер столбца: {column}')


def transpose_array(array):
    """Display the transposed array."""
    display_array(array.T)


def calculate_mean(array):
    """Calculate the mean of all array elements."""
    mean_value = array.mean()
    print(f'Среднее арифметическое элементов массива: {mean_value}')


def show_menu(array):
    """Show menu of functions for array."""
    while True:
        print('a. Заменить все элементы, которые меньше 10, числом 42',
              'b. Заменить все элементы их квадратами',
              'c. Вычислить сумму элементов каждого столбца и строки',
              'd. Вывести номера строк, в которых есть хотя бы один элемент,'
              ' равный 10',
              'e. Найти все позиции максимального элемента',
              'f. Вывести транспонированный массив',
              'g. Вычислить среднее арифметическое элементов массива',
              '0. Назад', sep='\n')
        user_input = get_function_choice('Введите букву функции '
                                         'для ее выполнения: ')
        if user_input == 'a':
            replace_elements_below_ten(array)
        elif user_input == 'b':
            square_elements(array)
        elif user_input == 'c':
            calculate_row_column_sums(array)
        elif user_input == 'd':
            find_rows_with_ten(array)
        elif user_input == 'e':
            find_max_element_position(array)
        elif user_input == 'f':
            transpose_array(array)
        elif user_input == 'g':
            calculate_mean(array)
        elif user_input == '0':
            break


def exit_program():
    """Exit from program."""
    print('Выход из программы. До свидания!')


def main():
    """Main."""
    width, height = None, None
    array = None
    while True:
        print('1. Ввод размера массива',
              '2. Создание массива',
              '3. Просмотр созданного массива',
              '4. Выполнение функций',
              '0. Выход', sep='\n')
        user_input = get_menu_choice('Введите номер программы '
                                     'для ее выполнения: ')
        if user_input == '1':
            width, height = get_array_size()
        elif user_input == '2':
            if width is None:
                print('Нельзя создать массив, сначала задайте его размер.')
                continue
            new_array = choose_array_creation(width, height)
            if new_array is not None:
                array = new_array
        elif user_input == '3':
            if array is None:
                print('Нельзя посмотреть массив, сначала создайте его.')
                continue
            display_array(array)
        elif user_input == '4':
            if array is None:
                print('Нельзя работать с массивом, сначала создайте его.')
                continue
            show_menu(array)
        elif user_input == '0':
            exit_program()
            break


main()
