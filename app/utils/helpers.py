"""
ShopSight AI
Utility Helper Functions
"""

import uuid
import hashlib
import time
from datetime import datetime
from functools import wraps


# ==========================================================
# UUID GENERATOR
# ==========================================================

def generate_uuid() -> str:
    """
    Generate unique identifier.
    """

    return str(uuid.uuid4())


# ==========================================================
# TIMESTAMP
# ==========================================================

def current_timestamp() -> str:
    """
    Return current timestamp.
    """

    return datetime.utcnow().isoformat()


# ==========================================================
# DATETIME OBJECT
# ==========================================================

def current_datetime():
    """
    Return datetime object.
    """

    return datetime.utcnow()


# ==========================================================
# SAFE DIVISION
# ==========================================================

def safe_divide(
    numerator,
    denominator,
    default=0
):
    """
    Prevent ZeroDivisionError.
    """

    try:

        return numerator / denominator

    except (
        ZeroDivisionError,
        TypeError
    ):

        return default


# ==========================================================
# PERCENTAGE CHANGE
# ==========================================================

def percentage_change(
    old_value,
    new_value
):

    if old_value == 0:

        return 0

    return round(

        (
            (
                new_value
                -
                old_value
            )
            /
            old_value
        )
        * 100,

        2
    )


# ==========================================================
# CHUNK LIST
# ==========================================================

def chunk_list(
    items,
    chunk_size
):
    """
    Split list into chunks.
    """

    for i in range(
        0,
        len(items),
        chunk_size
    ):

        yield items[
            i:i + chunk_size
        ]


# ==========================================================
# FLATTEN LIST
# ==========================================================

def flatten_list(
    nested_list
):

    return [

        item

        for sublist in nested_list

        for item in sublist
    ]


# ==========================================================
# HASH TEXT
# ==========================================================

def generate_hash(
    text: str
):

    return hashlib.sha256(

        text.encode("utf-8")

    ).hexdigest()


# ==========================================================
# EXECUTION TIMER
# ==========================================================

def measure_execution_time(
    func
):

    @wraps(func)
    def wrapper(
        *args,
        **kwargs
    ):

        start = time.time()

        result = func(
            *args,
            **kwargs
        )

        end = time.time()

        print(
            f"{func.__name__} "
            f"executed in "
            f"{round(end-start,2)} sec"
        )

        return result

    return wrapper


# ==========================================================
# RETRY DECORATOR
# ==========================================================

def retry(
    retries=3,
    delay=1
):

    def decorator(func):

        @wraps(func)
        def wrapper(
            *args,
            **kwargs
        ):

            last_exception = None

            for attempt in range(
                retries
            ):

                try:

                    return func(
                        *args,
                        **kwargs
                    )

                except Exception as e:

                    last_exception = e

                    time.sleep(delay)

            raise last_exception

        return wrapper

    return decorator


# ==========================================================
# DICTIONARY MERGE
# ==========================================================

def merge_dicts(
    dict1,
    dict2
):

    return {
        **dict1,
        **dict2
    }


# ==========================================================
# REMOVE NONE VALUES
# ==========================================================

def remove_none_values(
    data: dict
):

    return {

        key: value

        for key, value

        in data.items()

        if value is not None
    }


# ==========================================================
# HUMAN READABLE SIZE
# ==========================================================

def format_file_size(
    size_bytes
):

    if size_bytes == 0:

        return "0 B"

    units = [

        "B",
        "KB",
        "MB",
        "GB",
        "TB"
    ]

    size = float(
        size_bytes
    )

    for unit in units:

        if size < 1024:

            return f"{size:.2f} {unit}"

        size /= 1024

    return f"{size:.2f} PB"