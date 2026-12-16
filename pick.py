import psycopg2
import configparser
import sys
import argparse

CONFIGURATION_PATH = '/usr/local/etc/whisper-frontend.ini'


parser = argparse.ArgumentParser()
parser.add_argument('pattern', type=str)
args = parser.parse_args()


def get_filename(config, pattern):
    conn_args = {
        'host': config.get('main', 'db_hostname'),
        'dbname': config.get('main', 'db_name'),
        'user': config.get('main', 'db_username'),
        'password': config.get('main', 'db_password')
    }

    conn = psycopg2.connect(**conn_args)
    cur = conn.cursor()

    
    cur.execute(
        f"SELECT pathname FROM item WHERE pathname ILIKE '%{pattern}%' ORDER BY RANDOM()  LIMIT 5"
    )

    qry_result = cur.fetchone()

    if qry_result:
        item = qry_result[0]
    else:
        item = None
        

    cur.close()
    conn.close()

    return item


config = configparser.ConfigParser()
    
with open(CONFIGURATION_PATH) as f:
    config.read_file(f)

filename = get_filename(config, args.pattern)
if filename is None:
    raise Exception(f'subs not found for item: {requested!r}')
    
    
print(filename)
