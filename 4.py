def input_error(func):
    """
    Декоратор для обробки помилок введення користувача.
    Обробляє: ValueError, KeyError, IndexError.
    """
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)

        except ValueError:
            # Неправильна кількість/формат аргументів
            return "Give me name and phone please."

        except IndexError:
            # Не вистачає аргументів (наприклад, немає імені)
            return "Enter user name."

        except KeyError:
            # Контакт не знайдено
            return "Contact not found."

    return inner


def parse_input(user_input: str):
    """
    Розбирає введення на команду та аргументи.
    Команда не чутлива до регістру.
    """
    parts = user_input.strip().split()
    if not parts:
        return "", []
    return parts[0].lower(), parts[1:]


@input_error
def add_contact(args, contacts: dict) -> str:
    name, phone = args  # ValueError якщо не 2 аргументи
    contacts[name] = phone
    return "Contact added."


@input_error
def change_contact(args, contacts: dict) -> str:
    name, phone = args  # ValueError якщо не 2 аргументи
    if name not in contacts:
        raise KeyError
    contacts[name] = phone
    return "Contact updated."


@input_error
def show_phone(args, contacts: dict) -> str:
    name = args[0]  # IndexError якщо немає імені
    if name not in contacts:
        raise KeyError
    return contacts[name]


@input_error
def show_all(args, contacts: dict) -> str:
    # args тут не потрібні, але залишаємо сигнатуру однаковою
    if not contacts:
        return "No contacts saved."
    return "\n".join(f"{name}: {phone}" for name, phone in contacts.items())


def main() -> None:
    contacts = {}
    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ")
        command, args = parse_input(user_input)

        if command in ("close", "exit"):
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "all":
            print(show_all(args, contacts))
        elif command == "":
            # Enter без команди — просто повторюємо цикл
            continue
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()
