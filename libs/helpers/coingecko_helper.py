######################################
#
# Title: coingecko_helper.py
# Purpose: CoinGecko API wrapper helper
# Author: Nzwisisa Chidembo
# Date Created: 19 Sept 2021
# Date Updated: 19 Sept 2021
#
#######################################
from libs.helpers.constants_helper import *

import requests
import json
import logging

from aws_xray_sdk.core import xray_recorder

logger = logging.getLogger()
logger.setLevel(LOG_LEVEL)


@xray_recorder.capture('coingecko_helper_get_assets_history')
def get_assets_history(data):
    message = None

    try:
        logger.debug('Starting - get_assets_history')
        logger.debug(data)
        url = COIN_GECKO_COINS_HISTORY_BASE_URL + \
            data['assetName'] + '/history?date=' + data['date'] + \
            '&x_cg_pro_api_key=' + COIN_GECKO_API_KEY

        headers = {
            'accept': 'application/json'
        }

        resp = requests.request("GET", url, headers=headers)
        message = resp.text
    except Exception as e:
        logger.exception('Failed to get assets history page')
        logger.exception(e)
        message = [
            {
                'message': str(e)
            }
        ]

    return json.loads(message)
