import sqlite3

# Имя ДБ
DB_NAME = 'sql.db'


def init_db() -> None:
    con = sqlite3.connect(DB_NAME)
    cur = con.cursor()
    cur.execute('''
                CREATE TABLE IF NOT EXISTS tasks
                (
                    id          INTEGER PRIMARY KEY AUTOINCREMENT,
                    title       TEXT NOT NULL,
                    description TEXT,
                    deadline    TEXT
                )
                ''')
    con.commit()
    con.close()


def add_record(title: str, description: str = "<Без описания>", deadline: str = "<Не указано>"):
    con = sqlite3.connect(DB_NAME)
    cur = con.cursor()
    cur.execute('''
                INSERT INTO tasks (title, description, deadline)
                VALUES (?, ?, ?)
                ''', (title, description, deadline))
    con.commit()
    record_id = cur.lastrowid
    con.close()
    return record_id


def delete_record(record_id):
    con = sqlite3.connect(DB_NAME)
    cur = con.cursor()
    cur.execute('DELETE FROM tasks WHERE id = ?', (record_id,))
    con.commit()
    con.close()


def get_all_records() -> list:
    con = sqlite3.connect(DB_NAME)
    con.row_factory = sqlite3.Row
    cur = con.cursor()
    cur.execute('SELECT * FROM tasks')
    rows = cur.fetchall()
    con.close()
    if rows:
        return rows
    else:
        return ["Список пуст!"]


def get_record_info(record_id: int = None):
    con = sqlite3.connect(DB_NAME)
    con.row_factory = sqlite3.Row
    cur = con.cursor()

    cur.execute('SELECT title, description, deadline FROM tasks WHERE id = ?', (record_id,))
    row = cur.fetchone()
    con.close()
    if row:
        return {
            "title": row["title"],
            "description": row["description"],
            "deadline": row["deadline"]
        }
    else:
        return "Запись не найдена!"


if __name__ == '__main__':
    init_db()
