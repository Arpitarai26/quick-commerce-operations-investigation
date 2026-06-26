"""
========================================================================
Project Configuration
========================================================================

Project:
    Quick Commerce Operations Excellence Investigation

Description:
    Centralized configuration module for the entire project.

Responsibilities:
    - Project directory management
    - Data file locations
    - Report output locations
    - Global project settings

Author:
    Kishan

Python Version:
    3.11+

========================================================================
"""

from pathlib import Path

# =============================================================================
# PROJECT ROOT
# =============================================================================

# Project Root Directory
PROJECT_ROOT: Path = Path(__file__).resolve().parent.parent

# =============================================================================
# DATA DIRECTORIES
# =============================================================================

DATA_DIR: Path = PROJECT_ROOT / "data"

RAW_DATA_DIR: Path = DATA_DIR / "raw"

INTERIM_DATA_DIR: Path = DATA_DIR / "interim"

PROCESSED_DATA_DIR: Path = DATA_DIR / "processed"

# =============================================================================
# DOCUMENTATION
# =============================================================================

DOCS_DIR: Path = PROJECT_ROOT / "docs"

# =============================================================================
# REPORTS
# =============================================================================

REPORTS_DIR: Path = PROJECT_ROOT / "reports"

FIGURES_DIR: Path = REPORTS_DIR / "figures"

TABLES_DIR: Path = REPORTS_DIR / "tables"

EXPORTS_DIR: Path = REPORTS_DIR / "exports"

# =============================================================================
# NOTEBOOKS
# =============================================================================

NOTEBOOKS_DIR: Path = PROJECT_ROOT / "notebooks"

# =============================================================================
# SQL
# =============================================================================

SQL_DIR: Path = PROJECT_ROOT / "sql"

# =============================================================================
# POWER BI
# =============================================================================

POWERBI_DIR: Path = PROJECT_ROOT / "powerbi"

# =============================================================================
# IMAGES
# =============================================================================

IMAGES_DIR: Path = PROJECT_ROOT / "images"

# =============================================================================
# DATA FILES
# =============================================================================

RAW_DATA_FILE: str = "quick_commerce_orders.csv"

RAW_DATA_PATH: Path = RAW_DATA_DIR / RAW_DATA_FILE

PROCESSED_DATA_FILE: str = "quick_commerce_orders_clean.csv"

PROCESSED_DATA_PATH: Path = (
    PROCESSED_DATA_DIR / PROCESSED_DATA_FILE
)

# =============================================================================
# REPORT FILES
# =============================================================================

DATA_QUALITY_REPORT: Path = (
    EXPORTS_DIR / "data_quality_report.csv"
)

SUMMARY_STATISTICS_REPORT: Path = (
    EXPORTS_DIR / "summary_statistics.csv"
)

# =============================================================================
# GLOBAL SETTINGS
# =============================================================================

RANDOM_STATE: int = 42

DEFAULT_FIGURE_DPI: int = 300

DEFAULT_SAVE_FIGURES: bool = True

DEFAULT_DISPLAY_ROWS: int = 10

DEFAULT_DISPLAY_COLUMNS: int = 20