import json


def lambda_handler(event, context):
    payload = event
    if isinstance(event, dict) and 'body' in event:
        payload = event['body']
        if isinstance(payload, str):
            try:
                payload = json.loads(payload)
            except json.JSONDecodeError:
                return _error_response('Request body must be valid JSON.')

    if not isinstance(payload, dict):
        return _error_response('Request must contain a JSON object.')

    operation = payload.get('operation')
    num1 = payload.get('num1')
    num2 = payload.get('num2')

    if operation not in ('add', 'subtract', 'multiply', 'divide'):
        return _error_response(
            'Operation must be add, subtract, multiply, or divide.'
        )
    if (isinstance(num1, bool) or not isinstance(num1, (int, float))
            or isinstance(num2, bool) or not isinstance(num2, (int, float))):
        return _error_response('num1 and num2 must be numbers.')
    if operation == 'divide' and num2 == 0:
        return _error_response('Cannot divide by zero.')

    if operation == 'add':
        result = num1 + num2
    elif operation == 'subtract':
        result = num1 - num2
    elif operation == 'multiply':
        result = num1 * num2
    else:
        result = num1 / num2

    return {
        'statusCode': 200,
        'body': json.dumps({'result': result})
    }


def _error_response(message):
    return {
        'statusCode': 400,
        'body': json.dumps({'error': message})
    }
