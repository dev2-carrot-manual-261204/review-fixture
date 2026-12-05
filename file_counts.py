"""Summarize the file counts from a review."""


def summarize_files(file_counts):
    """Return a count of files and the number of nonempty groups."""
    return {
        "total_files": sum(file_counts),
        "nonempty_groups": sum(count > 0 for count in file_counts),
    }
