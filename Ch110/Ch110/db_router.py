# A database router that keeps everything Silk saves in its own database (silk_db).
# Django calls these four methods by itself. Returning None means "no opinion", and then Django uses 'default'.
class SilkRouter:
    # which database to READ from, for example when the /silk/ pages show the requests
    def db_for_read(self, model, **hints):
        # model._meta.app_label is the name of the app of the model, for example 'silk' or 'blog'
        if model._meta.app_label == 'silk':
            return 'silk_db'
        return None

    # which database to WRITE to, for example when Silk saves a request
    def db_for_write(self, model, **hints):
        if model._meta.app_label == 'silk':
            return 'silk_db'
        return None

    # may two objects be linked (a ForeignKey)? Silk's objects only with other Silk objects,
    # because one database can not point to a row in another one.
    def allow_relation(self, obj1, obj2, **hints):
        if obj1._meta.app_label == 'silk' or obj2._meta.app_label == 'silk':
            return obj1._meta.app_label == obj2._meta.app_label
        return None

    # may the tables of this app be created in this database (when we run migrate)?
    def allow_migrate(self, db, app_label, model_name=None, **hints):
        if app_label == 'silk':
            return db == 'silk_db'   # silk's tables only in silk_db
        if db == 'silk_db':
            return False             # and no other app's tables in silk_db
        return None
