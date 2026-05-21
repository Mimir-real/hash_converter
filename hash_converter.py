import sys
import argparse
from base64 import b64encode, b64decode


class ConverterDjangoFlask:
    salt = ''
    digest = ''
    iterations = ''
    _flask_sig = 'pbkdf2:sha256:'
    _django_sig = 'pbkdf2_sha256$'

    def __init__(self, hash_string: str):
        if hash_string.startswith(self._flask_sig):  # Flask format
            flask = True
        elif hash_string.startswith(self._django_sig):  # Django format
            flask = False
        else:
            raise NotImplementedError('Invalid hash format')
        try:
            sig_with_iter, salt, digest = hash_string.rsplit('$', 2)
            separator = '$' if '$' in sig_with_iter else ':'
            parts = sig_with_iter.rsplit(separator, 1)
            if len(parts) < 2:
                raise ValueError('Malformed hash')
            self.iterations = parts[1]
            self.salt = salt.encode()
            if flask:
                self.digest = bytes.fromhex(digest)
            else:  # Django
                self.digest = b64decode(digest)
        except ValueError:
            raise ValueError('Invalid hash format or separator')

    def to_django(self) -> str:
        return '$'.join((self._django_sig + self.iterations, self.salt.decode(), b64encode(self.digest).decode()))

    def to_flask(self) -> str:
        return '$'.join((self._flask_sig + self.iterations, self.salt.decode(), self.digest.hex()))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(
        description='A simple tool that converts between Django and Flask (Werkzeug) PBKDF2-SHA256 hash formats')
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--to-flask', action='store_true')
    group.add_argument('--to-django', action='store_true')
    args = parser.parse_args()
    for line in sys.stdin:
        converter = ConverterDjangoFlask(line.strip())
        if args.to_flask:
            print(converter.to_flask())
        else:
            print(converter.to_django())
