# 🔧 Detailed Setup Guide

This guide provides comprehensive setup instructions for OpenDeepSearch, covering different environments and use cases.

## Table of Contents

- [Prerequisites](#prerequisites)
- [Environment Setup](#environment-setup)
- [Provider Configuration](#provider-configuration)
- [Advanced Configuration](#advanced-configuration)
- [Troubleshooting](#troubleshooting)

## Prerequisites

### System Requirements

- **Python**: 3.8 or higher
- **PyTorch**: Required for embedding models
- **Memory**: At least 4GB RAM (8GB+ recommended for local models)
- **Disk Space**: 2GB+ for model downloads

### Platform Support

- ✅ Linux (Ubuntu 20.04+, CentOS 8+)
- ✅ macOS (10.15+)
- ✅ Windows 10/11 (with WSL2 recommended)

## Environment Setup

### Option 1: Using pip (Recommended for most users)

```bash
# Create a virtual environment
python -m venv ods-env
source ods-env/bin/activate  # On Windows: ods-env\Scripts\activate

# Install OpenDeepSearch
pip install -e .
pip install -r requirements.txt

# Verify installation
python -c "from opendeepsearch import OpenDeepSearchTool; print('Installation successful!')"
```

### Option 2: Using uv (Fastest installation)

```bash
# Install uv if not already installed
curl -LsSf https://astral.sh/uv/install.sh | sh

# Create environment and install
uv venv ods-env
source ods-env/bin/activate  # On Windows: ods-env\Scripts\activate
uv pip install -e .
uv pip install -r requirements.txt
```

### Option 3: Using PDM (For development)

```bash
# Install PDM
curl -sSL https://raw.githubusercontent.com/pdm-project/pdm/main/install-pdm.py | python3 -

# Initialize and install
pdm install
eval "$(pdm venv activate)"
```

## Provider Configuration

### Search Providers

#### Serper.dev (Recommended for beginners)

1. **Sign up**: Visit [serper.dev](https://serper.dev)
2. **Get API Key**: Copy your API key from the dashboard
3. **Set Environment Variable**:

```bash
export SERPER_API_KEY='your-serper-api-key-here'
```

**Pros**: Free 2500 credits, easy setup, reliable
**Cons**: Limited to free tier credits

#### SearXNG (Self-hosted)

1. **Deploy SearXNG**: Use Docker or manual installation
2. **Configure Instance**:

```bash
export SEARXNG_INSTANCE_URL='https://your-searxng-instance.com'
export SEARXNG_API_KEY='your-api-key-here'  # Optional
```

**Example SearXNG Docker setup**:
```bash
docker run -d --name searxng -p 8080:8080 searxng/searxng
export SEARXNG_INSTANCE_URL='http://localhost:8080'
```

**Pros**: Free, private, customizable
**Cons**: Requires setup and maintenance

### LLM Providers

#### OpenAI

```bash
export OPENAI_API_KEY='your-openai-api-key-here'
```

**Recommended models**:
- `gpt-4o-mini`: Cost-effective for most tasks
- `gpt-4o`: Best performance for complex queries
- `gpt-3.5-turbo`: Fastest, good for simple searches

#### Anthropic Claude

```bash
export ANTHROPIC_API_KEY='your-anthropic-api-key-here'
```

**Recommended models**:
- `claude-3-haiku-20240307`: Fast and cost-effective
- `claude-3-sonnet-20240229`: Balanced performance
- `claude-3-opus-20240229`: Best for complex reasoning

#### Google Gemini

```bash
export GOOGLE_API_KEY='your-google-api-key-here'
```

**Recommended models**:
- `gemini-1.5-flash`: Fast and efficient
- `gemini-1.5-pro`: Best performance

#### OpenRouter (Access to multiple models)

```bash
export OPENROUTER_API_KEY='your-openrouter-api-key-here'
```

**Popular models**:
- `openrouter/google/gemini-2.0-flash-001`: Latest Gemini
- `openrouter/anthropic/claude-3.5-sonnet`: Claude access
- `openrouter/meta-llama/llama-3.1-70b-instruct`: Open source option

#### Local Models (Ollama)

```bash
# Install Ollama
curl -fsSL https://ollama.com/install.sh | sh

# Pull a model
ollama pull llama3.1:8b

# Configure for OpenDeepSearch
export OLLAMA_BASE_URL='http://localhost:11434'
```

### Reranking Models

#### Jina AI (Cloud-based)

```bash
export JINA_API_KEY='your-jina-api-key-here'
```

**Usage**:
```python
search_agent = OpenDeepSearchTool(reranker="jina")
```

#### Infinity Embeddings (Self-hosted)

```bash
# Install Infinity
pip install infinity-emb[all]

# Start server with a model
infinity_emb v2 --model-id Alibaba-NLP/gte-Qwen2-7B-instruct

# Configure endpoint
export INFINITY_API_BASE='http://localhost:7997'
```

**Usage**:
```python
search_agent = OpenDeepSearchTool(
    reranker="infinity",
    reranker_model="Alibaba-NLP/gte-Qwen2-7B-instruct"
)
```

## Advanced Configuration

### Model-Specific Settings

Set different models for different tasks:

```bash
# General fallback model
export LITELLM_MODEL_ID='openrouter/google/gemini-2.0-flash-001'

# Task-specific models
export LITELLM_SEARCH_MODEL_ID='gpt-4o-mini'  # Fast for search queries
export LITELLM_ORCHESTRATOR_MODEL_ID='claude-3-sonnet-20240229'  # Good reasoning
export LITELLM_EVAL_MODEL_ID='gpt-4o'  # Best for evaluation
```

### Performance Tuning

#### Memory Optimization

```python
# For low-memory environments
search_agent = OpenDeepSearchTool(
    model_name="gpt-3.5-turbo",  # Smaller model
    max_results=5,  # Fewer results
    reranker=None  # Disable reranking
)
```

#### Speed Optimization

```python
# For fastest responses
search_agent = OpenDeepSearchTool(
    model_name="gpt-3.5-turbo",
    mode="default",  # Use default mode (faster than pro)
    max_results=3
)
```

#### Quality Optimization

```python
# For best results
search_agent = OpenDeepSearchTool(
    model_name="gpt-4o",
    mode="pro",  # Deep search mode
    max_results=10,
    reranker="jina"
)
```

### Custom Configuration Files

Create a `.env` file for persistent settings:

```bash
# .env file
SERPER_API_KEY=your-serper-api-key
OPENAI_API_KEY=your-openai-api-key
JINA_API_KEY=your-jina-api-key
LITELLM_MODEL_ID=gpt-4o-mini
```

Load in Python:
```python
from dotenv import load_dotenv
load_dotenv()
```

## Troubleshooting

### Common Issues

#### 1. Import Error

**Error**: `ModuleNotFoundError: No module named 'opendeepsearch'`

**Solution**:
```bash
pip install -e .
# or
python setup.py develop
```

#### 2. API Key Not Found

**Error**: `API key not found for provider`

**Solution**:
```bash
# Check if environment variable is set
echo $OPENAI_API_KEY

# Set it if missing
export OPENAI_API_KEY='your-key-here'
```

#### 3. Model Not Found

**Error**: `Model not found` or `Invalid model name`

**Solution**: Use the correct model naming format:
```python
# Correct formats
"gpt-4o-mini"  # OpenAI
"claude-3-sonnet-20240229"  # Anthropic
"openrouter/google/gemini-2.0-flash-001"  # OpenRouter
```

#### 4. Reranker Issues

**Error**: Reranking fails or returns poor results

**Solutions**:
```python
# Disable reranking temporarily
search_agent = OpenDeepSearchTool(reranker=None)

# Or try a different reranker
search_agent = OpenDeepSearchTool(reranker="infinity")
```

#### 5. Memory Issues

**Error**: `CUDA out of memory` or system hangs

**Solutions**:
```python
# Use smaller models
search_agent = OpenDeepSearchTool(
    model_name="gpt-3.5-turbo",
    reranker=None
)

# Reduce batch size
search_agent.max_results = 3
```

### Getting Help

1. **Check the logs**: Enable debug mode for detailed error information
2. **Community**: Join our [Discord](https://discord.gg/sentientfoundation)
3. **Issues**: Create an issue on [GitHub](https://github.com/sentient-agi/OpenDeepSearch/issues)

### Performance Benchmarks

| Configuration | Speed | Quality | Cost | Use Case |
|---------------|-------|---------|------|----------|
| gpt-3.5-turbo + default | ⚡⚡⚡ | ⭐⭐ | 💰 | Quick searches |
| gpt-4o-mini + default | ⚡⚡ | ⭐⭐⭐ | 💰💰 | Balanced |
| gpt-4o + pro + jina | ⚡ | ⭐⭐⭐⭐⭐ | 💰💰💰 | Research tasks |
| claude-3-sonnet + pro | ⚡ | ⭐⭐⭐⭐ | 💰💰💰 | Complex reasoning |

Legend: ⚡ = Speed, ⭐ = Quality, 💰 = Cost per query