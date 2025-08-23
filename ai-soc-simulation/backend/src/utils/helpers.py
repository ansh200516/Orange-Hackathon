def format_timestamp(timestamp):
    from datetime import datetime
    return datetime.fromtimestamp(timestamp).strftime('%Y-%m-%d %H:%M:%S')

def log_message(message, level='INFO'):
    import logging
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
    logger = logging.getLogger()
    if level == 'ERROR':
        logger.error(message)
    else:
        logger.info(message)

def normalize_data(data):
    return {key: float(value) if isinstance(value, (int, float)) else value for key, value in data.items()}