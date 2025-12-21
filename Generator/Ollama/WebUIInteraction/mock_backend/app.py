from flask import Flask, request, jsonify, Response, stream_with_context
import json
import time

app = Flask(__name__)
PORT = 8000
STATIC_RESPONSE = "This is the predictable, static response from the mock backend! I always say this, regardless of your input.This is the predictable, static response from the mock backend! I always say this, regardless of your input.This is the predictable, static response from the mock backend! I always say this, regardless of your input.This is the predictable, static response from the mock backend! I always say this, regardless of your input.This is the predictable, static response from the mock backend! I always say this, regardless of your input.This is the predictable, static response from the mock backend! I always say this, regardless of your input.This is the predictable, static response from the mock backend! I always say this, regardless of your input.This is the predictable, static response from the mock backend! I always say this, regardless of your input.This is the predictable, static response from the mock backend! I always say this, regardless of your input.This is the predictable, static response from the mock backend! I always say this, regardless of your input.This is the predictable, static response from the mock backend! I always say this, regardless of your input.This is the predictable, static response from the mock backend! I always say this, regardless of your input.This is the predictable, static response from the mock backend! I always say this, regardless of your input.This is the predictable, static response from the mock backend! I always say this, regardless of your input.This is the predictable, static response from the mock backend! I always say this, regardless of your input.This is the predictable, static response from the mock backend! I always say this, regardless of your input."
MOCK_MODEL_NAME = "mock-model-static-response"

def generate_completion_chunk(text):
    """Generates a mock streaming chunk in the OpenAI format."""
    chunk = {
        "id": "chatcmpl-1337mock",
        "object": "chat.completion.chunk",
        "created": int(time.time()),
        "model": MOCK_MODEL_NAME,
        "choices": [{
            "index": 0,
            "delta": {"content": text},
            "finish_reason": None
        }]
    }
    return f"data: {json.dumps(chunk)}\n\n"

def stream_mock_response():
    """Streams the STATIC_RESPONSE word by word."""
    for word in STATIC_RESPONSE.split(' '):
        yield generate_completion_chunk(word + ' ')
        time.sleep(0.5) # Small delay for a more realistic stream effect
    
    # Final 'done' signal
    yield "data: [DONE]\n\n"

@app.route('/v1/models', methods=['GET'])
def list_models():
    """Endpoint to list available models."""
    return jsonify({
        "data": [{
            "id": MOCK_MODEL_NAME,
            "object": "model",
            "created": 1677610602,
            "owned_by": "mock-organization"
        }],
        "object": "list"
    })

@app.route('/v1/chat/completions', methods=['POST'])
def chat_completions():
    """Main endpoint to handle chat requests and return the static response."""
    data = request.get_json()
    print(f"--- MOCK SERVER RECEIVED REQUEST ---")
    print(f"Request Data: {data}")
    is_stream = data.get('application/x-ndjson', False)

    if is_stream:
        
        response = Response(
            stream_with_contex(stream_mock_response()),
            mimetype = 'text/event-stream'
        )
        
        response.headers['Connection'] = 'keep-alive'
        response.headers['Content-Type'] = 'text/event-stream'
        return response
        
    else:
        # Handle non-streaming (single JSON) response
        response = {
            "id": "chatcmpl-1337mock",
            "object": "chat.completion",
            "created": int(time.time()),
            "model": MOCK_MODEL_NAME,
            "choices": [{
                "index": 0,
                "message": {
                    "role": "assistant",
                    "content": STATIC_RESPONSE
                },
                "logprobs": None,
                "finish_reason": "stop"
            }],
            "usage": {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0}
        }
        return jsonify(response)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=PORT)