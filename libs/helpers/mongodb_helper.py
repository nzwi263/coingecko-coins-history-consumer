#######################################
#
# Title: mongodb_helper.py
# Purpose: MongoDB Data API helper
# Author: Nzwisisa Chidembo
# Date Created: 01 Nov 2022
# Date Updated: 01 Nov 2022
#
#######################################
from libs.helpers.constants_helper import *

import requests
import json
import logging

from aws_xray_sdk.core import xray_recorder


@xray_recorder.capture('mongodb_helper_mongodb_insert_many')
def mongodb_insert_many(data, isFailedAsset=False):
    message = None

    print('Data received in mongodb_insert_many')
    print(f'len of data: {len(data)}')
    print(f'data type: {type(data)}')
    # print(data[:3])

    try:
        url = MONGODB_RSKYCLUSTER_PLAYGROUND_URL + 'action/insertMany'

        print('Beginning of payload formatting')

        target_collection = MONGODB_RSKYCLUSTER_COINGECKO_COINS_HISTORY_COLLECTION

        if isFailedAsset:
            target_collection = MONGODB_RSKYCLUSTER_COINGECKO_COINS_HISTORY_FAILED_COLLECTION

        payload = json.dumps({
            "dataSource": MONGODB_RSKYCLUSTER_DATA_SOURCE,
            "database": MONGODB_RSKYCLUSTER_DATABASE,
            "collection": target_collection,
            "documents": data
        })

        print('End of payload formatting')

        headers = {
            'Content-Type': 'application/json',
            'api-key': MONGODB_RSKYCLUSTER_DATA_API_KEY
        }

        resp = requests.request("POST", url, headers=headers, data=payload)
        message = resp.text
        print('Returned message from mongodb')
        print(message)
    except Exception as e:
        logging.exception('Failed to get assets details page')
        message = [
            {
                'message': str(e)
            }
        ]

    return json.loads(message)
