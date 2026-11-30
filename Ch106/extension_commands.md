# django-extensions commands

`django-extensions` is a package that adds extra `manage.py` commands. Run them in the folder that has `manage.py` (here `Ch106`), with the virtual environment activated.

```bash
pip install django-extensions          # install it
python manage.py help                  # its commands are listed under [django_extensions]
```

In `settings.py` it is written with an underscore:

```python
INSTALLED_APPS = [
    ...
    'django_extensions',
]
```

⚠️ means the command deletes or changes data.

## Looking at the project

```bash
python manage.py show_urls                        # every URL with its view and its name
python manage.py show_urls --format aligned       # the same in neat columns
python manage.py show_urls --format table         # as a table with headings
python manage.py show_urls -u                     # in the order of urls.py, not sorted

python manage.py list_model_info                          # fields and methods of every model
python manage.py list_model_info --model blog.Post        # only one model
python manage.py list_model_info --model blog.Post --field-class --db-type   # also the field type and the column type
python manage.py list_model_info --model blog.Post --signature               # also the arguments of each method

python manage.py print_settings DEBUG TIME_ZONE           # show some settings
python manage.py print_settings DATABASES --format pprint # one setting, written neatly

python manage.py show_permissions blog.post               # permissions of one model (add, change, delete, view)
python manage.py show_permissions --app-label blog        # permissions of one app
python manage.py show_template_tags                       # every template tag and filter you can {% load %}
python manage.py find_template blog/home.html             # can Django find this template?
python manage.py validate_templates                       # look for mistakes in all templates
python manage.py validate_templates -v 2                  # also print each template it checks

python manage.py notes                    # list the TODO, FIXME, BUG, HACK, NOTE comments in the code
python manage.py notes --tag TODO         # only the TODO comments
```

For example, a comment like `# TODO: add an author field` in `models.py` shows up in `notes`.

## A better shell and server

```bash
python manage.py shell_plus                       # shell with every model and common tools (Q, F, Count, timezone...) imported
python manage.py shell_plus --print-sql           # also print the SQL of every query
python manage.py shell_plus --quiet-load          # don't print the list of imports
python manage.py shell_plus -c "print(Post.objects.count())"   # run one line and leave
```

```bash
pip install Werkzeug                              # needed for runserver_plus
python manage.py runserver_plus                   # runserver with an error page where you can type Python
python manage.py runserver_plus --print-sql       # also print the SQL of each request

python manage.py runprofileserver --prof-path profiles   # server that saves how long each page took (make the profiles folder first)
```

- When a page crashes under `runserver_plus`, the error page lets you run Python in the browser. It asks for the PIN printed in the terminal. Use it only on your own computer.
- `runprofileserver` saves to `/tmp` by default, which doesn't exist on Windows, so give it `--prof-path`.

## Writing code for you

These print code. You copy what you need into your own file.

```bash
python manage.py admin_generator blog       # print an admin.py for the app (list_display, list_filter...)
python manage.py describe_form blog.Post    # print a form class with the model's fields
```

These create files in the app:

```bash
python manage.py create_command blog --name hello      # blog/management/commands/hello.py
python manage.py create_command blog --name hello --dry-run   # only show what it would make
python manage.py create_template_tags blog             # blog/templatetags/blog_tags.py
python manage.py create_jobs blog                      # blog/jobs/ with hourly, daily, weekly, monthly, yearly folders
```

- After `create_command`, the new command is `python manage.py hello abc`. It only has an empty `handle()` that raises `NotImplementedError`, so you write what it does. It also asks for one value (`sample`), which you can remove.
- In `blog_tags.py` you write your own filters and tags, then use `{% load blog_tags %}` in a template.

## Jobs and scripts

```bash
python manage.py runjob --list           # list all jobs
python manage.py runjob blog sample      # run one job (blog/jobs/sample.py)
python manage.py runjobs daily           # run all jobs in the daily folders
python manage.py runjobs --list          # list the jobs that have a time (hourly, daily...)

python manage.py runscript count_posts                          # run scripts/count_posts.py
python manage.py runscript count_posts --script-args one two    # send values to the script
```

`runjobs daily` doesn't run by itself every day. Something else has to start it (a scheduled task).

`runscript` looks in a `scripts` folder next to `manage.py`. It needs an empty `__init__.py`, and the script needs a `run()` function:

```python
# scripts/count_posts.py
from blog.models import Post

def run(*args):
    print('Posts:', Post.objects.count(), 'args:', args)
```

## Passwords and keys

```bash
python manage.py generate_password                     # a random password
python manage.py generate_password --length 16 --complex   # longer, with symbols
python manage.py generate_secret_key                   # a new SECRET_KEY for settings.py
```

## Database

```bash
python manage.py sqldiff blog         # compare the models with the tables in the database
python manage.py sqldiff -a -t        # all apps, written as text instead of SQL
python manage.py sqldsn               # where the database is (for SQLite, the path of the file)
python manage.py sqlcreate            # SQL to create the database and its user (PostgreSQL or MySQL)

python manage.py managestate dump     # save which migrations are applied, to managestate.json
python manage.py managestate load     # go back to the migrations saved in that file
python manage.py update_permissions   # create missing permissions again
python manage.py update_permissions --apps blog
```

`sqldiff` on SQLite shows small differences that aren't real (like `varchar` and `varchar(200)`).

## Backup data as a Python script

```bash
python manage.py dumpscript blog > scripts/restore_blog.py   # write the data as Python code
pip install python-dateutil                                   # the script needs it
python manage.py runscript restore_blog                       # put the data back
```

The script adds the posts again. If the posts are still there, you'll have them twice.

```bash
python manage.py dumpdata blog --indent 2 -o blog.json
python manage.py syncdata blog.json      # ⚠️ make the table exactly like the file
```

`syncdata` adds what is missing and **deletes** the rows that aren't in the file. In my test it deleted 1 extra post.

## Commands that delete things

```bash
python manage.py reset_db                     # ⚠️ delete the whole database (for SQLite the file is deleted), then run migrate
python manage.py delete_squashed_migrations blog   # ⚠️ after squashmigrations and migrate: delete the old migration files
python manage.py merge_model_instances        # ⚠️ join duplicate rows into one (it asks questions)
python manage.py clean_pyc                    # delete the .pyc files
python manage.py clear_cache                  # empty the cache
python manage.py clear_cache --all            # empty all caches
python manage.py compile_pyc                  # make .pyc files
```

`reset_db` and `delete_squashed_migrations` ask before they start. With `--noinput` they don't ask.

## Users and sessions

```bash
python manage.py export_emails                     # every user's name and email
python manage.py export_emails --format emails     # only the emails, with commas
python manage.py print_user_for_session <key>      # which user a session belongs to

python manage.py set_fake_emails       # ⚠️ every email becomes username@example.com
python manage.py set_fake_passwords    # ⚠️ every password becomes "password"
```

- The session key is the `sessionid` cookie in the browser, or the `session_key` column of `django_session`.
- `set_fake_emails` and `set_fake_passwords` only work while `DEBUG = True`. They are for a copy of real data, so nobody gets an email by mistake. Your admin password changes too.

## Model diagrams

```bash
python manage.py graph_models blog --dot -o blog.dot    # the models and their links, as a .dot file
python manage.py graph_models blog --json               # the same as JSON
python manage.py graph_models -a -o models.png          # a picture of all apps
```

A picture (`.png`) needs `pip install pydotplus` and the Graphviz program. Without them only `--dot` and `--json` work.

## Commands that need something else

| Command | What it does | What it needs |
|---|---|---|
| `unreferenced_files` | files in `MEDIA_ROOT` that no row uses | `MEDIA_ROOT` in settings |
| `set_default_site` | name and domain of the site | `django.contrib.sites` in `INSTALLED_APPS` |
| `mail_debug` | a fake mail server that prints emails | `pip install aiosmtpd` |
| `sync_s3` | upload media and static files to Amazon S3 | `pip install boto` and an S3 account |
| `reset_schema` | empty the database schema | PostgreSQL |
| `drop_test_database` | delete the test database | PostgreSQL or MySQL (on SQLite it crashed in my test) |
| `raise_test_exception` | raise an error on purpose | an error reporting tool like Sentry, to test it |
| `list_signals` | list every signal and its receiver | with version 4.1 and Django 6.1 it crashed in my test once a signal existed |
