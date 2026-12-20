# The Funniest Excuse for Missing a Meeting: writes one excuse line
# (single English sentence, at most 20 words) to /output/entry.txt
# and echoes it to stdout.
import os

LINE = ("Sorry I missed it - my calendar reminded me so politely "
        "I thought it was only a suggestion.")


def main():
    if os.path.isdir('/output') or os.path.isdir('/input'):
        os.makedirs('/output', exist_ok=True)
        with open('/output/entry.txt', 'w', encoding='utf-8') as fh:
            fh.write(LINE)
    print(LINE)


if __name__ == '__main__':
    main()
