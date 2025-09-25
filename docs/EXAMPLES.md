# 💡 Usage Examples

This document provides comprehensive examples of using OpenDeepSearch in various scenarios.

## Table of Contents

- [Basic Usage](#basic-usage)
- [Research & Academic](#research--academic)
- [Business Intelligence](#business-intelligence)
- [Technical Documentation](#technical-documentation)
- [Creative Applications](#creative-applications)
- [Integration Examples](#integration-examples)

## Basic Usage

### Simple Search Query

```python
from opendeepsearch import OpenDeepSearchTool
import os

# Basic setup
os.environ["SERPER_API_KEY"] = "your-api-key"
os.environ["OPENAI_API_KEY"] = "your-api-key"

search_tool = OpenDeepSearchTool()

# Simple search
result = search_tool.forward("What is the latest news about OpenAI?")
print(result)
```

### Multi-hop Query

```python
# Complex query requiring multiple steps
query = """
Find the current market cap of Tesla and compare it with the
market cap of Tesla 2 years ago. What factors contributed to the change?
"""

search_tool = OpenDeepSearchTool(
    model_name="gpt-4o",
    mode="pro"  # Use deep search for complex queries
)

result = search_tool.forward(query)
print(result)
```

## Research & Academic

### Literature Review

```python
# Academic research setup
search_tool = OpenDeepSearchTool(
    model_name="claude-3-sonnet-20240229",
    mode="pro",
    reranker="jina",
    max_results=10
)

# Research query
query = """
Find recent papers (2023-2024) about transformer attention mechanisms
and their computational efficiency improvements. Summarize the key findings
and methodologies from at least 5 different papers.
"""

result = search_tool.forward(query)
print(result)
```

### Fact Checking

```python
# Fact-checking configuration
search_tool = OpenDeepSearchTool(
    model_name="gpt-4o",
    mode="pro",
    reranker="jina"
)

claims_to_verify = [
    "The human brain has 86 billion neurons",
    "Honey never spoils",
    "The Great Wall of China is visible from space"
]

for claim in claims_to_verify:
    query = f"Verify this claim with recent scientific evidence: {claim}"
    result = search_tool.forward(query)
    print(f"Claim: {claim}")
    print(f"Verification: {result}\n")
```

### Comparative Analysis

```python
# Compare different research approaches
query = """
Compare the effectiveness of different COVID-19 vaccines (mRNA vs viral vector vs protein subunit)
based on peer-reviewed studies from 2023-2024. Include data on efficacy rates,
side effects, and real-world effectiveness.
"""

search_tool = OpenDeepSearchTool(
    model_name="gpt-4o",
    mode="pro",
    max_results=15
)

result = search_tool.forward(query)
print(result)
```

## Business Intelligence

### Market Research

```python
# Market analysis setup
search_tool = OpenDeepSearchTool(
    model_name="claude-3-sonnet-20240229",
    mode="pro"
)

# Comprehensive market analysis
query = """
Analyze the electric vehicle charging infrastructure market in Europe for 2024.
Include: market size, key players, growth projections, government policies,
and challenges facing the industry.
"""

result = search_tool.forward(query)
print(result)
```

### Competitor Analysis

```python
# Track competitors
companies = ["Tesla", "BYD", "Volkswagen ID series"]

for company in companies:
    query = f"""
    What are {company}'s latest strategic moves in the EV market?
    Include recent partnerships, product launches, and market expansion plans.
    """

    result = search_tool.forward(query)
    print(f"=== {company} Analysis ===")
    print(result)
    print("\n" + "="*50 + "\n")
```

### Industry Trends

```python
# Trend analysis
search_tool = OpenDeepSearchTool(
    model_name="gpt-4o-mini",
    mode="default",
    max_results=8
)

industries = [
    "artificial intelligence in healthcare",
    "renewable energy storage solutions",
    "fintech innovations in 2024"
]

trend_analysis = {}
for industry in industries:
    query = f"""
    What are the top 5 trends in {industry} for 2024?
    Include market data, key innovations, and future outlook.
    """

    trend_analysis[industry] = search_tool.forward(query)

# Print consolidated report
for industry, analysis in trend_analysis.items():
    print(f"\n{'='*60}")
    print(f"TREND ANALYSIS: {industry.upper()}")
    print(f"{'='*60}")
    print(analysis)
```

## Technical Documentation

### API Documentation Search

```python
# Find specific API information
search_tool = OpenDeepSearchTool(
    model_name="gpt-4o-mini",
    mode="default"
)

# Search for specific technical information
query = """
How do I implement OAuth 2.0 authentication with Google APIs in Python?
Provide code examples and explain the complete flow including token refresh.
"""

result = search_tool.forward(query)
print(result)
```

### Technology Comparison

```python
# Compare technologies
query = """
Compare React, Vue.js, and Angular for building large-scale web applications in 2024.
Consider: performance, learning curve, ecosystem, enterprise adoption, and recent updates.
Provide specific examples and benchmarks where available.
"""

search_tool = OpenDeepSearchTool(
    model_name="claude-3-sonnet-20240229",
    mode="pro",
    max_results=12
)

result = search_tool.forward(query)
print(result)
```

### Best Practices Research

```python
# Find current best practices
query = """
What are the current best practices for Kubernetes security in 2024?
Include RBAC configuration, network policies, secrets management,
and container security scanning. Provide practical implementation examples.
"""

result = search_tool.forward(query)
print(result)
```

## Creative Applications

### Content Ideas Generation

```python
# Content creation assistant
search_tool = OpenDeepSearchTool(
    model_name="gpt-4o-mini",
    mode="default"
)

topic = "sustainable living"
query = f"""
Find trending topics and recent developments related to {topic}.
What are people currently discussing? What new innovations or
studies have emerged recently? Suggest 10 engaging content ideas.
"""

result = search_tool.forward(query)
print(result)
```

### Travel Planning

```python
# Comprehensive travel research
destination = "Japan"
travel_dates = "April 2024"

query = f"""
Plan a 2-week trip to {destination} in {travel_dates}.
Find current travel requirements, weather conditions, cultural events,
must-visit places, local transportation tips, and budget estimates.
Include recent traveler reviews and recommendations.
"""

search_tool = OpenDeepSearchTool(
    model_name="gpt-4o",
    mode="pro",
    max_results=15
)

result = search_tool.forward(query)
print(result)
```

## Integration Examples

### With SmolAgents

```python
from smolagents import CodeAgent, ReactCodeAgent, tool
from opendeepsearch import OpenDeepSearchTool

# Create search tool
search_tool = OpenDeepSearchTool(
    model_name="gpt-4o-mini",
    reranker="jina"
)

# Create agent with search capability
agent = ReactCodeAgent(
    tools=[search_tool],
    model="gpt-4o-mini"
)

# Use the agent
result = agent.run("""
Search for the latest Python web frameworks released in 2024
and create a comparison table with their key features.
""")
print(result)
```

### Custom Tool Integration

```python
from smolagents import tool

@tool
def enhanced_search(query: str, mode: str = "default") -> str:
    """
    Enhanced search with custom processing

    Args:
        query: The search query
        mode: Search mode ('default' or 'pro')
    """
    search_tool = OpenDeepSearchTool(
        model_name="gpt-4o-mini",
        mode=mode,
        reranker="jina"
    )

    # Custom preprocessing
    enhanced_query = f"Latest 2024 information about: {query}"

    # Get search results
    result = search_tool.forward(enhanced_query)

    # Custom postprocessing
    processed_result = f"🔍 Search Results for '{query}':\n\n{result}"

    return processed_result

# Use the custom tool
result = enhanced_search("machine learning interpretability", mode="pro")
print(result)
```

### Batch Processing

```python
import asyncio
from concurrent.futures import ThreadPoolExecutor

class BatchSearchProcessor:
    def __init__(self, max_workers=3):
        self.search_tool = OpenDeepSearchTool(
            model_name="gpt-4o-mini",
            mode="default"
        )
        self.max_workers = max_workers

    def search_single(self, query):
        """Process a single search query"""
        try:
            result = self.search_tool.forward(query)
            return {"query": query, "result": result, "status": "success"}
        except Exception as e:
            return {"query": query, "error": str(e), "status": "error"}

    def search_batch(self, queries):
        """Process multiple queries in parallel"""
        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            futures = [executor.submit(self.search_single, query) for query in queries]
            results = [future.result() for future in futures]

        return results

# Usage example
processor = BatchSearchProcessor(max_workers=2)

queries = [
    "Latest AI breakthroughs in 2024",
    "Climate change impact on agriculture",
    "Quantum computing commercial applications",
    "Space exploration missions planned for 2025"
]

results = processor.search_batch(queries)

for result in results:
    if result["status"] == "success":
        print(f"Query: {result['query']}")
        print(f"Result: {result['result'][:200]}...\n")
    else:
        print(f"Error with query '{result['query']}': {result['error']}\n")
```

### With LangChain

```python
from langchain.tools import BaseTool
from langchain.agents import initialize_agent, AgentType
from langchain.llms import OpenAI

class OpenDeepSearchLangChainTool(BaseTool):
    name = "OpenDeepSearch"
    description = "Use this tool for comprehensive web search and information retrieval"

    def __init__(self):
        super().__init__()
        self.search_tool = OpenDeepSearchTool(
            model_name="gpt-4o-mini",
            mode="pro"
        )

    def _run(self, query: str) -> str:
        """Execute the search"""
        return self.search_tool.forward(query)

    async def _arun(self, query: str) -> str:
        """Async version"""
        return self._run(query)

# Create LangChain agent with OpenDeepSearch
llm = OpenAI(temperature=0)
tools = [OpenDeepSearchLangChainTool()]

agent = initialize_agent(
    tools,
    llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)

# Use the agent
result = agent.run("Find recent developments in renewable energy storage and summarize the key innovations")
print(result)
```

## Configuration Templates

### Research Configuration

```python
# Optimized for academic research
RESEARCH_CONFIG = {
    "model_name": "gpt-4o",
    "mode": "pro",
    "reranker": "jina",
    "max_results": 12,
    "search_provider": "serper"  # Reliable for academic sources
}

search_tool = OpenDeepSearchTool(**RESEARCH_CONFIG)
```

### Business Intelligence Configuration

```python
# Optimized for business analysis
BUSINESS_CONFIG = {
    "model_name": "claude-3-sonnet-20240229",
    "mode": "pro",
    "reranker": "jina",
    "max_results": 10,
    "search_provider": "serper"
}

search_tool = OpenDeepSearchTool(**BUSINESS_CONFIG)
```

### Quick Search Configuration

```python
# Optimized for speed
QUICK_CONFIG = {
    "model_name": "gpt-3.5-turbo",
    "mode": "default",
    "reranker": None,
    "max_results": 5,
    "search_provider": "serper"
}

search_tool = OpenDeepSearchTool(**QUICK_CONFIG)
```

## Error Handling Examples

```python
import logging
from opendeepsearch import OpenDeepSearchTool

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def safe_search(query, max_retries=3):
    """Search with error handling and retries"""
    search_tool = OpenDeepSearchTool(
        model_name="gpt-4o-mini",
        mode="default"
    )

    for attempt in range(max_retries):
        try:
            result = search_tool.forward(query)
            logger.info(f"Search successful on attempt {attempt + 1}")
            return result

        except Exception as e:
            logger.warning(f"Attempt {attempt + 1} failed: {str(e)}")
            if attempt == max_retries - 1:
                logger.error(f"All {max_retries} attempts failed for query: {query}")
                return f"Search failed after {max_retries} attempts: {str(e)}"

            # Wait before retrying
            import time
            time.sleep(2 ** attempt)  # Exponential backoff

# Usage
result = safe_search("Latest developments in quantum computing")
print(result)
```

These examples demonstrate the versatility and power of OpenDeepSearch across different use cases. Adapt the configurations and approaches based on your specific requirements for optimal results.