import validators


def normalize_url(url: str) -> str:
    """
    Ensures URL has proper scheme.
    Converts:
        example.com → https://example.com
    """

    url = url.strip()

    if not url:
        raise ValueError("Empty URL provided")

    # Add scheme if missing
    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    return url


def is_valid_url(url: str) -> bool:
    """
    Validates URL format using validators library.
    """

    return validators.url(url)


def validate_target(url: str) -> str:
    """
    Full validation pipeline:
    - normalize
    - validate
    - return clean URL or raise error
    """

    clean_url = normalize_url(url)

    if not is_valid_url(clean_url):
        raise ValueError(f"Invalid URL: {url}")

    return clean_url
