from fastapi import APIRouter, HTTPException
from rtt_scraper import scrape_rtt, RTT_SOURCES

router = APIRouter(prefix="/news", tags=["News"])



#  Helper — avoids repeating try/except everywhere

def _fetch(source_key: str) -> list[dict]:
    try:
        url, pages, desc_class = RTT_SOURCES[source_key]
        return scrape_rtt(url, pages, desc_class)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Scraping failed: {str(e)}")



#  Individual endpoints

@router.post("/commodities")
def get_commodities():
    return _fetch("commodities")


@router.post("/asian-commentary")
def get_asian_commentary():
    return _fetch("asian_commentary")


@router.post("/european-commentary")
def get_european_commentary():
    return _fetch("european_commentary")


@router.post("/us-commentary")
def get_us_commentary():
    return _fetch("us_commentary")


@router.post("/us-treasury-markets")
def get_us_treasury_markets():
    return _fetch("us_treasury_markets")


@router.post("/indian-commentary")
def get_indian_commentary():
    return _fetch("indian_commentary")


@router.post("/forex-commentary")
def get_forex_commentary():
    return _fetch("forex_commentary")


@router.post("/canadian-commentary")
def get_canadian_commentary():
    return _fetch("canadian_commentary")


@router.post("/market-analysis")
def get_market_analysis():
    return _fetch("market_analysis")



# scrape everything at once

# @router.post("/all")
# def get_all_news():
#     results = {}
#     for key in RTT_SOURCES:
#         try:
#             url, pages = RTT_SOURCES[key]
#             results[key] = scrape_rtt(url, pages)
#         except Exception as e:
#             results[key] = {"error": str(e)}
#     return results