# 🛠️ Troubleshooting Guide

Common issues and solutions for OpenDeepSearch.

## Table of Contents

- [Installation Issues](#installation-issues)
- [Configuration Problems](#configuration-problems)
- [Runtime Errors](#runtime-errors)
- [Performance Issues](#performance-issues)
- [Integration Problems](#integration-problems)
- [Getting Help](#getting-help)

## Installation Issues

### Problem: `ModuleNotFoundError: No module named 'opendeepsearch'`

**Cause:** Package not installed or not in Python path

**Solutions:**

1. **Install in development mode:**
```bash
cd OpenDeepSearch
pip install -e .
```

2. **Install requirements:**
```bash
pip install -r requirements.txt
```

3. **Verify Python environment:**
```bash
which python
pip list | grep opendeepsearch
```

4. **Check virtual environment:**
```bash
# Create new virtual environment
python -m venv ods-env
source ods-env/bin/activate  # On Windows: ods-env\Scripts\activate
pip install -e .
```

### Problem: `torch` Installation Issues

**Symptoms:** CUDA errors, slow performance, or import errors

**Solutions:**

1. **Install PyTorch with CUDA (recommended):**
```bash
# For CUDA 11.8
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

# For CUDA 12.1
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121

# CPU only
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu
```

2. **Verify installation:**
```python
import torch
print(f"PyTorch version: {torch.__version__}")
print(f"CUDA available: {torch.cuda.is_available()}")
print(f"CUDA version: {torch.version.cuda}")
```

### Problem: `PDM` Installation Fails

**Solutions:**

1. **Alternative installation methods:**
```bash
# Using pip
pip install pdm

# Using homebrew (macOS)
brew install pdm

# Manual installation
curl -sSL https://raw.githubusercontent.com/pdm-project/pdm/main/install-pdm.py | python3 -
```

2. **Skip PDM and use pip:**
```bash
pip install -e .
pip install -r requirements.txt
```

## Configuration Problems

### Problem: API Key Not Found

**Error Messages:**
- `API key not found for OpenAI`
- `Invalid API key`
- `Authentication failed`

**Solutions:**

1. **Set environment variables:**
```bash
# Check current environment variables
env | grep -E "(OPENAI|ANTHROPIC|GOOGLE|SERPER|JINA)"

# Set missing keys
export OPENAI_API_KEY='your-key-here'
export SERPER_API_KEY='your-key-here'
```

2. **Use .env file:**
```bash
# Create .env file
cat << EOF > .env
OPENAI_API_KEY=your-openai-key
SERPER_API_KEY=your-serper-key
JINA_API_KEY=your-jina-key
EOF

# Load in Python
from dotenv import load_dotenv
load_dotenv()
```

3. **Verify API keys:**
```python
import os
required_keys = ['OPENAI_API_KEY', 'SERPER_API_KEY']
for key in required_keys:
    if key in os.environ:
        print(f"✅ {key}: {'*' * (len(os.environ[key]) - 4) + os.environ[key][-4:]}")
    else:
        print(f"❌ {key}: Not set")
```

### Problem: Model Not Found

**Error:** `Model 'xyz' not found` or `Invalid model name`

**Solutions:**

1. **Check model name format:**
```python
# Correct formats
"gpt-4o-mini"  # OpenAI
"claude-3-sonnet-20240229"  # Anthropic
"openrouter/google/gemini-2.0-flash-001"  # OpenRouter
"models/gemini-1.5-pro"  # Google

# Common mistakes
"gpt-4o-mini-preview"  # ❌ Wrong name
"claude-3-sonnet"  # ❌ Missing date
"gemini-2.0-flash"  # ❌ Missing provider prefix
```

2. **Test model availability:**
```python
import litellm

# Test model
try:
    response = litellm.completion(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": "test"}],
        max_tokens=1
    )
    print("✅ Model available")
except Exception as e:
    print(f"❌ Model error: {e}")
```

3. **Use fallback models:**
```python
models = ["gpt-4o", "gpt-4o-mini", "gpt-3.5-turbo"]
for model in models:
    try:
        search_tool = OpenDeepSearchTool(model_name=model)
        print(f"✅ Using model: {model}")
        break
    except Exception as e:
        print(f"❌ {model}: {e}")
```

### Problem: Reranker Configuration Issues

**Error:** Reranking fails or returns poor results

**Solutions:**

1. **Test reranker separately:**
```python
# Test Jina
import requests
headers = {"Authorization": f"Bearer {os.environ['JINA_API_KEY']}"}
response = requests.get("https://api.jina.ai/v1/models", headers=headers)
print(response.json())

# Test Infinity
response = requests.get("http://localhost:7997/v1/models")
print(response.json())
```

2. **Disable reranking temporarily:**
```python
search_tool = OpenDeepSearchTool(reranker=None)
result = search_tool.forward("test query")
```

3. **Try alternative rerankers:**
```python
rerankers = ["jina", "infinity", None]
for reranker in rerankers:
    try:
        tool = OpenDeepSearchTool(reranker=reranker)
        result = tool.forward("test")
        print(f"✅ {reranker}: Working")
        break
    except Exception as e:
        print(f"❌ {reranker}: {e}")
```

## Runtime Errors

### Problem: Search Provider Timeouts

**Error:** `Request timed out` or `Connection error`

**Solutions:**

1. **Increase timeout:**
```python
import os
os.environ["REQUESTS_TIMEOUT"] = "60"  # 60 seconds

# Or in code
search_tool = OpenDeepSearchTool(timeout=60)
```

2. **Check provider status:**
```bash
# Test Serper API
curl -H "X-API-KEY: your-key" "https://google.serper.dev/search?q=test"

# Test SearXNG instance
curl "https://your-searxng-instance.com/search?q=test&format=json"
```

3. **Switch providers:**
```python
# If Serper fails, try SearXNG
search_tool = OpenDeepSearchTool(search_provider="searxng")
```

### Problem: Memory Issues

**Error:** `CUDA out of memory` or system hangs

**Solutions:**

1. **Reduce model size:**
```python
# Use smaller models
search_tool = OpenDeepSearchTool(
    model_name="gpt-3.5-turbo",  # Instead of gpt-4o
    reranker=None  # Disable reranking
)
```

2. **Limit results:**
```python
search_tool = OpenDeepSearchTool(max_results=5)  # Instead of 10+
```

3. **Monitor memory usage:**
```python
import psutil
import gc

def check_memory():
    process = psutil.Process()
    memory_mb = process.memory_info().rss / 1024 / 1024
    print(f"Memory usage: {memory_mb:.1f} MB")

check_memory()
result = search_tool.forward("query")
check_memory()
gc.collect()  # Force garbage collection
```

4. **Use CPU-only mode:**
```bash
export CUDA_VISIBLE_DEVICES=""  # Disable CUDA
```

### Problem: Rate Limit Errors

**Error:** `Rate limit exceeded` or `429 Too Many Requests`

**Solutions:**

1. **Implement retry with backoff:**
```python
import time
import random

def search_with_retry(search_tool, query, max_retries=3):
    for attempt in range(max_retries):
        try:
            return search_tool.forward(query)
        except Exception as e:
            if "rate limit" in str(e).lower() or "429" in str(e):
                wait_time = (2 ** attempt) + random.uniform(0, 1)
                print(f"Rate limited, waiting {wait_time:.1f}s...")
                time.sleep(wait_time)
            else:
                raise e

    raise Exception("Max retries exceeded")
```

2. **Use different API keys:**
```python
api_keys = [
    "key1",
    "key2",
    "key3"
]

for key in api_keys:
    os.environ["OPENAI_API_KEY"] = key
    try:
        result = search_tool.forward(query)
        break
    except Exception as e:
        print(f"Key failed: {e}")
```

3. **Switch to different models/providers:**
```python
configs = [
    {"model_name": "gpt-4o-mini", "provider": "openai"},
    {"model_name": "claude-3-haiku-20240307", "provider": "anthropic"},
    {"model_name": "gemini-1.5-flash", "provider": "google"},
]
```

## Performance Issues

### Problem: Slow Response Times

**Symptoms:** Searches taking more than 30 seconds

**Diagnostics:**

1. **Time components:**
```python
import time

def timed_search(search_tool, query):
    start_time = time.time()

    # Time search
    search_start = time.time()
    results = search_tool.search_and_rank(query)
    search_time = time.time() - search_start

    # Time synthesis
    synthesis_start = time.time()
    result = search_tool.synthesize_results(results, query)
    synthesis_time = time.time() - synthesis_start

    total_time = time.time() - start_time

    print(f"Search: {search_time:.1f}s")
    print(f"Synthesis: {synthesis_time:.1f}s")
    print(f"Total: {total_time:.1f}s")

    return result
```

**Solutions:**

1. **Use faster configurations:**
```python
# Fast config
fast_config = {
    "model_name": "gpt-3.5-turbo",
    "mode": "default",  # Instead of "pro"
    "reranker": None,   # Disable reranking
    "max_results": 5    # Fewer results
}

search_tool = OpenDeepSearchTool(**fast_config)
```

2. **Optimize queries:**
```python
# Instead of complex queries
"Find comprehensive analysis of renewable energy trends, market data, policy impacts..."

# Use focused queries
"Renewable energy market trends 2024"
```

3. **Parallel processing:**
```python
from concurrent.futures import ThreadPoolExecutor
import asyncio

async def parallel_search(queries):
    def single_search(query):
        tool = OpenDeepSearchTool()
        return tool.forward(query)

    with ThreadPoolExecutor(max_workers=3) as executor:
        futures = [executor.submit(single_search, q) for q in queries]
        results = [future.result() for future in futures]

    return results
```

### Problem: Poor Result Quality

**Symptoms:** Irrelevant or incomplete answers

**Solutions:**

1. **Use Pro mode:**
```python
search_tool = OpenDeepSearchTool(mode="pro")
```

2. **Enable reranking:**
```python
search_tool = OpenDeepSearchTool(reranker="jina")
```

3. **Increase result count:**
```python
search_tool = OpenDeepSearchTool(max_results=15)
```

4. **Improve query formulation:**
```python
# Instead of vague queries
"Tell me about AI"

# Use specific, detailed queries
"Latest developments in large language models for code generation in 2024"
```

5. **Use better models:**
```python
# Higher quality models
quality_models = [
    "gpt-4o",
    "claude-3-opus-20240229",
    "openrouter/google/gemini-2.0-flash-001"
]
```

## Integration Problems

### Problem: SmolAgents Integration Issues

**Error:** Tool not recognized or import errors

**Solutions:**

1. **Check SmolAgents installation:**
```bash
pip install smolagents
```

2. **Verify tool registration:**
```python
from smolagents import CodeAgent
from opendeepsearch import OpenDeepSearchTool

# Create tool
search_tool = OpenDeepSearchTool()

# Check tool attributes
print(f"Tool name: {search_tool.name}")
print(f"Tool description: {search_tool.description}")

# Create agent
agent = CodeAgent(tools=[search_tool])
print("✅ Integration successful")
```

3. **Test tool execution:**
```python
# Direct tool test
result = search_tool.forward("test query")
print("Direct tool:", "✅" if result else "❌")

# Agent test
try:
    agent_result = agent.run("Search for information about Python")
    print("Agent integration:", "✅" if agent_result else "❌")
except Exception as e:
    print(f"Agent error: {e}")
```

### Problem: LangChain Integration

**Error:** Tool interface incompatibility

**Solutions:**

1. **Use proper LangChain wrapper:**
```python
from langchain.tools import BaseTool
from pydantic import BaseModel, Field

class OpenDeepSearchInput(BaseModel):
    query: str = Field(description="Search query")

class OpenDeepSearchLangChainTool(BaseTool):
    name = "opendeepsearch"
    description = "Search the web for current information"
    args_schema = OpenDeepSearchInput

    def __init__(self):
        super().__init__()
        self.search_tool = OpenDeepSearchTool()

    def _run(self, query: str) -> str:
        return self.search_tool.forward(query)

    async def _arun(self, query: str) -> str:
        return self._run(query)
```

## Getting Help

### Debug Mode

Enable detailed logging:

```python
import logging
logging.basicConfig(level=logging.DEBUG)

# Or set environment variable
import os
os.environ["OPENDEEPSEARCH_DEBUG"] = "true"
```

### Collect System Information

```python
import sys
import platform
import torch
import opendeepsearch

def system_info():
    print("=== System Information ===")
    print(f"Python version: {sys.version}")
    print(f"Platform: {platform.platform()}")
    print(f"OpenDeepSearch version: {opendeepsearch.__version__}")
    print(f"PyTorch version: {torch.__version__}")
    print(f"CUDA available: {torch.cuda.is_available()}")

    print("\n=== Environment Variables ===")
    env_vars = [
        "OPENAI_API_KEY", "ANTHROPIC_API_KEY", "GOOGLE_API_KEY",
        "SERPER_API_KEY", "JINA_API_KEY", "SEARXNG_INSTANCE_URL"
    ]

    for var in env_vars:
        value = os.environ.get(var)
        if value:
            # Show only last 4 characters for security
            masked = "*" * (len(value) - 4) + value[-4:]
            print(f"{var}: {masked}")
        else:
            print(f"{var}: Not set")

system_info()
```

### Test Configuration

```python
def test_configuration():
    """Test all components of OpenDeepSearch setup"""

    tests = []

    # Test 1: Import
    try:
        from opendeepsearch import OpenDeepSearchTool
        tests.append(("Import", "✅", "Success"))
    except Exception as e:
        tests.append(("Import", "❌", str(e)))
        return tests

    # Test 2: Basic initialization
    try:
        tool = OpenDeepSearchTool()
        tests.append(("Initialization", "✅", "Success"))
    except Exception as e:
        tests.append(("Initialization", "❌", str(e)))
        return tests

    # Test 3: Simple search
    try:
        result = tool.forward("test query")
        tests.append(("Search", "✅", "Success"))
    except Exception as e:
        tests.append(("Search", "❌", str(e)))

    # Print results
    print("\n=== Configuration Test Results ===")
    for test_name, status, message in tests:
        print(f"{test_name}: {status} {message}")

    return tests

test_configuration()
```

### Community Support

1. **GitHub Issues**: [Create an issue](https://github.com/sentient-agi/OpenDeepSearch/issues)
2. **Discord**: [Join the community](https://discord.gg/sentientfoundation)
3. **Documentation**: Check other guides in the `docs/` directory

### Common Error Patterns

| Error Pattern | Likely Cause | Quick Fix |
|---------------|--------------|-----------|
| `API key` errors | Missing/invalid keys | Check environment variables |
| `Model not found` | Wrong model name | Use correct provider format |
| `Connection` errors | Network/provider issues | Check internet, try different provider |
| `Memory` errors | Large models/results | Use smaller models, fewer results |
| `Import` errors | Installation issues | Reinstall with `pip install -e .` |
| `Timeout` errors | Slow responses | Increase timeout, use faster config |

### Performance Benchmarks

Use these benchmarks to validate your setup:

```python
import time

def benchmark_search(search_tool, queries):
    """Benchmark search performance"""
    results = []

    for query in queries:
        start_time = time.time()
        try:
            result = search_tool.forward(query)
            duration = time.time() - start_time
            results.append({
                "query": query,
                "duration": duration,
                "success": True,
                "length": len(result)
            })
        except Exception as e:
            duration = time.time() - start_time
            results.append({
                "query": query,
                "duration": duration,
                "success": False,
                "error": str(e)
            })

    # Print summary
    successful = [r for r in results if r["success"]]
    if successful:
        avg_time = sum(r["duration"] for r in successful) / len(successful)
        avg_length = sum(r["length"] for r in successful) / len(successful)
        print(f"Average response time: {avg_time:.1f}s")
        print(f"Average response length: {avg_length:.0f} chars")
        print(f"Success rate: {len(successful)}/{len(results)}")

    return results

# Test queries
test_queries = [
    "What is Python?",
    "Latest AI developments 2024",
    "How to install Docker?"
]

search_tool = OpenDeepSearchTool()
benchmark_search(search_tool, test_queries)
```

Remember to always test your configuration with simple queries before attempting complex searches!