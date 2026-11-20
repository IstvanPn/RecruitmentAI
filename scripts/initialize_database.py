
from database.db import (
    initialize_database,
    get_database_summary,
    health_check
)


def main():

    print("=" * 55)
    print("AI RECRUITMENT COMPANY")
    print("DATABASE INITIALIZATION")
    print("=" * 55)

    initialize_database()

    result = health_check()

    if result["status"] != "healthy":
        raise RuntimeError(result)

    print("\nDATABASE STATUS: HEALTHY")
    print("\nREGISTERED TABLES:")

    summary = get_database_summary()

    for table, count in summary.items():
        print(f"{table}: {count}")

    print("\nDATABASE INITIALIZATION COMPLETE.")


if __name__ == "__main__":
    main()
