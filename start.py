import argparse
import os

from database import GHUDatabase


def clean_artifacts(remove_csv: bool = True) -> None:
    """Опционально удалить экспортированные CSV."""
    if not remove_csv:
        return
    for file in os.listdir("."):
        if file.endswith(".csv"):
            os.remove(file)
            print(f"Удалён файл: {file}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Запуск системы учёта ГЖУ")
    parser.add_argument(
        "--reset-db",
        action="store_true",
        help="Удалить ghu_database.db и создать заново с демо-данными",
    )
    args = parser.parse_args()

    if args.reset_db:
        GHUDatabase(reset=True)
        print("База пересоздана с тестовыми данными.")

    clean_artifacts()

    print("\nЗапуск приложения...")
    print("=" * 50)

    from main import main as run_gui

    run_gui()


if __name__ == "__main__":
    main()