######################################
#
# Title: handler.py
# Purpose: Entry file to function
# Author: Nzwisisa Chidembo
# Date Created: 18 Sept 2021
# Date Updated: 18 Sept 2021
#
#######################################
from libs.helpers.constants_helper import *
from libs.models.model import Model

import logging
import json

from aws_xray_sdk.core import xray_recorder

logger = logging.getLogger()
logger.setLevel(LOG_LEVEL)


@xray_recorder.capture('handler_init_consumer')
def init_consumer(event, context):
    try:
        for record in event['Records']:
            logger.info(f'Message body: {json.loads(record["body"])}')
            result = Model(record["body"]).assets_history()
    except Exception as e:
        logger.exception('Message processing failed!')
        raise Exception(e)

    return 'Hello World!'
