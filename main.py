import json
import os

DATA_FILE = "books.json"

def load_books():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def save_books(books):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(books, f, ensure_ascii=False, indent=2)

def main():
    while True:
        print("\n=== Трекер прочитанных книг ===")
        print("1. Добавить книгу")
        print("2. Показать все книги")
        print("3. Показать среднюю оценку")
        print("4. Статистика по авторам")
        print("5. Удалить книгу")
        print("6. Выход")
        choice = input("Выберите действие: ").strip()
        if choice == "1":
            print("Функция добавления книги (будет реализована)")
        elif choice == "2":
            print("Функция показа книг (будет реализована)")
        elif choice == "3":
            print("Функция средней оценки (будет реализована)")
        elif choice == "4":
            print("Функция статистики (будет реализована)")
        elif choice == "5":
            print("Функция удаления (будет реализована)")
        elif choice == "6":
            print("До свидания!")
            break
        else:
            print("Неверный ввод")

if __name__ == "__main__":
    main()