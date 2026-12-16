"""Download and unpack the official UCI Online Retail II workbook."""
from pathlib import Path
from urllib.request import urlretrieve
from zipfile import ZipFile
from src.config import RAW_DIR, RAW_XLSX, UCI_ZIP_URL


def download(force: bool = False) -> Path:
    if RAW_XLSX.exists() and not force:
        return RAW_XLSX
    archive = RAW_DIR / "online_retail_ii.zip"
    urlretrieve(UCI_ZIP_URL, archive)
    with ZipFile(archive) as zipped:
        candidate = next(n for n in zipped.namelist() if n.lower().endswith(".xlsx"))
        zipped.extract(candidate, RAW_DIR)
        extracted = RAW_DIR / candidate
        if extracted != RAW_XLSX:
            extracted.replace(RAW_XLSX)
    return RAW_XLSX


if __name__ == "__main__":
    print(download())

