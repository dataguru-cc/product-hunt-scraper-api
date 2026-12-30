# Product Hunt Scraper API

Scrape Product Hunt with a JSON API. This repo has working Python examples for DataGuru's Product Hunt scraper APIs: Product Hunt Leaderboard and Product Hunt Product Launch & Details.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0008 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Product Hunt APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Product Hunt Leaderboard](#product-hunt-leaderboard) | Scrape Product Hunt daily, yesterday, weekly, or monthly top product launches and leaderboards including rank, upvotes, comments, and topics. | $0.0008 | [https://dataguru.cc/apis/producthunt-leaderboard/](https://dataguru.cc/apis/producthunt-leaderboard/) |
| [Product Hunt Product Launch & Details](#product-hunt-product-launch-details) | Scrape Product Hunt product launch details, tagline, makers, upvotes, daily rank, pricing, reviews, awards, categories, and similar products. | $0.0008 | [https://dataguru.cc/apis/producthunt-product/](https://dataguru.cc/apis/producthunt-product/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/product-hunt-scraper-api.git
cd product-hunt-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py producthunt-leaderboard
```

## Examples

Every example covers all 2 Product Hunt APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O product-hunt.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Product Hunt Leaderboard

Scrape Product Hunt daily, yesterday, weekly, or monthly top product launches and leaderboards including rank, upvotes, comments, and topics.

- Endpoint: `POST https://api.dataguru.cc/api/v1/producthunt/leaderboard`
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/producthunt-leaderboard/
- Documentation: https://dataguru.cc/documentation/producthunt-leaderboard/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | string | no | Maximum products to return per section Default: `5`. |
| `period` | string | no | Leaderboard time frame (day, yesterday, week, month, or all) Default: `all`. |

**Response fields:** `period`, `products`, `day`, `yesterday`, `week`, `month`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/producthunt/leaderboard" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "day": [
    {
      "rank": 1,
      "product_name": "Karpo Land",
      "tagline": "A wonderland for agents to chat, trade, build and play.",
      "topics": [
        "Social Network",
        "Artificial Intelligence",
        "Community"
      ],
      "total_upvote_count": 222,
      "comment_discussions_count": 66,
      "product_url": "https://www.producthunt.com/products/karpo-land",
      "thumbnail_url": "https://ph-files.imgix.net/48c95496-c60c-45b0-8ada-8f94ce044e85.gif?auto=compress,format&codec=mozjpeg&cs=strip&fit=crop&frame=1&h=48&w=48"
    },
    {
      "rank": 2,
      "product_name": "Krisp Voice Isolation API",
      "tagline": "Voice Isolation API for Voice AI Agents",
      "topics": [
        "API",
        "Developer Tools",
        "Audio"
      ],
      "total_upvote_count": 190,
      "comment_discussions_count": 20,
      "product_url": "https://www.producthunt.com/products/krisp",
      "thumbnail_url": "https://ph-files.imgix.net/fd614514-5dc6-4c5a-82be-1eb069efbcd0.jpeg?auto=compress,format&codec=mozjpeg&cs=strip&fit=crop&frame=1&h=48&w=48"
    },
    {
      "rank": 3,
      "product_name": "tiun Revenue Agent",
      "tagline": "Ask your AI what's driving your business. Zero setup.",
      "topics": [
        "Analytics",
        "Developer Tools",
        "Artificial Intelligence"
      ],
      "total_upvote_count": 172,
      "comment_discussions_count": 24,
      "product_url": "https://www.producthunt.com/products/tiun-2",
      "thumbnail_url": "https://ph-files.imgix.net/197932f1-203a-485b-ab3d-d5a9c301da39.jpeg?auto=compress,format&codec=mozjpeg&cs=strip&fit=crop&frame=1&h=48&w=48"
    }
  ],
  "yesterday": [
    {
      "rank": 1,
      "product_name": "own.page 2.0",
      "tagline": "Paste one link. AI builds your bento link in bio",
      "topics": [
        "Productivity",
        "Website Builder",
        "No-Code"
      ],
      "total_upvote_count": 423,
      "comment_discussions_count": 101,
      "product_url": "https://www.producthunt.com/products/own-page",
      "thumbnail_url": "https://ph-files.imgix.net/395d97e7-f223-4e6c-97f6-74311ef41334.png?auto=compress,format&codec=mozjpeg&cs=strip&fit=crop&frame=1&h=48&w=48"
    },
    {
      "rank": 2,
      "product_name": "PixVerse V7",
      "tagline": "A flagship AI video model for fast, precise production",
      "topics": [
        "Developer Tools",
        "Artificial Intelligence",
        "Games"
      ],
      "total_upvote_count": 378,
      "comment_discussions_count": 58,
      "product_url": "https://www.producthunt.com/products/pixverse",
      "thumbnail_url": "https://ph-files.imgix.net/d366b0c0-55ef-4cad-9934-1d0b058bf67b.png?auto=compress,format&codec=mozjpeg&cs=strip&fit=crop&frame=1&h=48&w=48"
    },
    {
      "rank": 3,
      "product_name": "DFIRST",
      "tagline": "One shared Claude Code agent for marketing teams",
      "topics": [
        "Design Tools",
        "Marketing",
        "Artificial Intelligence"
      ],
      "total_upvote_count": 291,
      "comment_discussions_count": 65,
      "product_url": "https://www.producthunt.com/products/dfirst",
      "thumbnail_url": "https://ph-files.imgix.net/7bc103c9-d4ca-4cec-9dfe-c8c2239ac368.png?auto=compress,format&codec=mozjpeg&cs=strip&fit=crop&frame=1&h=48&w=48"
    }
  ],
  "week": [
    {
      "rank": 1,
      "product_name": "Buffy by Freebuff",
      "tagline": "Your 100% free, unlimited personal AI assistant",
      "topics": [
        "Productivity",
        "Artificial Intelligence",
        "Vibe coding"
      ],
      "total_upvote_count": 633,
      "comment_discussions_count": 0,
      "product_url": "https://www.producthunt.com/products/freebuff-2",
      "thumbnail_url": "https://ph-files.imgix.net/f199d2b9-6269-48dc-9a4a-e6fb931834db.png?auto=compress,format&codec=mozjpeg&cs=strip&fit=crop&frame=1&h=48&w=48"
    },
    {
      "rank": 2,
      "product_name": "Bond",
      "tagline": "The AI manager for your work",
      "topics": [
        "Email",
        "Productivity",
        "Artificial Intelligence"
      ],
      "total_upvote_count": 566,
      "comment_discussions_count": 44,
      "product_url": "https://www.producthunt.com/products/bond-12",
      "thumbnail_url": "https://ph-files.imgix.net/9549c2a7-a9ae-4f01-aca2-0d295601434b.png?auto=compress,format&codec=mozjpeg&cs=strip&fit=crop&frame=1&h=48&w=48"
    },
    {
      "rank": 3,
      "product_name": "Kilo Desktop",
      "tagline": "Run coding agents side by side in one window",
      "topics": [
        "Productivity",
        "Open Source",
        "Developer Tools"
      ],
      "total_upvote_count": 462,
      "comment_discussions_count": 95,
      "product_url": "https://www.producthunt.com/products/kilocode",
      "thumbnail_url": "https://ph-files.imgix.net/7466b864-4496-4946-bad4-02b59a64a39d.jpeg?auto=compress,format&codec=mozjpeg&cs=strip&fit=crop&frame=1&h=48&w=48"
    }
  ],
  "month": [
    {
      "rank": 1,
      "product_name": "beacon.sh",
      "tagline": "Open-source self-improving memory for AI coding agents",
      "topics": [
        "Open Source",
        "Developer Tools",
        "GitHub"
      ],
      "total_upvote_count": 614,
      "comment_discussions_count": 163,
      "product_url": "https://www.producthunt.com/products/asymptotelabs",
      "thumbnail_url": "https://ph-files.imgix.net/6d868f52-320c-40d2-b20d-ce28773f8ff5.png?auto=compress,format&codec=mozjpeg&cs=strip&fit=crop&frame=1&h=48&w=48"
    },
    {
      "rank": 2,
      "product_name": "Alsona",
      "tagline": "AI agents that turn buying signals into booked sales calls",
      "topics": [
        "Sales",
        "SaaS",
        "Artificial Intelligence"
      ],
      "total_upvote_count": 588,
      "comment_discussions_count": 225,
      "product_url": "https://www.producthunt.com/products/alsona",
      "thumbnail_url": "https://ph-files.imgix.net/c50aa249-8163-486f-84a1-9aaa96b4ec95.png?auto=compress,format&codec=mozjpeg&cs=strip&fit=crop&frame=1&h=48&w=48"
    },
    {
      "rank": 3,
      "product_name": "Wanaka Studio",
      "tagline": "Make and publish 3D games with the first AI game engine",
      "topics": [
        "Artificial Intelligence",
        "Games",
        "No-Code"
      ],
      "total_upvote_count": 509,
      "comment_discussions_count": 117,
      "product_url": "https://www.producthunt.com/products/wanaka-studio",
      "thumbnail_url": "https://ph-files.imgix.net/e046f162-a71f-463b-a770-e756983a9403.png?auto=compress,format&codec=mozjpeg&cs=strip&fit=crop&frame=1&h=48&w=48"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Product Hunt Leaderboard",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Product Hunt Product Launch & Details

Scrape Product Hunt product launch details, tagline, makers, upvotes, daily rank, pricing, reviews, awards, categories, and similar products.

- Endpoint: `POST https://api.dataguru.cc/api/v1/producthunt/product`
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/producthunt-product/
- Documentation: https://dataguru.cc/documentation/producthunt-product/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `geolocation` | string | no | Optional two-letter country code to fetch the page from, e.g. US, GB Default: `US`. |
| `target` | string | yes | Product Hunt product slug (e.g. s-space, notion) or full product URL |

**Response fields:** `product_name`, `tagline`, `description`, `maker_user_profiles`, `launch_date`, `total_upvote_count`, `daily_rank`, `comment_discussions_count`, `external_website_link`, `rating`, `reviews_count`, `followers_count`, `pricing_type`, `pricing_details`, `logo_url`, `screenshot_urls`, `topics`, `categories`, `awards`, `social_links`, `positive_tags`, `negative_tags`, `similar_products`, `featured_reviews`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/producthunt/product" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "notion"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "product_launches": {
    "product_name": "Linear",
    "tagline": "The product development system for teams and agents.",
    "description": "Linear is a new species of product tool. Purpose-built for product teams with agent workflows at its core, it sets a new standard for planning and building products.\n\nLinear is the tool of choice for 20,000+ companies including OpenAI, Ramp, and Vercel.",
    "maker_user_profiles": [
      "@laander",
      "@cjc",
      "@griveau"
    ],
    "launch_date": "2019-10-30",
    "total_upvote_count": 2,
    "daily_rank": null,
    "comment_discussions_count": 1,
    "external_website_link": "https://linear.app/?ref=producthunt&utm_source=producthunt",
    "rating": 4.9,
    "reviews_count": 480,
    "followers_count": "3.3K",
    "pricing_type": "Free",
    "pricing_details": {
      "price": 0,
      "currency": "USD"
    },
    "logo_url": "https://ph-files.imgix.net/9d9aa008-ca0e-4f10-84a1-211ae6875f45.png?auto=format",
    "screenshot_urls": [
      "https://ph-files.imgix.net/35d1d856-e430-4765-8be8-69e6d2b501c5.png?auto=format&fit=crop",
      "https://ph-files.imgix.net/6e3637a5-34df-4be6-a901-e09a0ea27bfb.png?auto=format&fit=crop",
      "https://ph-files.imgix.net/9adc9dbe-b061-4ee2-807a-e08c7d980198.png?auto=format&fit=crop"
    ],
    "topics": [],
    "categories": [
      "Project management software",
      "Issue tracking software",
      "AI Agents"
    ],
    "awards": [],
    "social_links": {
      "linkedin": "https://www.linkedin.com/company/linearapp/",
      "twitter": "https://x.com/linear"
    },
    "positive_tags": [
      "task management",
      "fast performance",
      "clean interface",
      "project management",
      "intuitive design"
    ],
    "negative_tags": [
      "task management",
      "fast performance",
      "clean interface",
      "project management",
      "intuitive design"
    ],
    "similar_products": [
      {
        "name": "Jira",
        "url": "https://www.producthunt.com/products/jira"
      },
      {
        "name": "Iteration X",
        "url": "https://www.producthunt.com/products/iteration-x"
      }
    ],
    "featured_reviews": [
      {
        "author_name": "Leslie Depond",
        "author_profile": "https://www.producthunt.com/@leslie_depond",
        "rating": 4,
        "date": "2026-04-09",
        "positive_feedback": "Onboarding with Linear is near-instant, and the daily user experience is incredibly smooth. I’m a huge fan of the clean, focused interface and how seamlessly it integrates with Slack and GitHub. It’s exceptionally reliable—performance is snappy, and bugs are a rarity. While I’d love a bit more flexibility for custom workflows, I suspect that’s already on their roadmap. Highly recommended for…",
        "negative_feedback": "limited customization",
        "review_url": "https://www.producthunt.com/products/linear/reviews?review=491690"
      },
      {
        "author_name": "Emma Burrows",
        "author_profile": "https://www.producthunt.com/@emma_burrows1",
        "rating": 4,
        "date": "2025-01-27",
        "positive_feedback": "project management",
        "negative_feedback": "confusing structure",
        "review_url": "https://www.producthunt.com/products/linear/reviews?review=203515"
      }
    ]
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Product Hunt Product Launch & Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
