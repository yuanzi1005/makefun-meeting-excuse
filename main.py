# Entry for "The Funniest Excuse for Missing a Meeting"
# (make.fun). Running this file emits one excuse sentence: printed
# to stdout and, when the judging sandbox provides the usual
# /input or /output directories, also saved as entry.txt.
import os

# The excuse blames an overly polite calendar reminder for
# sounding optional rather than mandatory.
ENTRY = (
    "Sorry I missed it - my calendar reminded me so politely "
    "I thought it was only a suggestion."
)


def emit() -> None:
    """Write the entry where the harness expects it, then echo it."""
    if os.path.isdir("/output") or os.path.isdir("/input"):
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    emit()
