from pathlib import Path
import logging
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

LOG_DIR = BASE_DIR / "logs"
LOG_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / "summary.log"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

def summarize_csv(file_path):

    logger.info(f"Reading {file_path.name}")

    df = pd.read_csv(file_path)

    rows = len(df)
    columns = len(df.columns)

    summary_text = f"""
File: {file_path.name}

Rows: {rows}
Columns: {columns}

Column Names:
"""

    for col in df.columns:
        summary_text += f"{col}\n"

    output_file = PROCESSED_DIR / f"{file_path.stem}_summary.txt"

    with open(output_file, "w") as f:
        f.write(summary_text)

    logger.info(f"Summary written to {output_file}")


def main():

    logger.info("CSV summary job started")

    for file in RAW_DIR.glob("*.csv"):
        summarize_csv(file)

    logger.info("CSV summary job finished")


if __name__ == "__main__":
    main()