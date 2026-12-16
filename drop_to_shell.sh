#! /bin/sh

set -eu

config_path=/usr/local/etc/whisper-frontend.ini

db_name=$(crudini --get "$config_path" main db_name)
db_username=$(crudini --get "$config_path" main db_username)
db_password=$(crudini --get "$config_path" main db_password)
db_hostname=$(crudini --get "$config_path" main db_hostname)

PGPASSWORD="$db_password" psql -U "$db_username" -h "$db_hostname" "$db_name"
