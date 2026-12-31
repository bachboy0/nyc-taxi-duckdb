"""NYC TLC公式データをBronze層へ取得する。再実行しても同じ結果になる。"""
import pathlib
import urllib.request

MONTH = "2026-10"
BASE = "https://d37ci6vzurychx.cloudfront.net"
FILES = {
    f"yellow_tripdata_{MONTH}.parquet": f"{BASE}/trip-data/yellow_tripdata_{MONTH}.parquet",
    "taxi_zone_lookup.csv": f"{BASE}/misc/taxi_zone_lookup.csv",
}

def main() -> None:
    bronze = pathlib.Path(__file__).resolve().parent.parent / "data" / "bronze"
    bronze.mkdir(parents=True, exist_ok=True)
    for name, url in FILES.items():
        dest = bronze / name
        print(f"fetch {url} -> {dest}")
        urllib.request.urlretrieve(url, dest)
        print(f"  {dest.stat().st_size:,} bytes")

if __name__ == "__main__":
    main()
