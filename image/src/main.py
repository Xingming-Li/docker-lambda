'''
Lambda function handler:
Code excutes when Lambda function is called
'''

import numpy as np

def handler(event, context):
    arr = np.random.randint(0, 10, (3, 3))
    return {
        "statusCode": 200,  # Status code of 200 means it's successful
        "body": {"message": "Hello from Lambda!", "array": arr.tolist()}
    }
