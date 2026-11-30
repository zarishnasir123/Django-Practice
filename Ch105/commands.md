# Useful Django commands

Run these in the folder that has `manage.py` (here `Ch105`), with the virtual environment activated.

⚠️ means the command deletes data.

## Before you start

```bash
python -m venv venv                    # make a virtual environment
venv\Scripts\activate                  # activate it (macOS/Linux: source venv/bin/activate)
pip install django                     # install Django
pip freeze > requirements.txt          # save the list of installed packages
pip install -r requirements.txt        # install everything from that list
deactivate                             # leave the virtual environment
```

## Project, app and server

```bash
django-admin startproject Ch105 .      # new project in the current folder (the dot means "here")
python manage.py startapp blog         # new app (then add 'blog' to INSTALLED_APPS)

python manage.py runserver             # start the server at http://127.0.0.1:8000/ (Ctrl+C stops it)
python manage.py runserver 8001        # use another port
python manage.py runserver --noreload  # don't restart by itself when the code changes
```

## Help and checking

```bash
python manage.py help                  # list all commands
python manage.py help migrate          # explain one command and its options
python manage.py version               # show the Django version

python manage.py check                 # look for mistakes without running the server
python manage.py check blog            # check only one app
python manage.py check --deploy        # what to fix before going live (warnings are normal while practising)

python manage.py diffsettings          # settings that differ from Django's defaults
python manage.py diffsettings --all    # every setting
```

## Models and migrations

```bash
python manage.py makemigrations                       # write migration files from model changes
python manage.py makemigrations blog                  # only for one app
python manage.py makemigrations --dry-run             # show what would be made, write nothing
python manage.py makemigrations blog --empty --name practice   # empty migration with my own name

python manage.py migrate                              # apply migrations to the database
python manage.py migrate blog                         # only for one app
python manage.py migrate --plan                       # show what would be applied
python manage.py migrate --database=blog_db           # another database (like in Ch104)
python manage.py migrate blog 0001                    # ⚠️ go back to 0001, undoing the later ones
python manage.py migrate blog zero                    # ⚠️ undo all blog migrations, its tables and data are deleted

python manage.py showmigrations                       # list migrations, [X] means applied
python manage.py showmigrations --plan                # the order they are applied in
python manage.py sqlmigrate blog 0001                 # show the SQL of one migration, without running it

python manage.py optimizemigration blog 0001          # make one migration file shorter, if possible
python manage.py squashmigrations blog 0002           # join migrations up to 0002 into one (needs a 0002)
```

## Users

```bash
python manage.py createsuperuser          # make an admin login (the password stays invisible while typing)
python manage.py changepassword zarish    # set a new password for the user "zarish"
```

## Shell

```bash
python manage.py shell                                     # Python shell with Django ready
python manage.py shell -c "print(Post.objects.count())"    # run one line and leave
python manage.py shell --no-imports                        # don't import the models automatically
```

Inside the shell the models are already imported, so this works straight away:

```python
Post.objects.create(title='My first post', desc='Hello')
Post.objects.all()
Post.objects.count()
exit()
```

## Database

```bash
python manage.py dbshell                  # the database's own shell (needs the sqlite3 program)
python manage.py inspectdb                # write model code from the tables that already exist
python manage.py inspectdb blog_post      # only for one table
python manage.py sqlflush                 # show the SQL that flush would run, without running it
python manage.py flush                    # ⚠️ delete all data (the tables stay), it asks first
python manage.py sqlsequencereset blog    # SQL to reset ID counters, for PostgreSQL (SQLite says "No sequences found")
```

Inside `dbshell`:

```sql
.tables
select * from blog_post;
.quit
```

## Backup and restore data

```bash
python manage.py dumpdata blog --indent 2 -o blog.json     # save one app's data to a file
python manage.py dumpdata blog.Post                        # print one model's data
python manage.py dumpdata --exclude contenttypes --exclude auth.permission --indent 2 -o all.json   # almost everything
python manage.py loaddata blog.json                        # load a file into the database
```

- Use `-o file.json` instead of `> file.json`, because Windows PowerShell can save `>` output in an encoding that `loaddata` can't read.
- A backup of everything includes the users and their password hashes, so don't push it to GitHub.

## Static files

```bash
python manage.py findstatic admin/css/base.css   # where is this static file found?
python manage.py collectstatic                   # copy all static files into one folder, for deployment
```

`collectstatic` needs this line in `settings.py` first:

```python
STATIC_ROOT = BASE_DIR / 'staticfiles'
```

## Testing

```bash
python manage.py test                     # run all tests
python manage.py test blog                # tests of one app
python manage.py testserver blog.json     # server with a temporary database filled from a file
```

## Cleaning up and other commands

```bash
python manage.py clearsessions                   # remove expired sessions
python manage.py remove_stale_contenttypes       # remove leftovers of deleted models
python manage.py createcachetable                # make the table for the database cache (only if CACHES uses it)
python manage.py sendtestemail someone@example.com   # test the email settings
python manage.py makemessages -l ur              # collect text for translation (here Urdu)
python manage.py compilemessages                 # compile the translated text
```

`makemessages` and `compilemessages` need the GNU gettext tools installed.
