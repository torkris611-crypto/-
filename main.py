import random
import time
import os


class TypingTrainer:
    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def show_hand_position(self):
        position = """
        Левая рука:        Правая рука:
        мизинец - ф       указательный - о, л, д
        безымянный - ы    средний - л, д
        средний - в       безымянный - д, ж
        указательный - а  мизинец - ж, э

        Исходная позиция: ФЫВА (лев) - ОЛДЖ (прав)
        """
        print(position)

    def get_random_text(self, level):
        texts = {
            1: "фыва олдж",
            2: "фыва олдж пролб",
            3: "фыва олдж ячсм",
            4: "мама мыла раму",
            5: "python программирование",
            6: "слепая печать это полезно",
            7: "Каждый охотник желает знать где сидит фазан",
        }
        return texts.get(level, texts[1])

    def calculate_speed(self, text, time_taken):
        words = len(text.split())
        minutes = time_taken / 60
        if minutes > 0:
            return round(words / minutes, 2)
        return 0

    def calculate_accuracy(self, original, typed):

        if not original:
            return 0

        correct = 0
        for i in range(min(len(original), len(typed))):
            if original[i] == typed[i]:
                correct += 1

        accuracy = round((correct / len(original)) * 100, 2)
        return accuracy

    def battle_with_mistakes(self, level):

        self.clear_screen()
        print("=" * 60)
        print("            БИТВА С ОШИБКАМИ")
        print("=" * 60)
        print("Правила простые:")
        print("1. Печатайте текст")
        print("2. За каждую ошибку - штраф +1 секунда")
        print("3. Цель: набрать меньше 10 ошибок")
        print("=" * 60)

        self.show_hand_position()
        input("\nНажмите Enter, чтобы начать битву...")


        text = self.get_random_text(level)

        self.clear_screen()
        print("  БИТВА НАЧИНАЕТСЯ! ")
        print("-" * 40)
        print(f"Текст для печати:")
        print(f"\033[92m{text}\033[0m")
        print("-" * 40)


        mistakes = 0
        start_time = time.time()
        user_input = input("> ")
        end_time = time.time()


        for i in range(min(len(text), len(user_input))):
            if text[i] != user_input[i]:
                mistakes += 1


        if len(user_input) < len(text):
            mistakes += (len(text) - len(user_input))
        elif len(user_input) > len(text):
            mistakes += (len(user_input) - len(text))


        penalty_time = mistakes * 1
        total_time = (end_time - start_time) + penalty_time
        speed = self.calculate_speed(text, total_time)


        print("\n" + "=" * 60)
        print("           РЕЗУЛЬТАТЫ БИТВЫ")
        print("=" * 60)
        print(f"Ошибок допущено: \033[91m{mistakes}\033[0m")
        print(f"Чистое время: {end_time - start_time:.2f} сек")
        print(f"Штрафное время: +{penalty_time} сек")
        print(f"Итоговое время: {total_time:.2f} сек")
        print(f"Скорость со штрафом: {speed} слов/мин")


        if mistakes == 0:
            print("\n\033[92m ИДЕАЛЬНАЯ БИТВА! НИ ОДНОЙ ОШИБКИ! \033[0m")
        elif mistakes < 3:
            print("\n\033[92m Отличный бой! Всего несколько ошибок \033[0m")
        elif mistakes < 6:
            print("\n\033[93m Неплохо, но можно точнее! \033[0m")
        elif mistakes < 10:
            print("\n\033[93m Тренируйтесь больше! \033[0m")
        else:
            print("\n\033[91m Вас победили ошибки! Попробуйте снова! \033[0m")

        print("=" * 60)

    def run_lesson_strict(self, level):
        self.clear_screen()
        print("-" * 60)
        print("           ️  СУПЕР-СТРОГИЙ РЕЖИМ ")
        print("-" * 60)
        print("Правила:")
        print("1. Вы должны напечатать текст БЕЗ ОШИБОК")
        print("2. Если ошиблись хотя бы в одном символе - урок провален")
        print("-" * 60)

        self.show_hand_position()
        input("\nНажмите Enter, чтобы начать...")

        attempt = 1
        total_time = 0
        best_time = float('inf')

        while True:
            self.clear_screen()
            text = self.get_random_text(level)

            print("-" * 60)
            print(f"ПОПЫТКА № {attempt}")
            print("-" * 60)
            print("ТЕКСТ ДЛЯ ПЕЧАТИ:")
            print("-" * 60)
            print(f"\n{text}\n")
            print("-" * 60)
            print("Начинайте печатать (Enter для проверки):")
            print("-" * 60)

            start_time = time.time()
            user_input = input("> ")
            end_time = time.time()

            time_taken = end_time - start_time
            total_time += time_taken

            if user_input == text:
                speed = self.calculate_speed(text, time_taken)

                print("\n" + "-" * 60)
                print(" ПОБЕДА! Текст напечатан идеально!")
                print("-" * 60)
                print(f"Попытка №{attempt}")
                print(f"Время попытки: {time_taken:.2f} секунд")
                print(f"Скорость: {speed} слов в минуту")
                print(f"Всего времени затрачено: {total_time:.2f} секунд")

                if time_taken < best_time:
                    best_time = time_taken
                    print(f" Это лучшая попытка!")

                print("-" * 60)
                break
            else:
                print("\n" + "!" * 60)
                print(" ОШИБКА! Текст напечатан неправильно!")
                print("!" * 60)

                error_pos = -1
                for i in range(min(len(text), len(user_input))):
                    if text[i] != user_input[i]:
                        error_pos = i
                        break

                if error_pos == -1 and len(user_input) < len(text):
                    error_pos = len(user_input)

                if error_pos >= 0:
                    print(f"\nОшибка на позиции {error_pos + 1}:")
                    if error_pos < len(user_input):
                        print(f"  Ожидалось: \033[92m{text[error_pos]}\033[0m")
                        print(f"  Получено:  \033[91m{user_input[error_pos]}\033[0m")
                    else:
                        print(f"  Ожидалось: \033[92m{text[error_pos]}\033[0m")
                        print(f"  Получено:  \033[91m(нет символа - вы ввели меньше)\033[0m")

                    print(f"\n{text}")
                    print(f"{' ' * error_pos}^")
                    print(f"{' ' * error_pos}Здесь ошибка")

                speed = self.calculate_speed(text, time_taken)
                print(f"\nВремя этой попытки: {time_taken:.2f} секунд")
                print(f"Скорость: {speed} слов в минуту")
                print(f"Всего времени затрачено: {total_time:.2f} секунд")

                print("\n" + "-" * 60)
                print("Хотите попробовать еще раз?")
                print("1. Да, попробовать снова")
                print("2. Нет, вернуться в меню")

                choice = input("Выберите (1/2): ")
                if choice != "1":
                    break

                attempt += 1

    def run_lesson(self, level):
        self.clear_screen()
        print(f"=== Урок {level} (Обычный режим) ===")
        self.show_hand_position()

        input("\nНажмите Enter, чтобы начать...")
        self.clear_screen()

        text = self.get_random_text(level)
        print(f"Напечатайте этот текст:\n\n{text}\n")
        print("-" * 50)

        start_time = time.time()
        user_input = input("> ")
        end_time = time.time()

        time_taken = end_time - start_time
        speed = self.calculate_speed(text, time_taken)

        if user_input == text:
            correct = len(text)
        else:
            correct = sum(1 for o, t in zip(text, user_input) if o == t)
        accuracy = round((correct / len(text)) * 100, 2)

        print("\n" + "-" * 50)
        print("РЕЗУЛЬТАТЫ:")
        print(f"Время: {time_taken:.2f} секунд")
        print(f"Скорость: {speed} слов в минуту")
        print(f"Точность: {accuracy}%")

    def main_menu(self):
        while True:
            self.clear_screen()
            print("-" * 60)
            print("           ТРЕНАЖЕР СЛЕПОЙ ПЕЧАТИ")
            print("-" * 60)
            print("1. Урок 1 - Домашний ряд")
            print("2. Урок 2 - Верхний ряд")
            print("3. Урок 3 - Нижний ряд")
            print("4. Урок 4 - Простые слова")
            print("5. Урок 5 - Сложные слова")
            print("6. Случайный урок (обычный)")
            print("7. СУПЕР-СТРОГИЙ РЕЖИМ")
            print("8.  БИТВА С ОШИБКАМИ (НОВОЕ!)")
            print("9. Показать позицию пальцев")
            print("0. Выход")
            print("-" * 60)

            choice = input("Выберите урок: ")

            if choice == "0":
                print("До свидания! Тренируйтесь регулярно!")
                break
            elif choice == "1":
                self.run_lesson(1)
            elif choice == "2":
                self.run_lesson(2)
            elif choice == "3":
                self.run_lesson(3)
            elif choice == "4":
                self.run_lesson(4)
            elif choice == "5":
                self.run_lesson(5)
            elif choice == "6":
                level = random.randint(1, 7)
                self.run_lesson(level)
            elif choice == "7":
                level = random.randint(1, 7)
                self.run_lesson_strict(level)
            elif choice == "8":
                level = random.randint(1, 7)
                self.battle_with_mistakes(level)
            elif choice == "9":
                self.show_hand_position()
                input("\nНажмите Enter, чтобы продолжить...")
                continue

            input("\nНажмите Enter, чтобы вернуться в меню...")


if __name__ == "__main__":
    trainer = TypingTrainer()
    trainer.main_menu()