"""Snooze excuse one-liner for /output/entry.txt."""

LINE = "I hit snooze because my dream was mid-meeting and leaving early felt unprofessional."


def file_excuse(sentence: str) -> None:
    import os

    # Inside the 120-char gate, exact bytes.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as record:
        record.write(sentence.strip().encode("utf-8"))


if __name__ == "__main__":
    file_excuse(LINE)
