import tkinter as tk
from tkinter import messagebox
from random import shuffle
import json
import os

#Создание главного окна
root = tk.Tk()
root.title("Найди пару")
root.geometry("800x620")

#Функция для меню игры
def menu():
    clear()
    #Задаёт размеры для столбцов и колонок
    root.rowconfigure(0, weight=1)
    root.rowconfigure(1, weight=1)
    root.rowconfigure(2, weight=8)
    root.columnconfigure(0, weight=1)
    root.columnconfigure(1, weight=1)
    root.columnconfigure(2, weight=1)
    root.columnconfigure(3, weight=1)
    #Текст с названием игры
    tk.Label(root,text="Игра найди пару", font=('Arial', 20)).grid(row=0, column=1, columnspan=2)
    tk.Label(root,text="Меню", font=('Arial', 30)).grid(row=1, column=1, columnspan=2)
    #Кнопки навигации
    tk.Button(root, text="Новая игра", command=choise_difficult, font=('Arail', 16)).grid(row=2,column=0, padx=10, pady=10)
    continue_button = tk.Button(root, text="Продолжить", font=('Arail', 16))
    continue_button.grid(row=2,column=1, padx=10, pady=10)
    tk.Button(root, text="Рекорды", command=rating, font=('Arail', 16)).grid(row=2,column=2, padx=10, pady=10)
    tk.Button(root, text="Выход", command=lambda: root.destroy(), font=('Arail', 16)).grid(row=2,column=3, padx=10, pady=10)
    #Открывает файл с сохранением и записывает данные из него если он существует иначе кнопка Продолжить становится неактивной
    try:
        with open('save.json') as file:
            save_data = json.load(file)
            difficult = save_data["difficult"]
            count_moves = save_data["count_moves"]
            total_seconds = save_data["total_seconds"]
            field = save_data["field"]
            open_cells = save_data["open_cells"]
            continue_button.config(command= lambda:game(difficult, count_moves, total_seconds, field, open_cells))
    except FileNotFoundError:
        continue_button.config(state='disabled')
#Функция для окна с рейтингами
def rating():
    clear()
    rating_data = {}
    
    #Задаёт размеры для столбцов и колонок
    root.columnconfigure(0, weight=1)
    root.columnconfigure(1, weight=1)
    root.rowconfigure(0, weight=1)
    root.rowconfigure(1, weight=10)
    root.rowconfigure(2, weight=1)
    #Подписи для listbox
    tk.Label(root, text="4x4", font=("Arial", 40)).grid(row=0, column=0,pady=5)
    tk.Label(root, text="6x6", font=("Arial", 40)).grid(row=0, column=1,pady=5)


    #listbox хранящие статистику игр
    listbox_4X4 = tk.Listbox(root, bd=0, selectmode=tk.SINGLE, font=('Arail', 16), selectbackground='#ffffff')
    listbox_4X4.yview_scroll(number=1, what='units')

    listbox_6X6 = tk.Listbox(root, bd=0, selectmode=tk.SINGLE, font=('Arail', 16), selectbackground='#ffffff')
    listbox_6X6.yview_scroll(number=1, what='units')
    #Пытается открыть файл с рейтингами и записывает данные из него в соответствующие listbox
    try:
        with open('rating.json') as file:
            rating_data = json.load(file)
            rating_data = sorted(rating_data, key=lambda item: (item['count_moves'], item['total_seconds']))
            position_4 = 1
            position_6 = 1
            for i in rating_data:
                minutes = int((i['total_seconds']) % 3600) // 60
                seconds = int(i['total_seconds']) % 60
                data = f'Ходы: {i['count_moves']} время: {minutes:02}:{seconds:02}'
                if i['difficult'] == '4x4':
                    listbox_4X4.insert(tk.END, f'{position_4}. {data}')
                    position_4 += 1
                else:
                    listbox_6X6.insert(tk.END, f'{position_6}. {data}')
                    position_6 += 1
    except FileNotFoundError:
        pass
    #Создаёт listbox и кнопку возвращения в меню
    listbox_4X4.grid(row=1, column=0, sticky='nsew', padx=10, pady=50)
    listbox_6X6.grid(row=1, column=1, sticky="nsew", padx=10, pady=50)
    tk.Button(root, text="Меню", command=menu, font=('Arail', 16)).grid(row=2,column=0, columnspan=2, pady=5)



#Функция для выбора размера поля, появляется после нажатия кнопки Новая игра
def choise_difficult():
    clear()
    choise_difficult_label = tk.Label(root, text="Выберите сложность", font=('Arail', 50))
    choise_difficult_label.pack()

    tk.Button(root, text='4x4', command= lambda: game('4x4',0,0, [], []), font=('Arail', 40)).pack(pady=60)
    tk.Button(root, text='6x6', command= lambda: game('6x6',0,0, [], []), font=('Arail', 40)).pack(pady=60)

#очищает все элементы находящиеся на окне и сбрасывает настройки для колонок и столбцов
def clear():
    for i in range(10):
        root.columnconfigure(i,weight=0)
        root.rowconfigure(i,weight=0)
    widgets = root.winfo_children()
    for i in widgets:
        i.destroy()

#функция для основной игры, принимает сложность, количество сделанных шагов, общее время игры, сгенерированного поля и открытых клеток
def game(difficult, count_moves, total_seconds, field, open_cells):
    clear()
    #Хранит размер поля
    size = int(difficult[-1])
    #Если размер поля передаваемого в функцию равен нулю, случайно генерирует его в соответствие с выбранным размером
    if len(field) == 0:
        if difficult == '4x4':
            field = [u'\U0001F347',u'\U0001F348',u'\U0001F349',u'\U0001F350',u'\U0001F351',u'\U0001F352',u'\U0001F353',u'\U0001F354',u'\U0001F347',u'\U0001F348',u'\U0001F349',u'\U0001F350',u'\U0001F351',u'\U0001F352',u'\U0001F353',u'\U0001F354']
            shuffle(field)
        else:
            field = [u'\U0001F347',u'\U0001F348',u'\U0001F349',u'\U0001F350',u'\U0001F351',u'\U0001F352',u'\U0001F353',u'\U0001F354',u'\U0001F347',u'\U0001F348',u'\U0001F349',u'\U0001F350',u'\U0001F351',u'\U0001F352',u'\U0001F353',u'\U0001F354', u'\U0001F355', u'\U0001F355', u'\U0001F356', u'\U0001F356', u'\U0001F357', u'\U0001F357', u'\U0001F358', u'\U0001F358', u'\U0001F359', u'\U0001F359', u'\U0001F360', u'\U0001F360', u'\U0001F361', u'\U0001F362', u'\U0001F363', u'\U0001F363', u'\U0001F364', u'\U0001F364', u'\U0001F365', u'\U0001F365']
            shuffle(field)
    #создание кнопок
    button_list = {}
    for i in range(len(field)):
        button_check = tk.Button(root, font=("Arial", 40))
        button_check.config(command=lambda btn=button_check, index=i:check(index))
        #список всех кнопок для обращения к ним
        button_list[i] = button_check
        root.columnconfigure((i)%size, weight=1)
        root.rowconfigure(((i)//size)+1, weight=1)
        button_check.grid(row=((i)//size)+1, column=(i)%size, sticky='news', padx=5, pady=5)
    #Добавляет в общий рейтинг результаты текущей игры
    def add_to_rating(difficult_win, count_moves_win,total_seconds_win):
            #Удаляет сохранение текущей игры если оно есть т.к игра завершилась
            try:
                os.remove('save.json')
            except FileNotFoundError:
                pass
            #Словарь с результатами игры
            new_res = {
                        "difficult": difficult_win,
                        "count_moves": count_moves_win,
                        "total_seconds": total_seconds_win
                    }
            #Берёт старые значения из файла с топом
            try:
                with open('rating.json') as file:
                    ratind_data = json.load(file)
                    
            except FileNotFoundError:
                ratind_data = []
            #Добавляет результаты игры в топ
            with open('rating.json', 'w') as file:
                ratind_data.append(new_res)
                ratind_data = json.dumps(ratind_data)
                file.write(ratind_data)
    #Счётчик для посхалки
    pashalka = 0
    def check(index):
        nonlocal field, open_cells, count_moves, pashalka
        #Проверяет нет ли индекса нажатой кнопки в уже открытых
        if index in open_cells:
            messagebox.showinfo("Ошибка", "Ячейка уже открыта")
            return
        count_moves += 1
        count_moves_label.config(text=f'Ходов: {count_moves}')
        open_cells.append(index)
        show(open_cells)
        #Если количество открытых клеток равняется размеру всего поля, значит ты выйграл
        if len(open_cells) == size**2:
            add_to_rating(difficult,count_moves,total_seconds)
            win_menu(count_moves, total_seconds)
        #Проверяет каждое 2 нажатие
        elif len(open_cells) % 2 == 0:
            #Если последние 2 открытые карточки не имеют одинаковые значения они скрываются через 1 секунду
            if field[open_cells[-1]] != field[open_cells[-2]]:
                open_cells = open_cells[:-2]
                root.after(1000, lambda:show(open_cells))
        # Если нажать на кнопку в левом верхнем углу 5 раз откроется всё поле
        if index == 0:
            pashalka += 1
            if pashalka == 5:
                    show([x for x in range(0,16)])
    #Окно с результатом победы
    def win_menu(count_moves, total_seconds):
        pause_timer()
        win_window = tk.Toplevel(root)
        minutes = int((total_seconds % 3600) // 60)
        seconds = int(total_seconds % 60)
        time_string = f'Время: {minutes:02}:{seconds:02}'
        win_window.title("Победа")
        tk.Label(win_window, text="Вы выйграли!", font=('Arail', 16)).pack(pady=5)
        tk.Label(win_window, text=f'Ходов: {count_moves}, {time_string}', font=('Arail', 16)).pack(pady=5)
        win_window.geometry("330x200")
        win_window.grab_set()


        tk.Button(win_window, text="Новая игра", command=lambda:switch_mode('new_game'), font=('Arail', 16)).pack(pady=5)
        tk.Button(win_window, text="В меню", command=lambda: switch_mode("menu_after_win"), font=('Arail', 16)).pack()
    #Показывает значения открытых карточек, не открытыет показывает как эмодзи игральной карты
    def show(open_cells):
        for i in button_list:
            if i in open_cells:
                button_list[i].config(text=field[i])
            else:
                button_list[i].config(text=u'\U0001F0A0')
    
    
    show(open_cells)
    
    
    #количество ходов
    count_moves_label = tk.Label(root, text=f'Ходов: {count_moves}', font=('Arail', 16))
    count_moves_label.grid(row=0, column=0, columnspan=size//2)

    #таймер
    timer = tk.Label(root, text=f'Время: 00:00', font=('Arail', 16))
    timer.grid(row=0, column=1, columnspan=size//2)
    timer_is_running = False
    after_id = None
    #обновление таймера
    def start_timer():
        nonlocal timer_is_running
        if not timer_is_running:
            timer_is_running = True
            update_timer()
    #Раз в секунду обновляет значение таймера
    def update_timer():
        nonlocal after_id, total_seconds
        if timer_is_running:
            total_seconds += 1
            minutes = int((total_seconds % 3600) // 60)
            seconds = int(total_seconds % 60)
            time_string = f'Время: {minutes:02}:{seconds:02}'
            timer.config(text=time_string)
            after_id = root.after(1000, update_timer)
    #Останавливает таймер
    def pause_timer():
        nonlocal after_id, timer_is_running
        timer_is_running = False
        if after_id != None:
            root.after_cancel(after_id)
            after_id = None
    #Сохраняет состояние игры
    def save():
        with open('save.json', 'w') as save:
            #Словарь с состоянием игры
            save_data = {
                'difficult': difficult,
                'count_moves': count_moves,
                'total_seconds': total_seconds,
                'field': field,
                'open_cells': open_cells
            }
            #Записывает в json состояние игры
            save_data = json.dumps(save_data)
            save.write(save_data)
    #Меню паузы
    def pause_menu():
        pause_timer()
        pause_window = tk.Toplevel(root)
        pause_window.title("Пауза")
        tk.Label(pause_window, text="Игра приостановлена").pack()
        pause_window.geometry("250x100")
        pause_window.grab_set()
        def continue_timer():
            start_timer()
            pause_window.destroy()
        tk.Button(pause_window, text="Продолжить", command=continue_timer).pack()
        tk.Button(pause_window, text="В меню", command=lambda: switch_mode("menu")).pack()

    #Функция для смены режима при нажатии на кнопки меню и новая игра
    def switch_mode(mode):
        pause_timer()
        if mode == 'new_game':
            choise_difficult()
        elif mode == 'menu_after_win':
            menu()
        else:
            save()
            menu()

    tk.Button(root, text="Новая игра", command=lambda: switch_mode('new_game')).grid(row=7,column=0,columnspan=size//3, padx=10, pady=10)
    tk.Button(root, text="Пауза", command=pause_menu).grid(row=7, column=(size//2)-1, padx=10,columnspan=2, pady=10)
    tk.Button(root, text="Меню", command=lambda: switch_mode("menu")).grid(row=7,column=size-1, columnspan=size//3, padx=10, pady=10)
    start_timer()

#запускает меню при открытии игры
menu()

root.mainloop()