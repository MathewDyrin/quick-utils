"""
Quick Utils — A handy collection of everyday Python utilities.
Run: python main.py
"""

import os
import sys
import json
import random
import string
from datetime import datetime


def generate_password(length: int = 16) -> str:
    """Generate a secure random password."""
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    return "".join(random.choices(chars, k=length))


def file_size_human(path: str) -> str:
    """Return human-readable file size."""
    size = os.path.getsize(path)
    for unit in ["B", "KB", "MB", "GB", "TB"]:
        if size < 1024:
            return f"{size:.1f} {unit}"
        size /= 1024
    return f"{size:.1f} PB"


def count_lines(path: str) -> int:
    """Count lines in a text file."""
    with open(path, "r") as f:
        return sum(1 for _ in f)


def flatten(nested_list: list) -> list:
    """Flatten a nested list of any depth."""
    result = []
    for item in nested_list:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result


def slugify(text: str) -> str:
    """Convert text to URL-friendly slug."""
    slug = text.lower().strip()
    for char in " _/\\|":
        slug = slug.replace(char, "-")
    slug = "".join(c for c in slug if c.isalnum() or c == "-")
    while "--" in slug:
        slug = slug.replace("--", "-")
    return slug.strip("-")


def timestamp_now() -> str:
    """Return current ISO timestamp."""
    return datetime.now().isoformat()


# ── CLI Demo ──────────────────────────────────────────────

if __name__ == "__main__":
    print("=" * 50)
    print("  Quick Utils — Demo")
    print("=" * 50)

    print(f"\n  Password:   {generate_password()}")
    print(f"  Timestamp:  {timestamp_now()}")
    print(f"  Slug:       {slugify('Hello World! This is a Test')}")
    print(f"  Flatten:    {flatten([1, [2, [3, 4], 5], [6]])}")
    print(f"  This file:  {file_size_human(__file__)}")
    print(f"  Line count: {count_lines(__file__)} lines")

    print("\n" + "=" * 50)
    print("  All utils working! ✅")
    print("=" * 50)
