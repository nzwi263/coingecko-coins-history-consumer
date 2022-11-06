######################################
#
# Title: model.py
# Purpose: Main model for the project
# Author: Nzwisisa Chidembo
# Date Created: 19 Sept 2021
# Date Updated: 19 Sept 2021
#
#######################################
from libs.helpers.constants_helper import *
from libs.helpers.coingecko_helper import get_assets_history
from libs.helpers.mongodb_helper import mongodb_insert_many

import logging
import json
from datetime import datetime

import boto3
from aws_xray_sdk.core import xray_recorder

logger = logging.getLogger()
logger.setLevel(LOG_LEVEL)


class Model:

    def __init__(self, request):
        self.request = json.loads(request)

    @xray_recorder.capture('model_assets_history')
    def assets_history(self):
        marketCap = None
        s3 = boto3.resource('s3')

        for assetDetails in self.request:
            assetHistory = get_assets_history(assetDetails)

            # add timestampe to record
            date_time_str = f"{assetDetails['date']} 03:00:00"
            date_time_obj = datetime.strptime(
                date_time_str, '%d-%m-%Y %H:%M:%S')
            formatted_date_time = date_time_obj.replace(
                microsecond=0).isoformat()
            assetHistory['timestamp'] = formatted_date_time

            try:
                # write file to s3 successful
                # validate if market cap exists
                marketCap = assetHistory['market_data']['market_cap']['usd']

                # add record to mongodb and validate response
                mongodb_insert_many([assetHistory])["insertedIds"]

                s3.Object(TARGET_S3_BUCKET,
                          f'{TARGET_S3_BUCKET_COINS_HISTORY_PATH}{assetDetails["date"]}/successful/{assetDetails["assetName"]}.json').put(Body=json.dumps(assetHistory))
            except Exception as e:
                # write file to s3 failed
                logger.exception(e)

                # add record to mongodb and validate response
                mongodb_insert_many([assetHistory], isFailedAsset=True)[
                    "insertedIds"]

                s3.Object(TARGET_S3_BUCKET,
                          f'{TARGET_S3_BUCKET_COINS_HISTORY_PATH}{assetDetails["date"]}/failed/{assetDetails["assetName"]}.json').put(Body=json.dumps(assetHistory))

        return marketCap
