import asyncio
from crawl4ai import *

async def main():
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(
            url="https://daxue.hao86.com/%E5%8C%97%E4%BA%AC%E6%9E%97%E4%B8%9A%E5%A4%A7%E5%AD%A6/",
        )
        print(type(result.markdown))
        print(result.markdown.split("国内外大学信息查询")[1].split("专业分数线")[0])

if __name__ == "__main__":
    asyncio.run(main())
    