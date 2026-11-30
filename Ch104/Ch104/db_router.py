# A database router tells Django which database to use, so we don't have to write .using('blog_db') everywhere.
# Django calls these four methods by itself. Returning None means "no opinion", and then Django uses 'default'.
class AppRouter:
    # app name : database name (from DATABASES in settings.py)
    # every app that is not here (admin, auth, sessions...) stays in 'default'
    app_databases = {
        'blog': 'blog_db',
        'product': 'product_db',
    }

    # which database to READ from, for example Post.objects.all()
    def db_for_read(self, model, **hints):
        # model._meta.app_label is the name of the app of the model: 'blog' or 'product'
        return self.app_databases.get(model._meta.app_label)

    # which database to WRITE to, for example save(), create(), delete()
    def db_for_write(self, model, **hints):
        return self.app_databases.get(model._meta.app_label)

    # may two objects be linked (a ForeignKey)? Only if both live in the same database,
    # because one database can not point to a row in another one.
    def allow_relation(self, obj1, obj2, **hints):
        db1 = self.app_databases.get(obj1._meta.app_label, 'default')
        db2 = self.app_databases.get(obj2._meta.app_label, 'default')
        return db1 == db2

    # may the tables of this app be created in this database (when we run migrate)?
    def allow_migrate(self, db, app_label, model_name=None, **hints):
        if app_label in self.app_databases:
            return db == self.app_databases[app_label]   # blog tables only in blog_db, product tables only in product_db
        return db == 'default'                           # all the other apps only in default
