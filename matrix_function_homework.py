from random import randint


def information_matrix():
    m = input('Введите количество строк для вашей матрицы: ')
    n = input('Введите количество столбцов для вашей матрицы: ')
    if m.isdigit() and n.isdigit():
        m = int(m)
        n = int(n)
        return m,n
    return 0, 0


def create_matrix(m: int, n: int):
    matrix = []
    user_choice_generate_number: str = input('Введите предел генерации чисел для вашей матрицы (нижний предел 0): ')
    if user_choice_generate_number.isdigit() and m != 0 and n != 0:
        user_choice_generate_number: int = int(user_choice_generate_number)
        for i in range(m):
            empty_row = []
            matrix.append(empty_row)
            for j in range(n):
                elem = randint(0, user_choice_generate_number)
                matrix[i].append(elem)
            print(matrix[i])
        return matrix
    return 0

def search_min_max():
    m, n = information_matrix()
    matrix = create_matrix(m, n)
    if matrix != 0:
        min_row = 0
        min_col = 0
        max_row = 0
        max_col = 0
        for i in range(m):
            for j in range(n):
                if matrix[i][j] < matrix[min_row][min_col]:
                    min_row: int = i
                    min_col: int = j
                if matrix[i][j] > matrix[max_row][max_col]:
                    max_row: int = i
                    max_col: int = j
        print(f"Индекс в строке для минимального значения матрицы: {min_row}, в столбце: {min_col}")
        print(f"Индекс в строке для максимального значения матрицы: {max_row}, в столбце: {max_col}")
    else:
        print('Ошибка при генерации матрицы')

def summ_elements_matrix():
    m, n = information_matrix()
    matrix = create_matrix(m, n)
    if matrix != 0:
        summ_elements = 0
        for i in range(m):
            for j in range(n):
                summ_elements += matrix[i][j]
        print(summ_elements)
    else:
        print('Ошибка в генерации матрицы!')



def composition_elements_matrix():
    m, n = information_matrix()
    matrix = create_matrix(m, n)
    if matrix != 0:
        column_user = input('Выберите столбец для перемножения столбцов вашей матрицы: ')
        if column_user.isdigit():
            column_user = int(column_user) - 1
            for num_row in range(m):
                for num_col in range(n):
                    print(f"{matrix[num_row][num_col]} * {matrix[num_row][column_user]} = {matrix[num_row][num_col] * matrix[num_row][column_user]}")
        else:
            print(f"Ошибка. Подходят числа от 0 до {len(m)}")
    else:
        print('Ошибка в генерации матрицы!')

def summ_special_elements_matrix():
    m, n = information_matrix()
    matrix = create_matrix(m, n)
    if matrix != 0:
        row_user: str = input('Выберите строку для нахождения суммы каждого элемента этой строки с вашей строкой в вашей матрицы: ')
        if row_user.isdigit():
            row_user: int = int(row_user) - 1
            if 1 <= row_user <= m - 1:
                for num_row in range(m):
                    for num_col in range(n):
                        print(f"строка {num_row + 1}, столбец {num_col + 1}, его значение: {matrix[num_row][num_col]} + значение того же столбца из вашей строки: {matrix[row_user][num_col]} = {matrix[row_user][num_col] + matrix[num_row][num_col]}")
            else:
                print(f"Ошибка. Подходят числа от 0 до {m}")
    else:
        print('Ошибка в генерации матрицы')

def search_number_column_matrix():
    m, n = information_matrix()
    matrix = create_matrix(m, n)
    if matrix != 0:
        search_column: int = 0
        search_user_number: str = input('Введите число чтобы найти его совпадения в столбцах вашей матрицы: ')
        if search_user_number.isdigit():
            search_user_number: int = int(search_user_number)
            if 1 <= search_user_number <= 100:
                for i in range(n):
                    for j in range(m):
                        if matrix[j][i] == search_user_number:
                            search_column += 1
                        if j == m - 1 and search_column >= 1:
                            print(f'Столбец {i + 1} имеет совпадения')
                            search_column: int = 0
                        elif j == m - 1 and search_column == 0:
                            print(f'Столбец {i + 1} не имеет совпадений')
                            search_column: int = 0
            else:
                print(f'Числа в матрице генерируются от 1 до 100')
        else:
            print('Ошибка. Алгоритм обрабатывает числа начинающиеся с 1')
    else:
        print('Ошибка генерации матрицы')

def summ_diagonal_elements_matrix():
    m, n = information_matrix()
    matrix = create_matrix(m, n)
    if matrix != 0:
        diagonal_elements_main = 0
        diagonal_elements_addition = 0
        for i in range(m):
            for j in range(n):
                if i == j:
                    diagonal_elements_main += matrix[i][j]
                if i + j == n - 1:
                    diagonal_elements_addition += matrix[i][j]
        print(f'Сумма элементов на главной диагонали матрицы равна {diagonal_elements_main}')
        print(f'Сумма элементов на побочной диагонали матрицы равна {diagonal_elements_addition}')
    else:
        print('Ошибка генерации матрицы!')

def binary_matrix():
    m, n = information_matrix()
    matrix = create_matrix(m, n)
    if matrix != 0:
        #summ_column = 0
        for i in range(m):
            matrix[i].append(sum(matrix[i]) % 2)
            # for j in range(n):
            #     summ_column += matrix[i][j]
            #     if j == n - 1 and summ_column % 2 == 0:
            #         matrix[i].append(0)
            #         summ_column = 0
            #     elif j == n - 1 and summ_column % 2 == 1:
            #         matrix[i].append(1)
            #         summ_column = 0
        for i in range(len(matrix)):
            for j in range (len(matrix[i])):
                print(matrix[i][j], end = ' ')
            print()
    else:
        print('Ошибка генерации матрицы!')

def menu():
    is_continue = True
    print(f'Добро пожаловать в навигатор домашних задач!')
    print(
        f'Список всех задач: \n1.Функция создания матрицы \n2.Поиск индекса в матрице минимального и максимального значений '
        f'\n3.Нахождение суммы всех элементов матрицы \n4.Перемножение значений матрицы со значением из столбца \n5.Сумма значений каждой строки матрицы со значением строки пользователя из этой же матрицы'
        f'\n6.Алгоритм ищущий ваше число в строках матрицы и скажет какой столбец имеет совпадения, а какой нет \n7.Поиск суммы на диагоналях матрицы \n8. Бинарная четная матрица')
    while is_continue:
        choise = input('Выбираем? (1 - 8) или ну нахер?(0): ')
        if choise == '0':
            is_continue = False
            print('Отец!')
        elif choise == '1':
            m, n = information_matrix()
            matrix = create_matrix(m, n)
            if matrix == 0:
                print('Ошибка в генерации матрицы!')
        elif choise == '2':
            search_min_max()
        elif choise == '3':
            summ_elements_matrix()
        elif choise == '4':
            composition_elements_matrix()
        elif choise == '5':
            summ_special_elements_matrix()
        elif choise == '6':
            search_number_column_matrix()
        elif choise == '7':
            summ_diagonal_elements_matrix()
        elif choise == '8':
            binary_matrix()
        else:
            print('Ну это ваш косяк! исправляйтесь!')


menu()