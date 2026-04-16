# Where to base this image on
FROM public.ecr.aws/lambda/python:3.11

# Copy requirements.txt to LAMBDA_TASK_ROOT
COPY requirements.txt ${LAMBDA_TASK_ROOT}

# Install the specified packages
RUN pip install -r requirements.txt

# Copy all files in ./src to LAMBDA_TASK_ROOT
COPY src/* ${LAMBDA_TASK_ROOT}

# Set the CMD to the Lambda function
CMD [ "main.handler" ]
