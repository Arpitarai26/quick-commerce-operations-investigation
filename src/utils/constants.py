"""
===============================================================================
Business Constants
===============================================================================

Project:
    Quick Commerce Operations Excellence Investigation

Description:
    Centralized business constants used across the project.

Responsibilities:
    - Dataset schema
    - Business rules
    - Validation values
    - Feature engineering thresholds

Author:
    Kishan

===============================================================================
"""

# =============================================================================
# EXPECTED DATASET SCHEMA
# =============================================================================

EXPECTED_COLUMNS = [
    "Order ID",
    "Customer ID",
    "Platform",
    "Order Date & Time",
    "Delivery Time (Minutes)",
    "Product Category",
    "Order Value (INR)",
    "Customer Feedback",
    "Service Rating",
    "Delivery Delay",
    "Refund Requested",
]

# =============================================================================
# PLATFORM VALUES
# =============================================================================

VALID_PLATFORMS = {
    "Blinkit",
    "JioMart",
    "Swiggy Instamart",
}

# =============================================================================
# PRODUCT CATEGORIES
# =============================================================================

VALID_PRODUCT_CATEGORIES = {
    "Fruits & Vegetables",
    "Dairy",
    "Beverages",
    "Snacks",
    "Bakery",
    "Household",
    "Personal Care",
    "Frozen Food",
}

# =============================================================================
# BINARY VALUES
# =============================================================================

VALID_BINARY_VALUES = {
    "Yes",
    "No",
}

# =============================================================================
# SERVICE RATING
# =============================================================================

MIN_RATING = 1
MAX_RATING = 5

# =============================================================================
# DELIVERY TIME
# =============================================================================

MIN_DELIVERY_TIME = 1
MAX_DELIVERY_TIME = 180

# =============================================================================
# ORDER VALUE
# =============================================================================

MIN_ORDER_VALUE = 0

# =============================================================================
# FEATURE ENGINEERING
# =============================================================================

RATING_LABELS = {
    1: "Very Poor",
    2: "Poor",
    3: "Average",
    4: "Good",
    5: "Excellent",
}

# Delivery Speed Categories (Minutes)

FAST_DELIVERY_MAX = 20
NORMAL_DELIVERY_MAX = 40

# Order Value Bands (INR)

LOW_ORDER_MAX = 300
MEDIUM_ORDER_MAX = 700

# =============================================================================
# FEEDBACK KEYWORDS
# =============================================================================

POSITIVE_KEYWORDS = {
    "fast",
    "great",
    "excellent",
    "quick",
    "fresh",
    "good",
    "reliable",
    "smooth",
    "perfect",
    "happy",
}

NEGATIVE_KEYWORDS = {
    "late",
    "delay",
    "missing",
    "bad",
    "poor",
    "slow",
    "damaged",
    "refund",
    "worst",
    "issue",
}

# =============================================================================
# BUSINESS FLAGS
# =============================================================================

POSITIVE_RATINGS = {4, 5}

NEGATIVE_RATINGS = {1, 2}

HIGH_VALUE_ORDER_THRESHOLD = 700
