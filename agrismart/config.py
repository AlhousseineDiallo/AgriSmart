from pathlib import Path

# Paths des différents directory

PROJ_ROOT: Path = Path(__file__).resolve().parents[1]

DATA_DIR: Path = PROJ_ROOT / 'data'

RAW_DATA_DIR: Path = DATA_DIR / 'raw'

INTERIM_DATA_DIR: Path = DATA_DIR / 'interim'

PROCESSED_DATA_DIR: Path = DATA_DIR / 'processed'

EXTERNAL_DATA_DIR: Path = DATA_DIR / 'external'


MODELS_DIR: Path = PROJ_ROOT / 'models'

REPORTS_DIR: Path = PROJ_ROOT / 'reports'

FIG_DIR: Path = REPORTS_DIR / 'figures'


