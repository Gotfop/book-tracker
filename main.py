import json
import os
from datetime import datetime

DATA_FILE = "books.json"

def load_books():
    """Загружает список книг из JSON-файла."""
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def save_books(books):
    """Сохраняет список книг в JSON-файл."""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(books, f, ensure_ascii=False, indent=2)

def add_book():
    """Добавляет новую книгу с проверкой дубликатов."""
    books = load_books()
    author = input("Автор: ").strip()
    title = input("Название: ").strip()

    # Проверка дубликатов (автор + название)
    for book in books:
        if book["author"].lower() == author.lower() and book["title"].lower() == title.lower():
            print("Ошибка: такая книга уже есть в трекере!")
            return

    while True:
        try:
            rating = int(input("Оценка (1-5): "))
            if 1 <= rating <= 5:
                break
            else:
                print("Оценка должна быть от 1 до 5")
        except ValueError:
            print("Введите целое число")

    date = input("Дата прочтения (ГГГГ-ММ-ДД): ").strip()
    # Простая валидация формата даты
    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Неверный формат даты, будет использована сегодняшняя дата")
        date = datetime.now().strftime("%Y-%m-%d")

    books.append({
        "author": author,
        "title": title,
        "rating": rating,
        "date": date
    })
    save_books(books)
    print("Книга добавлена!")

def show_all_books():
    """Выводит все книги в читаемом виде."""
    books = load_books()
    if not books:
        print("Список книг пуст.")
        return
    for i, book in enumerate(books, start=1):
        print(f"{i}. {book['author']} — «{book['title']}» | Оценка: {book['rating']} | Дата: {book['date']}")

def average_rating():
    """Вычисляет и выводит среднюю оценку всех книг."""
    books = load_books()
    if not books:
        print("Нет книг для подсчёта средней оценки.")
        return
    avg = sum(b["rating"] for b in books) / len(books)
    print(f"Средняя оценка: {avg:.2f}")

def stats_by_author():
    """Показывает количество книг каждого автора."""
    books = load_books()
    if not books:
        print("Нет книг для статистики.")
        return
    stats = {}
    for book in books:
        author = book["author"]
        stats[author] = stats.get(author, 0) + 1
    print("Статистика по авторам:")
    for author, count in stats.items():
        print(f"{author}: {count} книг(а/и)")

def delete_book():
    """Удаляет книгу по индексу из списка."""
    books = load_books()
    if not books:
        print("Нет книг для удаления.")
        return
    show_all_books()
    try:
        idx = int(input("Введите номер книги для удаления: ")) - 1
        if 0 <= idx < len(books):
            removed = books.pop(idx)
            save_books(books)
            print(f"Книга «{removed['title']}» удалена.")
        else:
            print("Неверный номер.")
    except ValueError:
        print("Введите число.")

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
            add_book()
        elif choice == "2":
            show_all_books()
        elif choice == "3":
            average_rating()
        elif choice == "4":
            stats_by_author()
        elif choice == "5":
            delete_book()
        elif choice == "6":
            print("До свидания!")
            break
        else:
            print("Неверный ввод. Попробуйте снова.")

if __name__ == "__main__":
    main()