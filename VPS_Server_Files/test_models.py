import litellm
import os
from dotenv import load_dotenv

load_dotenv('/home/ubuntu/hermes-agent/.env')
load_dotenv('/home/ubuntu/.hermes/.env')

def test_model(model_name):
    try:
        response = litellm.completion(
            model=model_name,
            messages=[{'role': 'user', 'content': 'Say hello'}],
            max_tokens=10
        )
        print(f'[SUCCESS] {model_name}: {response.choices[0].message.content}')
    except Exception as e:
        print(f'[FAILED] {model_name}: {e}')

test_model('groq/llama-3.3-70b-versatile')
test_model('gemini/gemini-1.5-flash')
test_model('gemini/gemini-1.5-flash-latest')
test_model('gemini/gemini-2.0-flash')
