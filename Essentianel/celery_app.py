import os, sys
import logging
from celery import Celery

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("myTemplate.celery_app")

# Configurar el entorno de Django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "myTemplate.settings")

# Añadir el directorio Apps al sys.path para que Celery pueda encontrar las aplicaciones
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(__file__)), "Apps"))

try:
    # Intentamos importar Django y configurarlo
    import django
    from django.conf import settings
    
    # Configurar el entorno Django
    django.setup()

    app = Celery("myTemplate")

    # Cargar la configuración de Celery desde Django settings
    app.config_from_object(settings, namespace="CELERY")

    # Función segura de autodiscovery de tareas
    def safe_autodiscover():
        failed_apps = []
        
        # Recorremos INSTALLED_APPS para descubrir tareas
        for app_name in settings.INSTALLED_APPS:
            try:
                # Intentamos importar el módulo
                __import__(app_name)
                app.autodiscover_tasks([app_name])
                logger.info(f"✔ Aplicación '{app_name}' cargada y tareas descubiertas correctamente.")
            except ModuleNotFoundError:
                logger.warning(f"⚠ No se pudo cargar '{app_name}': Módulo no encontrado.")
                failed_apps.append(app_name)
            except Exception as e:
                logger.exception(f"❌ Error inesperado al cargar '{app_name}': {e}")
                failed_apps.append(app_name)

        if failed_apps:
            logger.warning(f"🚨 Las siguientes apps no se pudieron cargar: {', '.join(failed_apps)}")
        else:
            logger.info("🎯 Todas las aplicaciones se han cargado correctamente.")

    # Llamada a la función para autodiscovery
    safe_autodiscover()

    logger.info("🚀 Celery está listo y ejecutándose.")

except ModuleNotFoundError as e:
    # Error si no se encuentra el módulo principal
    logger.critical(f"🔥 Error crítico: No se pudo importar un módulo necesario: {e}")
    logger.warning("⚠ Asegúrate de que todas las aplicaciones están correctamente instaladas.")
    sys.exit(1)  # Salir con código 1 para indicar error fatal

except Exception as e:
    # Error inesperado
    logger.critical(f"💥 Error inesperado al configurar Celery: {e}")
    logger.exception("Excepción completa registrada.")
    sys.exit(1)  # Salir con código 1 para error crítico
