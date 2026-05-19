"""
Contains the BasicWebScraper class for basic web scraping functionality.
"""

from dataclasses import dataclass
from typing import Optional
from crawl4ai import AsyncWebCrawler, BrowserConfig, CrawlerRunConfig, CacheMode
from crawl4ai.markdown_generation_strategy import DefaultMarkdownGenerator
from crawl4ai.content_filter_strategy import PruningContentFilter

from opendeepsearch.context_scraping.extraction_result import ExtractionResult
from crawl4ai.extraction_strategy import ExtractionStrategy

@dataclass
class ExtractionConfig:
    """Configuration for extraction strategies"""
    name: str
    strategy: ExtractionStrategy 

class BasicWebScraper:
    """Basic web scraper implementation"""
    def __init__(self, browser_config: Optional[BrowserConfig] = None):
        self.browser_config = browser_config or BrowserConfig(headless=True, verbose=True)
        
    def _create_crawler_config(self) -> CrawlerRunConfig:
        """Creates default crawler configuration"""
        return CrawlerRunConfig(
            cache_mode=CacheMode.BYPASS,
            markdown_generator=DefaultMarkdownGenerator(
                content_filter=PruningContentFilter()
            )
        )

    async def extract(self, extraction_config: ExtractionConfig, url: str) -> ExtractionResult:
        """Performs extraction using specified strategy"""
        try:
            config = self._create_crawler_config()
            config.extraction_strategy = extraction_config.strategy

            async with AsyncWebCrawler(config=self.browser_config) as crawler:
                result = await crawler.arun(url=url, config=config)

            extraction_result = ExtractionResult(
                name=extraction_config.name,
                success=result.success,
                content=result.extracted_content
            )

            # ``result.markdown`` is a ``MarkdownGenerationResult`` on
            # crawl4ai >= 0.5; older builds exposed the same payload as
            # ``markdown_v2``. Prefer the new attribute and fall back so
            # this scraper keeps working on either version.
            markdown_obj = getattr(result, 'markdown', None) or getattr(result, 'markdown_v2', None)
            if result.success and markdown_obj is not None:
                raw_markdown = getattr(markdown_obj, 'raw_markdown', '') or ''
                citations_markdown = getattr(markdown_obj, 'markdown_with_citations', '') or ''
                extraction_result.raw_markdown_length = len(raw_markdown)
                extraction_result.citations_markdown_length = len(citations_markdown)

            return extraction_result

        except Exception as e:
            return ExtractionResult(
                name=extraction_config.name,
                success=False,
                error=str(e)
            ) 