import logging
import json
from datetime import datetime

class JsonFormatter(logging.Formatter):
    def format(self, record):
        payload={
            'level': record.levelname,
            'message':record.getMessage(),
            'time':datetime.fromtimestamp(record.created).isoformat()
        }
        if record.exc_info:
            payload['exc_info']=self.formatException(record.exc_info)
        return json.dumps(payload)

def setup_logger():
    logger=logging.getLogger('app')
    logger.setLevel(logging.INFO)

    handler=logging.StreamHandler()
    handler.setFormatter(JsonFormatter())

    logger.addHandler(handler)
    return logger

logger=setup_logger()