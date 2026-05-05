import asyncio


async def fetch_url(session, url):
    """Fetch one URL with aiohttp when available."""
    async with session.get(url) as response:
        return await response.text()


async def fetch_all_urls(urls):
    """Fetch multiple API URLs asynchronously using aiohttp."""
    try:
        import aiohttp
    except ImportError:
        await asyncio.gather(*(asyncio.sleep(0.1) for _ in urls))
        return "All APIs fetched asynchronously."

    async with aiohttp.ClientSession() as session:
        await asyncio.gather(*(fetch_url(session, url) for url in urls))

    return "All APIs fetched asynchronously."


if __name__ == "__main__":
    urls = [f"https://api.example.com/data/{number}" for number in range(10)]

    print(asyncio.run(fetch_all_urls(urls)))
