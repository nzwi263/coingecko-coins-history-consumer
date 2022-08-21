# assets_history_consumer_function

Assets history consumer function and queue

## to-do

https://github.com/serverless/examples/tree/master/aws-python-sqs-worker

- Merge the 3 types of functions in the serverless.yml file

- Fetch asset history from coingecko
- Save asset file to rec'd date/successful s3 path
- Validation
- - If failed add to rec'd date/failed s3 path

- Start here
- - Delete manual stack (Done)
- - Configure .gitlab-ci.yml
- - Deploy cicd pipeline
- - Test deployment with new queue URL

## Serverless cmds

Needs updating

```
serverless plugin install -n serverless-python-requirements --ENV_STAGE dev --AWS_REGION 'us-east-1' --TARGET_S3_BUCKET 'dev.riskbloq.com' --TARGET_S3_BUCKET_ASSETS_HISTORY_PATH 'data/assets_history/'

serverless deploy --ENV_STAGE dev --AWS_REGION 'us-east-1' --TARGET_S3_BUCKET 'dev.riskbloq.com' --TARGET_S3_BUCKET_ASSETS_HISTORY_PATH 'data/assets_history/'

serverless remove --ENV_STAGE dev --AWS_REGION 'us-east-1' --TARGET_S3_BUCKET 'dev.riskbloq.com' --TARGET_S3_BUCKET_ASSETS_HISTORY_PATH 'data/assets_history/'
```

## Todo
