######################################
#
# Title: mongodb_helper.py
# Purpose: Test set for test_mongodb_helper.py
# Author: Nzwisisa Chidembo
# Date Created: 06 Nov 2022
# Date Updated: 06 Nov 2022
#
#######################################
from libs.helpers.mongodb_helper import mongodb_insert_many

import pytest
import json


def test_mongodb_helper_mongodb_insert_many():
    payload = {
        "id": "abcc-token",
        "symbol": "at",
        "name": "ABCC Token",
        "localization": {
            "en": "ABCC Token",
            "de": "ABCC Token",
            "es": "ABCC Token",
            "fr": "ABCC Token",
            "it": "ABCC Token",
            "pl": "ABCC Token",
            "ro": "ABCC Token",
            "hu": "ABCC Token",
            "nl": "ABCC Token",
            "pt": "ABCC Token",
            "sv": "ABCC Token",
            "vi": "ABCC Token",
            "tr": "ABCC Token",
            "ru": "ABCC Token",
            "ja": "ABCC Token",
            "zh": "ABCC Token",
            "zh-tw": "ABCC Token",
            "ko": "ABCC Token",
            "ar": "ABCC Token",
            "th": "ABCC Token",
            "id": "ABCC Token"
        },
        "image": {
            "thumb": "https://assets.coingecko.com/coins/images/5132/thumb/abcc-token.png?1547040523",
            "small": "https://assets.coingecko.com/coins/images/5132/small/abcc-token.png?1547040523"
        }
    }

    assert 1 == len(mongodb_insert_many(
        [payload])["insertedIds"])


def test_mongodb_helper_mongodb_insert_many_isFailedAsset():
    payload = {
        "id": "abcc-token",
        "symbol": "at",
        "name": "ABCC Token",
        "localization": {
            "en": "ABCC Token",
            "de": "ABCC Token",
            "es": "ABCC Token",
            "fr": "ABCC Token",
            "it": "ABCC Token",
            "pl": "ABCC Token",
            "ro": "ABCC Token",
            "hu": "ABCC Token",
            "nl": "ABCC Token",
            "pt": "ABCC Token",
            "sv": "ABCC Token",
            "vi": "ABCC Token",
            "tr": "ABCC Token",
            "ru": "ABCC Token",
            "ja": "ABCC Token",
            "zh": "ABCC Token",
            "zh-tw": "ABCC Token",
            "ko": "ABCC Token",
            "ar": "ABCC Token",
            "th": "ABCC Token",
            "id": "ABCC Token"
        },
        "image": {
            "thumb": "https://assets.coingecko.com/coins/images/5132/thumb/abcc-token.png?1547040523",
            "small": "https://assets.coingecko.com/coins/images/5132/small/abcc-token.png?1547040523"
        }
    }

    assert 1 == len(mongodb_insert_many(
        [payload], isFailedAsset=True)["insertedIds"])
