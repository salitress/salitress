#!/usr/bin/env python3
"""Publishes yesterday's honeypot numbers as a small JSON file.

This one does not run on GitHub: it runs on the server, next to
Elasticsearch, from cron. The README build then reads the file from
https://adriansalas.tech/proyectos/honeypot/stats.json once a day.

    ES_URL=https://localhost:9200 ES_API_KEY=... \
        python3 honeypot_stats.py /var/www/site/proyectos/honeypot/stats.json

    # crontab: a few minutes before the README refresh (05:23 UTC)
    5 5 * * *  ES_URL=... ES_API_KEY=... python3 /opt/honeypot_stats.py /var/www/.../stats.json

Only totals leave the server: counts, countries and the usernames tried
most often. No IP addresses, no passwords, no session contents.

Standard library only. The index and field names below match my cluster:
Filebeat ships Cowrie's own fields and the ingest pipeline puts the location
under `geo`. Change them to match yours (text fields need their `.keyword`
sub-field for terms).
"""
import base64
import datetime as dt
import json
import os
import ssl
import sys
import tempfile
import urllib.request

ES_URL = os.environ.get("ES_URL", "https://localhost:9200")
INDEX = os.environ.get("ES_INDEX", "filebeat-*")
HOURS = int(os.environ.get("HOURS", "24"))

TIME = "@timestamp"
EVENT = "eventid"
SOURCE_IP = "src_ip"
USERNAME = "username"
COUNTRY_CODE = "geo.country_iso_code"
COUNTRY_NAME = "geo.country_name"
LOCATION = "geo.location"  # a geo_point

QUERY = {
    "size": 0,
    "query": {"range": {TIME: {"gte": f"now-{HOURS}h"}}},
    "aggs": {
        "sources": {"cardinality": {"field": SOURCE_IP}},
        "connections": {
            "filter": {"term": {EVENT: "cowrie.session.connect"}},
            "aggs": {"countries": {
                "terms": {"field": COUNTRY_CODE, "size": 8},
                "aggs": {"name": {"terms": {"field": COUNTRY_NAME, "size": 1}},
                         "centre": {"geo_centroid": {"field": LOCATION}}},
            }},
        },
        "logins": {
            "filter": {"terms": {EVENT: ["cowrie.login.failed", "cowrie.login.success"]}},
            "aggs": {"usernames": {"terms": {"field": USERNAME, "size": 5}}},
        },
    },
}


def search() -> dict:
    headers = {"Content-Type": "application/json"}
    if os.environ.get("ES_API_KEY"):
        headers["Authorization"] = "ApiKey " + os.environ["ES_API_KEY"]
    elif os.environ.get("ES_USER"):
        pair = f'{os.environ["ES_USER"]}:{os.environ.get("ES_PASS", "")}'.encode()
        headers["Authorization"] = "Basic " + base64.b64encode(pair).decode()
    context = ssl.create_default_context(cafile=os.environ.get("ES_CA") or None)
    req = urllib.request.Request(f"{ES_URL}/{INDEX}/_search", json.dumps(QUERY).encode(), headers)
    with urllib.request.urlopen(req, timeout=30, context=context) as r:
        return json.loads(r.read())["aggregations"]


def summarise(aggs: dict) -> dict:
    countries = []
    for bucket in aggs["connections"]["countries"]["buckets"]:
        names = bucket["name"]["buckets"]
        centre = bucket["centre"].get("location")
        item = {"code": bucket["key"], "name": names[0]["key"] if names else bucket["key"],
                "count": bucket["doc_count"]}
        if centre:
            item["lat"], item["lon"] = round(centre["lat"], 2), round(centre["lon"], 2)
        countries.append(item)
    return {
        "generated_at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "window_hours": HOURS,
        "connections": aggs["connections"]["doc_count"],
        "unique_sources": aggs["sources"]["value"],
        "login_attempts": aggs["logins"]["doc_count"],
        "countries": countries,
        "usernames": [{"name": b["key"], "count": b["doc_count"]}
                      for b in aggs["logins"]["usernames"]["buckets"]],
    }


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    target = sys.argv[1]
    stats = summarise(search())
    # write next to the target, then swap: a reader never sees half a file
    folder = os.path.dirname(os.path.abspath(target))
    with tempfile.NamedTemporaryFile("w", dir=folder, delete=False, encoding="utf-8") as tmp:
        json.dump(stats, tmp, ensure_ascii=False, indent=1)
    os.chmod(tmp.name, 0o644)
    os.replace(tmp.name, target)
    print(f'{stats["connections"]} connections from {stats["unique_sources"]} sources -> {target}')


if __name__ == "__main__":
    main()
