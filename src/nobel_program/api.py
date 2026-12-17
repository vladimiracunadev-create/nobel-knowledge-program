"""Cliente sin dependencias para NobelPrize.org API 2.1."""
import json
import time
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

BASE = "https://api.nobelprize.org/2.1"


def get_page(endpoint, limit, offset, tries=3, timeout=25):
    url = f"{BASE}/{endpoint}?{urlencode({'limit': limit, 'offset': offset, 'format': 'json'})}"
    last = None
    for attempt in range(tries):
        try:
            req = Request(url, headers={"User-Agent": "nobel-knowledge-program/0.1 (educational research)", "Accept": "application/json"})
            with urlopen(req, timeout=timeout) as f:  # nosec B310 - BASE es una constante https
                payload = json.load(f)
            if not isinstance(payload, dict) or not isinstance(payload.get(endpoint), list):
                raise ValueError(f"Respuesta inesperada de {endpoint}: faltan objetos")
            return payload
        except (HTTPError, URLError, TimeoutError, ValueError) as e:
            last = e
            if attempt < tries - 1:
                time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"No se pudo consultar API oficial ({url}): {last}")


def fetch_all(endpoint, limit=100):
    if endpoint not in {"laureates", "nobelPrizes"}:
        raise ValueError("Endpoint no permitido")
    offset = 0
    records = []
    fingerprints = set()
    while True:
        payload = get_page(endpoint, limit=limit, offset=offset)
        batch = payload[endpoint]
        if not batch:
            break
        fingerprint = (str(batch[0].get("id", batch[0].get("awardYear"))), len(batch), offset)
        if fingerprint in fingerprints:
            raise RuntimeError("Paginación repetida")
        fingerprints.add(fingerprint)
        records.extend(batch)
        offset += len(batch)
        meta = payload.get("meta") or {}
        total = meta.get("total")
        if total is None:
            total = meta.get("count") if isinstance(meta.get("count"), int) and meta.get("count") > limit else None
        if len(batch) < limit or (isinstance(total, int) and offset >= total):
            break
    return records
