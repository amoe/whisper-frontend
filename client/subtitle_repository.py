import psycopg2
import configparser
from typing import Optional, Any, List, Tuple

CONFIGURATION_PATH = '/usr/local/etc/whisper-frontend.ini'

class SubtitleRepository:
    def __init__(self):
        self.config = configparser.ConfigParser()

        with open(CONFIGURATION_PATH) as f:
            self.config.read_file(f)

    def read(self, path: str) -> Optional[str]:
        conn_args = {
            'host': self.config.get('main', 'db_hostname'),
            'dbname': self.config.get('main', 'db_name'),
            'user': self.config.get('main', 'db_username'),
            'password': self.config.get('main', 'db_password')
        }

        conn = psycopg2.connect(**conn_args)
        cur = conn.cursor()

        cur.execute("SELECT subtitles FROM item WHERE pathname = %s", (path,))

        qry_result = cur.fetchone()

        if qry_result:
            item = qry_result[0]
        else:
            item = None


        cur.close()
        conn.close()

        return item


    def get_by_path_match(self, path_match: str) -> List[Tuple[str, str]]:
        conn_args = {
            'host': self.config.get('main', 'db_hostname'),
            'dbname': self.config.get('main', 'db_name'),
            'user': self.config.get('main', 'db_username'),
            'password': self.config.get('main', 'db_password')
        }

        conn = psycopg2.connect(**conn_args)
        cur = conn.cursor()

        cur.execute(f"SELECT pathname, subtitles FROM item WHERE pathname LIKE '%{path_match}%'")

        qry_result = cur.fetchall()

        cur.close()
        conn.close()

        return qry_result
        
    def get_by_language(self, language: str) -> List[Tuple[str, str]]:
        conn_args = {
            'host': self.config.get('main', 'db_hostname'),
            'dbname': self.config.get('main', 'db_name'),
            'user': self.config.get('main', 'db_username'),
            'password': self.config.get('main', 'db_password')
        }

        conn = psycopg2.connect(**conn_args)
        cur = conn.cursor()

        cur.execute(f"SELECT pathname, subtitles FROM item WHERE language = %s", (language,))

        qry_result = cur.fetchall()

        cur.close()
        conn.close()

        return qry_result
        
