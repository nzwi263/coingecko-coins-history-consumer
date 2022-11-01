######################################
#
# Title: test_handler.py
# Purpose: Test set for handler.py
# Author: Nzwisisa Chidembo
# Date Created: 18 Sept 2021
# Date Updated: 18 Sept 2021
#
#######################################

import pytest
import json

from handler import init_consumer


def test_handler_init_consumer():
    assert 'Hello World!' == init_consumer(
        {
           "Records": [
               {
                   "messageId": "059f36b4-87a3-44ab-83d2-661975830a7d",
                   "receiptHandle": "AQEBwJnKyrHigUMZj6rYigCgxlaS3SLy0a...",
                   "body": json.dumps(
                       [
                           {
                               "assetName": "bitcoin",
                               "date": "31-10-2022"
                           },
                           {
                               "assetName": "sak3",
                               "date": "31-10-2022"
                           }
                       ]
                   ),
                   "attributes": {
                       "ApproximateReceiveCount": "1",
                       "SentTimestamp": "1545082649183",
                       "SenderId": "AIDAIENQZJOLO23YVJ4VO",
                       "ApproximateFirstReceiveTimestamp": "1545082649185"
                   },
                   "messageAttributes": {},
                   "md5OfBody": "e4e68fb7bd0e697a0ae8f1bb342846b3",
                   "eventSource": "aws:sqs",
                   "eventSourceARN": "arn:aws:sqs:us-east-2:123456789012:my-queue",
                   "awsRegion": "us-east-2"
               }
           ]
        }, []
    )
