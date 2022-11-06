######################################
#
# Title: constants_helper.py
# Purpose: Project wide constants
# Author: Nzwisisa Chidembo
# Date Created: 19 Sept 2021
# Date Updated: 01 Nov 2022
#
#######################################
import os
import logging

# coingecko_helper.py
COIN_GECKO_COINS_HISTORY_BASE_URL = 'https://pro-api.coingecko.com/api/v3/coins/'
COIN_GECKO_API_KEY = os.getenv('COIN_GECKO_API_KEY', 'not_provided')

# mongodb_helper.py
MONGODB_RSKYCLUSTER_REGION = os.getenv(
    'MONGODB_RSKYCLUSTER_REGION', 'not_provided')
MONGODB_RSKYCLUSTER_DATA_API_APP_ID = os.getenv(
    'MONGODB_RSKYCLUSTER_DATA_API_APP_ID', 'not_provided')
MONGODB_RSKYCLUSTER_DATA_API_KEY = os.getenv(
    'MONGODB_RSKYCLUSTER_DATA_API_KEY', 'not_provided')
MONGODB_RSKYCLUSTER_PLAYGROUND_URL = f'https://{MONGODB_RSKYCLUSTER_REGION}.aws.data.mongodb-api.com/app/{MONGODB_RSKYCLUSTER_DATA_API_APP_ID}/endpoint/data/v1/'
MONGODB_RSKYCLUSTER_DATA_SOURCE = os.getenv(
    'MONGODB_RSKYCLUSTER_DATA_SOURCE', 'not_provided')
MONGODB_RSKYCLUSTER_DATABASE = os.getenv(
    'MONGODB_RSKYCLUSTER_DATABASE', 'not_provided')
MONGODB_RSKYCLUSTER_COINGECKO_COINS_HISTORY_COLLECTION = os.getenv(
    'MONGODB_RSKYCLUSTER_COINGECKO_COINS_HISTORY_COLLECTION', 'not_provided')
MONGODB_RSKYCLUSTER_COINGECKO_COINS_HISTORY_FAILED_COLLECTION = os.getenv(
    'MONGODB_RSKYCLUSTER_COINGECKO_COINS_HISTORY_FAILED_COLLECTION', 'not_provided')

# model.py
LOG_LEVEL = logging.DEBUG
TARGET_S3_BUCKET = os.getenv('TARGET_S3_BUCKET', 'not_provided')
TARGET_S3_BUCKET_COINS_HISTORY_PATH = os.getenv(
    'TARGET_S3_BUCKET_COINS_HISTORY_PATH', 'not_provided')
