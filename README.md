# Django <-> Flask Hash Converter
A simple tool that converts between Django and Flask (Werkzeug) PBKDF2-SHA256 hash formats.
It takes input from stdin and prints output to stdout.

It works because these are two ways of representing the same hash data.

## Usage - as a library
```python
from hash_converter import ConverterDjangoFlask

converter = ConverterDjangoFlask(
    # werkzeug.security.generate_password_hash('test')
    'pbkdf2:sha256:260000$D3RsnoDAidWRLG3X$a6088ed46353909950cea1a3afb1a765a8704b536b620e23f0451724578a2107'
)

print('Django format:', converter.to_django())
print('Flask format:', converter.to_flask())
```

## Usage - as a command line tool
```
$ python3 hash_converter.py 
usage: hash_converter.py [-h] (--to-flask | --to-django)
hash_converter.py: error: one of the arguments --to-flask --to-django is required
```
### Example
```
cat flask_hashes.txt | python3 --to-django > django_hashes.txt
```
