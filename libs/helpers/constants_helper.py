######################################
#
# Title: constants_helper.py
# Purpose: Project wide constants
# Author: Nzwisisa Chidembo
# Date Created: 19 Sept 2021
# Date Updated: 19 Sept 2021
#
#######################################
import os
import logging

# coingecko_helper.py
COIN_GECKO_COINS_HISTORY_BASE_URL = 'https://api.coingecko.com/api/v3/coins/'

# model.py
LOG_LEVEL = logging.DEBUG
TARGET_S3_BUCKET = os.getenv('TARGET_S3_BUCKET', 'not_provided')
TARGET_S3_BUCKET_ASSETS_HISTORY_PATH = os.getenv(
    'TARGET_S3_BUCKET_ASSETS_HISTORY_PATH', 'not_provided')
