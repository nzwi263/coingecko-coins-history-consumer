# CoinGecko Coins History Consumer

A serverless AWS Lambda function that processes cryptocurrency price history data from the CoinGecko API. The function consumes messages from an SQS queue, fetches historical price data, and stores both successful and failed results in MongoDB and S3.

## Architecture

This project implements a serverless data pipeline that:
- Receives coin processing requests via AWS SQS
- Fetches historical price data from CoinGecko API
- Stores successful results in MongoDB
- Stores failed assets in a separate MongoDB collection
- Uploads data files to S3 for archival

## Features

- **Queue-based processing**: Uses AWS SQS for reliable message processing
- **Dead letter queue**: Failed messages are moved to a DLQ for investigation
- **Data validation**: Validates API responses before storage
- **Error handling**: Comprehensive error handling and logging
- **AWS X-Ray tracing**: Built-in distributed tracing support
- **Python 3.11**: Latest Python runtime for optimal performance

## Project Structure

```
├── handler.py                 # Main Lambda entry point
├── libs/
│   ├── helpers/
│   │   ├── coingecko_helper.py    # CoinGecko API integration
│   │   ├── constants_helper.py    # Configuration constants
│   │   └── mongodb_helper.py      # MongoDB operations
│   └── models/
│       └── model.py              # Main business logic
├── tests/                        # Test suite
├── requirements.txt              # Python dependencies
└── serverless.yml               # Serverless Framework configuration
```

## Prerequisites

- Python 3.11
- AWS CLI configured
- Serverless Framework
- CoinGecko API key
- MongoDB Atlas cluster

## Environment Variables

The following parameters are required for deployment:

- `ENV_STAGE`: Environment stage (dev, prod, etc.)
- `AWS_REGION`: AWS region for deployment
- `TARGET_S3_BUCKET`: S3 bucket for data storage
- `TARGET_S3_BUCKET_COINS_HISTORY_PATH`: S3 path for storing coin history
- `COIN_GECKO_API_KEY`: CoinGecko API key
- `MONGODB_RSKYCLUSTER_REGION`: MongoDB cluster region
- `MONGODB_RSKYCLUSTER_DATA_API_APP_ID`: MongoDB app ID
- `MONGODB_RSKYCLUSTER_DATA_API_KEY`: MongoDB API key
- `MONGODB_RSKYCLUSTER_DATA_SOURCE`: MongoDB data source name
- `MONGODB_RSKYCLUSTER_DATABASE`: MongoDB database name
- `MONGODB_RSKYCLUSTER_COINGECKO_COINS_HISTORY_COLLECTION`: Collection for successful results
- `MONGODB_RSKYCLUSTER_COINGECKO_COINS_HISTORY_FAILED_COLLECTION`: Collection for failed results

## Deployment

### Install Dependencies

```bash
serverless plugin install -n serverless-python-requirements
```

### Deploy to Development

```bash
serverless deploy \
  --param="ENV_STAGE=dev" \
  --param="AWS_REGION=us-east-1" \
  --param="TARGET_S3_BUCKET=dev.riskbloq.com" \
  --param="TARGET_S3_BUCKET_COINS_HISTORY_PATH=data/assets_history/" \
  --param="COIN_GECKO_API_KEY=your-api-key" \
  --param="MONGODB_RSKYCLUSTER_REGION=your-region" \
  --param="MONGODB_RSKYCLUSTER_DATA_API_APP_ID=your-app-id" \
  --param="MONGODB_RSKYCLUSTER_DATA_API_KEY=your-api-key" \
  --param="MONGODB_RSKYCLUSTER_DATA_SOURCE=your-data-source" \
  --param="MONGODB_RSKYCLUSTER_DATABASE=your-database" \
  --param="MONGODB_RSKYCLUSTER_COINGECKO_COINS_HISTORY_COLLECTION=your-collection" \
  --param="MONGODB_RSKYCLUSTER_COINGECKO_COINS_HISTORY_FAILED_COLLECTION=your-failed-collection"
```

### Remove Deployment

```bash
serverless remove \
  --param="ENV_STAGE=dev" \
  --param="AWS_REGION=us-east-1" \
  --param="TARGET_S3_BUCKET=dev.riskbloq.com"
```

## Testing

Run the test suite:

```bash
pytest tests/
```

## Configuration

The function is configured with:
- **Timeout**: 15 minutes (900 seconds)
- **Runtime**: Python 3.11
- **Memory**: Default Lambda memory allocation
- **Batch size**: 1 message per invocation
- **Dead letter queue**: 1 retry attempt before moving to DLQ
- **Visibility timeout**: 2 hours (7200 seconds)

## Monitoring

The function includes AWS X-Ray tracing for monitoring and debugging. Trace data will be available in the AWS X-Ray console.

## Error Handling

- Failed API requests are logged and stored in the failed collection
- Messages that fail processing are moved to a dead letter queue
- Comprehensive logging throughout the processing pipeline

## Security

- IAM roles with least privilege access
- S3 write permissions limited to target bucket
- X-Ray tracing permissions for monitoring
