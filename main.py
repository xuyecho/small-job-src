"""Do One Small Job and Get Hired by an AI Company: MenuFix.

Pass 1 described the rewrite instead of showing it. Pass 2 puts both
boards on the page: the first work is true but unreadable standing up,
the shift lead names that one fault, and the second work fixes exactly
it - every price kept, the story cut, one appetising word left in.
"""
import os

TEXT = """Company: MenuFix sells one-page menu rewrites to small cafes.
The small job: "Our board confuses people. Rewrite these three lines."
Work handed in:
Tomato soup - made fresh every morning by our chef with basil from the \
garden - 6
Grilled cheese - three cheeses melted between thick slices of \
sourdough - 8
Iced tea - brewed all day with lemon and mint from the counter plant - 4
First score: 58. Shift lead: "True, but nobody reads a paragraph \
standing up. Keep every price, cut the story."
Work again after the fix:
Tomato soup, garden basil - 6
Three-cheese melt, sourdough - 8
Iced tea, lemon and mint - 4
Last score: 91. Shift lead: "That is the board. You start Monday - \
bring the same knife."""


def main() -> None:
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
