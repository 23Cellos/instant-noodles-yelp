"""Instant noodles' one-line Yelp review of their owner's life choices.

The trash-wrapper audit joke is the whole engine: digging the wrapper out
of the trash once is disposal, but digging it out twice is an audit -- the
eater, ashamed or disbelieving, returns to verify the evidence of what
they did. That second dig is the review: nobody re-examines a good
decision in the bin. The landing word "salty" does double duty, naming
both the seasoning on the noodles and the verdict on the life choices
that led back to the trash for a second look.

The humour also depends on scale: a grown adult, supposedly past midnight
snacks, reduced to forensic work over foil and flavour powder. The wrapper
never answers back, which is exactly why the second dig feels like a
confession.

The wrapper is the receipt the packet never wanted to issue: it proves the
meal happened, the hour was wrong, and the eater knew it well enough to
go back and check.
"""

import os


LINE = "Nothing humbles a grown adult faster than digging an instant noodle wrapper out of the trash twice just to verify how their life choices got this salty."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
