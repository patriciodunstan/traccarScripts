#!/usr/bin/env python3
"""
Script para generar resumen diario de Traccar
Reemplaza: /usr/bin/mysql -u traccar_user -p'~Ubm~5KgZvk7ml0k' Sanite_Traccar -e "CALL generar_app_resumen_ultrafast(CURDATE()-INTERVAL 1 DAY, CURDATE());"
Ejecutar: 13:00 UTC y 20:00 UTC
"""

import mysql.connector
import logging
from datetime import datetime, timedelta
import sys

# Configuración
LOG_FILE = '/var/log/traccar_cron.log'
DB_CONFIG = {
    'host': 'localhost',
    'user': 'traccar_user',
    'password': '~Ubm~5KgZvk7ml0k',
    'database': 'Sanite_Traccar'
}

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

def ejecutar_resumen():
    """Ejecuta el stored procedure generar_app_resumen_ultrafast"""
    try:
        # Conectar a MySQL
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()
        
        # Calcular fechas: ayer y hoy
        fecha_fin = datetime.now().date()
        fecha_inicio = fecha_fin - timedelta(days=1)
        
        logger.info(f"Ejecutando: generar_app_resumen_ultrafast('{fecha_inicio}', '{fecha_fin}')")
        
        # Ejecutar stored procedure
        cursor.callproc('generar_app_resumen_ultrafast', [fecha_inicio, fecha_fin])
        
        # Commit y cerrar
        conn.commit()
        cursor.close()
        conn.close()
        
        logger.info("✅ Stored procedure ejecutado exitosamente")
        return True
        
    except mysql.connector.Error as err:
        logger.error(f"❌ Error MySQL: {err}")
        return False
    except Exception as e:
        logger.error(f"❌ Error inesperado: {e}")
        return False

if __name__ == "__main__":
    logger.info("="*60)
    logger.info("Iniciando generación de resumen diario Traccar")
    logger.info("="*60)
    
    success = ejecutar_resumen()
    sys.exit(0 if success else 1)