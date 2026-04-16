# Lambda with Docker

An AWS Lambda function that returns a random 3x3 matrix via Function URL.

## Main files
- `./image/src/main.py` – handler (generates random array)
- `./image/requirements.txt` – `numpy`
- `./image/Dockerfile` – builds image
- `./lib/docker-lambda-stack.ts` – CDK stack

## Docker Build

```bash
# In ./image directory
docker build -t docker-image:test .

# Run
docker run -p 9000:8080 docker-image:test
```

## Deploy

```bash
# Bootstrap (once per account/region)
cdk bootstrap --region <region>  # In root directory

# Deploy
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
