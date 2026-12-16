from xmlrpc.client import ServerProxy
import configparser
import psycopg2
import sys
import argparse
import pdb
import random
import re

"""
Send jobs for everything not yet analysed in a given directory.

Provide a filename containing a list of paths (in a server-compatible format)
on the command line.

Also provide a language code e.g. 'en', 'fr'.
"""

CONFIGURATION_PATH = '/usr/local/etc/whisper-frontend.ini'

def get_language_code(args, path_file: str) -> str:
    if args.language:
        return args.language
    else:
        # Try to infer the language from the file name.
        g = re.fullmatch(r'([^\.]*)\.([a-z][a-z])\.lst', path_file)

        if not g:
            raise Exception('Unable to detect language.')
        else:
            return g.group(2)


def fetch_transcribed(config):
    conn_args = {
        'host': config.get('main', 'db_hostname'),
        'dbname': config.get('main', 'db_name'),
        'user': config.get('main', 'db_username'),
        'password': config.get('main', 'db_password')
    }

    conn = psycopg2.connect(**conn_args)
    cur = conn.cursor()

    cur.execute("SELECT pathname FROM item",)

    result = [x[0] for x in cur.fetchall()]
    cur.close()
    conn.close()

    return result

parser = argparse.ArgumentParser()
parser.add_argument("-n", '--dry-run', action='store_true')
parser.add_argument("-v", '--verbose', action='store_true')
parser.add_argument('-s', '--shuffle', action='store_true')
parser.add_argument('-l', '--language', action='store', help='specify language')
parser.add_argument('path', type=str)
args = parser.parse_args()

config = configparser.ConfigParser()
    
with open(CONFIGURATION_PATH) as f:
    config.read_file(f)

transcribed = set(fetch_transcribed(config))

path_file = args.path

language_code = get_language_code(args, path_file)

with open(path_file) as f:
    lines = set([l.rstrip() for l in f.readlines()])


diff = lines.difference(transcribed)

print(len(transcribed))
print(len(lines))
print("I will submit", len(diff), "files to the job server.")

total_completed = len(diff) / len(lines)
pct = int(total_completed * 100.0)

print("Amount left to do: ", f'{pct}%')

if args.verbose:
    for x in diff:
        print(x)


if args.dry_run:
    print("Stopping as dry run was requested.")
else:
    with ServerProxy('http://elang:49152/') as proxy:
        file_list = list(diff)
        if args.shuffle:
            random.shuffle(file_list)
        
        for path in file_list:
            proxy.start_job(path, language_code)
