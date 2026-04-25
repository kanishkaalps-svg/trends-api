from fastapi import FastAPI
from pytrends.request import TrendReq

app = FastAPI()

@app.get("/trends")
def get_trends(keyword: str):
    pytrends = TrendReq(hl='en-IN', tz=330)
    pytrends.build_payload([keyword], timeframe='now 7-d')

    related = pytrends.related_queries()

    rising = related[keyword]["rising"] if related[keyword]["rising"] is not None else []
    top = related[keyword]["top"] if related[keyword]["top"] is not None else []

    return {
        "keyword": keyword,
        "rising_queries": rising.to_dict(orient="records") if hasattr(rising, "to_dict") else [],
        "top_queries": top.to_dict(orient="records") if hasattr(top, "to_dict") else []
    }
