######################################
#
# Title: test_model.py
# Purpose: Test set for test_model.py
# Author: Nzwisisa Chidembo
# Date Created: 07 Sept 2021
# Date Updated: 07 Sept 2021
#
#######################################
from libs.models.model import Model

import pytest
import json


def test_model_assets_history():
    assert None != Model(
        json.dumps(
            [
                {
                    "assetName": "bitcoin",
                    "date": "01-05-2021"
                },
                {
                    "assetName": "sak3",
                    "date": "01-05-2021"
                }
            ]
        )
    ).assets_history()
