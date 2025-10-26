import argparse
import pathlib
from typing import Iterable

import psycopg2
from sqlalchemy.engine import make_url

from app.config import settings


def execute_sql_file(connection, sql_path: pathlib.Path) -> None:
    with sql_path.open("r", encoding="utf-8") as file:
        sql = file.read()
    with connection.cursor() as cursor:
        cursor.execute(sql)
    connection.commit()


def iter_sql_files(paths: Iterable[str]) -> Iterable[pathlib.Path]:
    for path_str in paths:
        path = pathlib.Path(path_str)
        if not path.exists():
            raise FileNotFoundError(f"SQL file not found: {path}")
        yield path


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Apply raw SQL files sequentially.")
    parser.add_argument("sql_files", nargs="+", help="Paths to .sql files to run in order")
    args = parser.parse_args(argv)

    db_url = make_url(settings.DATABASE_URL)
    connection = psycopg2.connect(
        dbname=db_url.database,
        user=db_url.username,
        password=db_url.password,
        host=db_url.host,
        port=db_url.port,
    )

    try:
        for sql_path in iter_sql_files(args.sql_files):
            print(f"Applying {sql_path} ...")
            execute_sql_file(connection, sql_path)
        print("All migrations applied successfully.")
    finally:
        connection.close()


if __name__ == "__main__":
    main()
