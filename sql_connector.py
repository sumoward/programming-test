"""Create, insert into, and read from a MySQL table using PyMySQL."""

import os


class manageDB:
    """Manage demo users over an existing PyMySQL connection."""

    def __init__(self, connection):
        self.connection = connection
        with self.connection.cursor() as cursor:
            cursor.execute(
                'CREATE TABLE IF NOT EXISTS dedsert_test ('
                'id INT NOT NULL AUTO_INCREMENT PRIMARY KEY, '
                'name VARCHAR(40), age INT, job_title VARCHAR(40)'
                ') ENGINE=InnoDB'
            )

    def __str__(self):
        with self.connection.cursor() as cursor:
            cursor.execute('SELECT id, name, age, job_title FROM dedsert_test ORDER BY id')
            return str(list(cursor.fetchall()))

    def add_user(self, name, age, job):
        """Insert one row and commit the transaction."""
        with self.connection.cursor() as cursor:
            cursor.execute(
                'INSERT INTO dedsert_test (name, age, job_title) VALUES (%s, %s, %s)',
                (name, age, job),
            )
        self.connection.commit()

    def db_close(self):
        """Close the connection without deleting any data."""
        self.connection.close()


def main():
    import pymysql

    with pymysql.connect(
        host=os.environ.get('MYSQL_HOST', '127.0.0.1'),
        port=int(os.environ.get('MYSQL_PORT', '3306')),
        user=os.environ['MYSQL_USER'],
        password=os.environ['MYSQL_PASSWORD'],
        database=os.environ['MYSQL_DATABASE'],
        connect_timeout=5,
    ) as connection:
        database = manageDB(connection)
        database.add_user('Example User', 34, 'Developer')
        print(database)


if __name__ == "__main__":
    main()
