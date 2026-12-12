# -*- coding: utf-8 -*-
"""make.fun entry: Your Instant Noodles' One-Line Yelp Review of Your Life Choices
Slug: u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27
One Yelp-style line, at most 199 characters, from the noodles' point of view.
Writes the exact line to /output/entry.txt with no trailing newline.
"""
# A tiny late-night noodle review generator with an outsized appetite.
# It prints a playful Yelp-style take on instant noodles, one bowl at a time.
import os

ENTRY = "2/5 stars. Third packet this week, boiled in the unwashed mug at 2 a.m. while your 9 a.m. assignment sat open — I am dinner, not a life plan, but I showed up hot."

# Entry point: serve the review exactly as written, no garnish added here.
def main():
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
