import os
import unittest
from unittest.mock import MagicMock, patch

from sql_connector import main, manageDB


class SqlConnectorTestCase(unittest.TestCase):
    def setUp(self):
        self.connection = MagicMock()
        self.cursor_context = self.connection.cursor.return_value
        self.cursor = self.cursor_context.__enter__.return_value
        self.database = manageDB(self.connection)

    def test_creates_table_if_needed(self):
        self.assertTrue(self.cursor.execute.call_args.args[0].startswith(
            'CREATE TABLE IF NOT EXISTS dedsert_test'
        ))
        self.cursor_context.__exit__.assert_called_once_with(None, None, None)

    def test_insert_binds_values_and_commits(self):
        self.cursor.execute.reset_mock()
        self.database.add_user("O'Connor", 34, 'Developer')
        self.cursor.execute.assert_called_once_with(
            'INSERT INTO dedsert_test (name, age, job_title) VALUES (%s, %s, %s)',
            ("O'Connor", 34, 'Developer'),
        )
        self.connection.commit.assert_called_once_with()

    def test_reads_rows_in_id_order(self):
        self.cursor.fetchall.return_value = ((1, 'Mary', 34, 'Developer'),)
        self.assertEqual("[(1, 'Mary', 34, 'Developer')]", str(self.database))
        self.cursor.execute.assert_called_with(
            'SELECT id, name, age, job_title FROM dedsert_test ORDER BY id'
        )

    def test_close_issues_no_sql(self):
        self.connection.reset_mock()
        self.database.db_close()
        self.connection.close.assert_called_once_with()
        self.connection.cursor.assert_not_called()
        self.connection.commit.assert_not_called()

    def test_demo_uses_environment_and_manages_connection(self):
        driver = MagicMock()
        config = {
            'MYSQL_HOST': 'localhost',
            'MYSQL_PORT': '3307',
            'MYSQL_USER': 'demo_user',
            'MYSQL_PASSWORD': 'test-only-placeholder',
            'MYSQL_DATABASE': 'demo_schema',
        }
        with patch.dict('sys.modules', {'pymysql': driver}), patch.dict(
            os.environ, config, clear=True
        ), patch('builtins.print'):
            main()
        driver.connect.assert_called_once_with(
            host=config['MYSQL_HOST'],
            port=3307,
            user=config['MYSQL_USER'],
            password=config['MYSQL_PASSWORD'],
            database=config['MYSQL_DATABASE'],
            connect_timeout=5,
        )
        driver.connect.return_value.__exit__.assert_called_once_with(None, None, None)


if __name__ == "__main__":
    unittest.main()
