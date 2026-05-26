import requests
import json

def handler(event, context):
    path = event.get('url', '').split('?')[0]

    if path.startswith('/id/'):
        try:
            num = path.split('/')[2]

            response = requests.get(
                f'https://nd.kodaktor.ru/users/{num}',
                headers={}
            )

            if response.status_code == 200:
                data = response.json()
                # user = data[num]
                login = data.get('login')
            
                return {
                    'statusCode': 200,
                    'headers': {
                        'Content-Type': 'application/json'
                    },
                    'body': login
                }
            else:
                return {
                    'statusCode': response.status_code,
                    'headers': {
                        'Content-Type': 'application/json'
                    },
                    'body': json.dumps({'error': f'External API error: {response.status_code}'})
                }
                
        except Exception as e:
            return {
                'statusCode': 500,
                'headers': {
                    'Content-Type': 'application/json'
                },
                'body': json.dumps({'error': str(e)})
            }

            

    return {
        'statusCode': 404,
        'headers': {
            'Content-Type': 'application/json'
        },
        'body': json.dumps({'error': 'Not found'})
    }