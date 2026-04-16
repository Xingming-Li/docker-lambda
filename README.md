# Lambda with Docker

An AWS Lambda function that returns a random 3x3 matrix via Function URL.

## Main files
- `main.py` – handler (generates random array)
- `requirements.txt` – `numpy`
- `Dockerfile` – builds image
- `docker-lambda-stack.ts` – CDK stack

## Deploy

```bash
# 1. Install CDK deps (in project root)
npm install aws-cdk-lib constructs

# 2. Bootstrap (once per account/region)
cdk bootstrap

# 3. Deploy
cdk deploy
```

After deployment, output shows Function URL.

## Test

```bash
curl <FunctionUrlValue>
```

Example response:

```bash
{
  "statusCode": 200,
  "body": {
    "message": "Hello from Lambda!",
    "array": [[1, 8, 4], [1, 7, 5], [1, 2, 7]]
  }
}
```
