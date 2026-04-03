# db_router.py

class SmartDBRouter:
    """
    Router general y reutilizable para proyectos Django con múltiples bases de datos.
    - Soporta asignación de bases por app_label
    - Soporta decisiones condicionales usando 'hints'
    - Fallback automático a 'default'
    """

    def __init__(self):
        # Mapa central de apps a bases de datos
        self.app_db_map = {
            # PREREQ_APPS (Django core)
            'admin': 'default',
            'auth': 'default',
            'contenttypes': 'default',
            'sessions': 'default',
            'messages': 'default',
            'staticfiles': 'default',

            # PROJECT_APPS
            

            # THIRD_PARTY_APPS
            'jet': 'default',
            'users': 'default',
            'rest_framework': 'default',      # no suele tener modelos, pero no estorba
            'corsheaders': 'default',         # idem
            'authtoken': 'default',           # app_label de rest_framework.authtoken
        }


        # Reglas condicionales por modelo si lo deseas
        self.model_db_map = {
            # 'ModelName': 'database_name',
            # 'BigEvent': 'default',
        }

        # Para uso condicional con hints (ej: critical=True)
        self.conditional_hint_key = 'critical'
        self.conditional_hint_db = 'default'

    def _get_db_for_app(self, app_label):
        return self.app_db_map.get(app_label, 'default')

    def _get_db_for_model(self, model_name):
        return self.model_db_map.get(model_name)

    def db_for_read(self, model, **hints):
        return (
            self._get_db_for_model(model.__name__) or
            self._get_db_for_app(model._meta.app_label)
        )

    def db_for_write(self, model, **hints):
        # Si es crítico (hint), redirigir a otra base (como fallback seguro)
        if hints.get(self.conditional_hint_key):
            return self.conditional_hint_db

        return (
            self._get_db_for_model(model.__name__) or
            self._get_db_for_app(model._meta.app_label)
        )

    def allow_relation(self, obj1, obj2, **hints):
        db1 = self.db_for_read(obj1.__class__)
        db2 = self.db_for_read(obj2.__class__)
        return db1 == db2

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        if model_name and model_name in self.model_db_map:
            return db == self.model_db_map[model_name]
        return db == self.app_db_map.get(app_label, 'default')
