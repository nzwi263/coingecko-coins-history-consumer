######################################
#
# Title: test_handler.py
# Purpose: Test set for handler.py
# Author: Nzwisisa Chidembo
# Date Created: 19 Sept 2021
# Date Updated: 19 Sept 2021
#
#######################################

import pytest

from libs.helpers.coingecko_helper import get_assets_history


def test_coingecko_helper_get_assets_history():
    assert 'bitcoin' == get_assets_history(
        {
            'assetName': 'bitcoin',
            'date': '01-09-2021'
        }
    )['id']


def test_coingecko_helper_get_assets_history_fail():
    assert True == isinstance(get_assets_history(
        {
            'assetName': 'sak3',
            'date': '01-05-2021'
        }
    )['market_data']['market_cap']['usd'], float)
