# 📚 API Reference

Complete API documentation for OpenDeepSearch components.

## Table of Contents

- [OpenDeepSearchTool](#opendeepsearchtool)
- [Configuration Parameters](#configuration-parameters)
- [Methods](#methods)
- [Response Formats](#response-formats)
- [Error Handling](#error-handling)

## OpenDeepSearchTool

The main class for performing searches with OpenDeepSearch.

### Constructor

```python
class OpenDeepSearchTool(
    model_name: str = "gpt-3.5-turbo",
    mode: str = "default",
    reranker: Optional[str] = "jina",
    reranker_model: Optional[str] = None,
    max_results: int = 10,
    search_provider: str = "serper",
    **kwargs
)
```

#### Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `model_name` | `str` | `"gpt-3.5-turbo"` | LiteLLM-compatible model identifier |
| `mode` | `str` | `"default"` | Search mode: `"default"` or `"pro"` |
| `reranker` | `Optional[str]` | `"jina"` | Reranking service: `"jina"`, `"infinity"`, or `None` |
| `reranker_model` | `Optional[str]` | `None` | Specific reranker model (for Infinity) |
| `max_results` | `int` | `10` | Maximum number of search results to process |
| `search_provider` | `str` | `"serper"` | Search provider: `"serper"` or `"searxng"` |

#### Supported Models

##### OpenAI
- `gpt-4o` - Latest GPT-4 model
- `gpt-4o-mini` - Cost-effective GPT-4 variant
- `gpt-3.5-turbo` - Fast and economical
- `gpt-4-turbo` - Previous generation GPT-4

##### Anthropic
- `claude-3-opus-20240229` - Highest capability
- `claude-3-sonnet-20240229` - Balanced performance
- `claude-3-haiku-20240307` - Fast and cost-effective

##### Google
- `gemini-1.5-pro` - Advanced reasoning
- `gemini-1.5-flash` - Fast responses

##### OpenRouter
- `openrouter/google/gemini-2.0-flash-001`
- `openrouter/anthropic/claude-3.5-sonnet`
- `openrouter/meta-llama/llama-3.1-70b-instruct`

##### Local Models (via Ollama)
- Configure `OLLAMA_BASE_URL` environment variable
- Use model names like `llama3.1:8b`, `qwen2:7b`

### Methods

#### forward()

Main method for performing searches.

```python
def forward(
    self,
    query: str,
    max_results: Optional[int] = None,
    mode: Optional[str] = None
) -> str
```

**Parameters:**
- `query` (str): The search query string
- `max_results` (Optional[int]): Override default max_results for this query
- `mode` (Optional[str]): Override default mode for this query

**Returns:**
- `str`: Comprehensive answer based on search results

**Example:**
```python
search_tool = OpenDeepSearchTool()
result = search_tool.forward("What are the latest AI developments in 2024?")
print(result)
```

#### search_and_rank()

Lower-level method that returns structured search results.

```python
def search_and_rank(
    self,
    query: str,
    max_results: Optional[int] = None
) -> List[Dict[str, Any]]
```

**Parameters:**
- `query` (str): The search query string
- `max_results` (Optional[int]): Override default max_results

**Returns:**
- `List[Dict[str, Any]]`: List of ranked search results

**Result Structure:**
```python
[
    {
        "title": "Article Title",
        "url": "https://example.com",
        "content": "Article content excerpt...",
        "score": 0.95,  # Relevance score (if reranking enabled)
        "source": "example.com"
    },
    # ... more results
]
```

#### update_config()

Update configuration parameters after initialization.

```python
def update_config(self, **kwargs) -> None
```

**Parameters:**
- `**kwargs`: Configuration parameters to update

**Example:**
```python
search_tool = OpenDeepSearchTool()
search_tool.update_config(model_name="gpt-4o", max_results=15)
```

## Configuration Parameters

### Environment Variables

#### Required Variables (choose one search provider)

**Serper.dev:**
```bash
export SERPER_API_KEY='your-serper-api-key'
```

**SearXNG:**
```bash
export SEARXNG_INSTANCE_URL='https://your-searxng-instance.com'
export SEARXNG_API_KEY='your-api-key'  # Optional
```

#### LLM Provider Keys (choose one or more)

```bash
# OpenAI
export OPENAI_API_KEY='your-openai-api-key'
export OPENAI_BASE_URL='https://api.openai.com/v1'  # Optional

# Anthropic
export ANTHROPIC_API_KEY='your-anthropic-api-key'

# Google
export GOOGLE_API_KEY='your-google-api-key'

# OpenRouter
export OPENROUTER_API_KEY='your-openrouter-api-key'

# Local Ollama
export OLLAMA_BASE_URL='http://localhost:11434'
```

#### Reranker Keys

```bash
# Jina AI
export JINA_API_KEY='your-jina-api-key'

# Infinity (self-hosted)
export INFINITY_API_BASE='http://localhost:7997'
```

#### Optional Model Configuration

```bash
# Default models for different tasks
export LITELLM_MODEL_ID='gpt-4o-mini'
export LITELLM_SEARCH_MODEL_ID='gpt-4o-mini'
export LITELLM_ORCHESTRATOR_MODEL_ID='claude-3-sonnet-20240229'
export LITELLM_EVAL_MODEL_ID='gpt-4o'
```

### Search Modes

#### Default Mode
- **Speed**: ⚡⚡⚡ Fast
- **Quality**: ⭐⭐⭐ Good
- **Use Case**: Quick searches, simple queries
- **Process**: Single search → Direct synthesis

#### Pro Mode (Deep Search)
- **Speed**: ⚡⚡ Moderate
- **Quality**: ⭐⭐⭐⭐⭐ Excellent
- **Use Case**: Research, complex multi-hop queries
- **Process**: Initial search → Query refinement → Additional searches → Comprehensive synthesis

### Reranker Options

#### Jina AI (Cloud)
```python
OpenDeepSearchTool(reranker="jina")
```
- **Pros**: Easy setup, high quality
- **Cons**: Requires API key, usage costs
- **Best for**: Production use, high-quality results

#### Infinity (Self-hosted)
```python
OpenDeepSearchTool(
    reranker="infinity",
    reranker_model="Alibaba-NLP/gte-Qwen2-7B-instruct"
)
```
- **Pros**: Private, customizable, no API costs
- **Cons**: Requires setup, computational resources
- **Best for**: Privacy-sensitive applications, high-volume usage

#### No Reranking
```python
OpenDeepSearchTool(reranker=None)
```
- **Pros**: Fastest, no additional dependencies
- **Cons**: Lower result quality
- **Best for**: Speed-critical applications, resource-constrained environments

## Response Formats

### Text Response (default)

```python
result = search_tool.forward("query")
# Returns: str - Comprehensive answer
```

### Structured Response

```python
results = search_tool.search_and_rank("query")
# Returns: List[Dict] - Structured search results
```

Example structured response:
```json
[
    {
        "title": "Latest AI Developments in 2024",
        "url": "https://example.com/ai-2024",
        "content": "Recent breakthroughs in artificial intelligence include...",
        "score": 0.95,
        "source": "example.com",
        "published_date": "2024-01-15",
        "author": "AI Researcher"
    }
]
```

## Error Handling

### Common Exceptions

#### APIKeyError
```python
try:
    search_tool = OpenDeepSearchTool()
    result = search_tool.forward("test query")
except APIKeyError as e:
    print(f"API key missing or invalid: {e}")
```

#### ModelNotFoundError
```python
try:
    search_tool = OpenDeepSearchTool(model_name="invalid-model")
except ModelNotFoundError as e:
    print(f"Model not available: {e}")
```

#### SearchProviderError
```python
try:
    result = search_tool.forward("query")
except SearchProviderError as e:
    print(f"Search provider error: {e}")
```

#### RerankerError
```python
try:
    search_tool = OpenDeepSearchTool(reranker="jina")
    result = search_tool.forward("query")
except RerankerError as e:
    print(f"Reranker error: {e}")
    # Fallback to no reranking
    search_tool.reranker = None
    result = search_tool.forward("query")
```

### Error Recovery Patterns

#### Automatic Fallback
```python
class RobustSearchTool:
    def __init__(self):
        self.configs = [
            {"model_name": "gpt-4o", "reranker": "jina"},
            {"model_name": "gpt-4o-mini", "reranker": "jina"},
            {"model_name": "gpt-3.5-turbo", "reranker": None},
        ]

    def search(self, query):
        for config in self.configs:
            try:
                tool = OpenDeepSearchTool(**config)
                return tool.forward(query)
            except Exception as e:
                print(f"Config failed: {config}, Error: {e}")
                continue

        raise Exception("All configurations failed")
```

#### Retry Logic
```python
import time
from functools import wraps

def retry(max_attempts=3, delay=1):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_attempts - 1:
                        raise e
                    time.sleep(delay * (2 ** attempt))
            return None
        return wrapper
    return decorator

@retry(max_attempts=3, delay=1)
def robust_search(query):
    search_tool = OpenDeepSearchTool()
    return search_tool.forward(query)
```

## Advanced Usage

### Custom Configuration Classes

```python
from dataclasses import dataclass
from typing import Optional

@dataclass
class SearchConfig:
    model_name: str = "gpt-4o-mini"
    mode: str = "default"
    reranker: Optional[str] = "jina"
    max_results: int = 10
    temperature: float = 0.1
    timeout: int = 30

class ConfiguredSearchTool:
    def __init__(self, config: SearchConfig):
        self.config = config
        self.tool = OpenDeepSearchTool(
            model_name=config.model_name,
            mode=config.mode,
            reranker=config.reranker,
            max_results=config.max_results
        )

    def search(self, query: str) -> str:
        return self.tool.forward(query)

# Usage
config = SearchConfig(model_name="gpt-4o", mode="pro")
search_tool = ConfiguredSearchTool(config)
result = search_tool.search("complex research query")
```

### Integration with Popular Frameworks

#### FastAPI Integration
```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()
search_tool = OpenDeepSearchTool()

class SearchRequest(BaseModel):
    query: str
    mode: str = "default"
    max_results: int = 10

@app.post("/search")
async def search_endpoint(request: SearchRequest):
    try:
        result = search_tool.forward(
            request.query,
            max_results=request.max_results,
            mode=request.mode
        )
        return {"result": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
```

#### Flask Integration
```python
from flask import Flask, request, jsonify

app = Flask(__name__)
search_tool = OpenDeepSearchTool()

@app.route('/search', methods=['POST'])
def search():
    data = request.get_json()
    try:
        result = search_tool.forward(data['query'])
        return jsonify({"result": result})
    except Exception as e:
        return jsonify({"error": str(e)}), 500
```

This API reference provides comprehensive documentation for all OpenDeepSearch functionality. For additional examples and use cases, see the [Examples Guide](EXAMPLES.md).