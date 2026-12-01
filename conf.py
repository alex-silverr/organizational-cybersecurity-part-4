from pathlib import Path
import string

BASE_DIR = Path(__file__).resolve().parent.parent
# DEFAULT_DB_HOST = "127.0.0.1"
DEFAULT_DB_HOST = "mariadb"
DEFAULT_DB_PORT = 3306
DEFAULT_DB_NAME = "testdb"

DEFAULT_MAX_ATTEMPTS = 100

PWD_GENERATOR_DOMAIN = [ch for ch in (string.ascii_lowercase + string.ascii_uppercase + string.digits)]
# PWD_GENERATOR_DOMAIN = [ch for ch in (string.ascii_lowercase + string.ascii_uppercase)]
GENERATED_PWD_LEN = 10

# ROCKYOU_PWDS_PATH = '/usr/share/wordlists/rockyou.txt'
ROCKYOU_PWDS_PATH = Path(__file__).parent / 'files/rockyou_fragment.txt'

# SIMPLE_PWDS_PATH = ''
DIGEST_DB_USER = "runwrite"
DIGEST_DB_PASSWORD = "scryptkey"