class AnalyticsRouter:
    """Route models in 'analytics' app to the 'analytics' database."""
    route_app_labels = {"analytics"}

    def db_for_read(self, model, **hints):
        if model._meta.app_label in self.route_app_labels:
            # Use default DB (SQLite) for now - can switch to 'analytics' when SQL Server is ready
            return "default"
        return None

    def db_for_write(self, model, **hints):
        if model._meta.app_label in self.route_app_labels:
            return "default"
        return None

    def allow_relation(self, obj1, obj2, **hints):
        if (
            obj1._meta.app_label in self.route_app_labels or
            obj2._meta.app_label in self.route_app_labels
        ):
            return True
        return None

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        """Do not create or migrate analytics tables from Django."""
        if app_label in self.route_app_labels:
            # Allow migration to default DB (SQLite) for now
            return db == 'default'
        return None
