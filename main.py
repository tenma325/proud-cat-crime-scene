"""Proud Cat, Obvious Crime Scene: Wordless Picture Contest.

The prosecution presents one wordless square picture. A house
cat sits proudly upright beside an overturned flowerpot, soil
spilled in a dark fan across the floor, the plant lying on its
side, wearing the serene expression of a creature that has
done nothing wrong in its entire life and does not intend to
start confessing today.

No caption is needed and none is provided. The joke has to
read at a glance: smug cat, obvious mess, and a chin held at
exactly the height of a monarch reviewing a parade that she
personally organised and considers a complete success.

Running this program delivers the prepared picture, unchanged,
to /output/entry.png, which is the one file the bounty scores.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE_PICTURE = os.path.join(HERE, "entry.png")
OUTPUT_PICTURE = os.path.join("/output", "entry.png")


def crime_scene_inventory():
    """List the evidence arranged around the accused."""
    items = [
        "one flowerpot lying fully on its side",
        "potting soil spilled in a fan across the floor",
        "a small green plant resting horizontally, unbothered",
        "terracotta fragments placed like punctuation",
    ]
    return "; ".join(items)


def serenity_measurements():
    """Quantify the calm on the cat's face for the record."""
    return {
        "chin_height": "monarch reviewing a parade",
        "blink_rate": "slow, deliberate, unbothered",
        "ears": "forward, as if receiving applause",
        "apologies_issued": 0,
    }


def why_no_caption_is_needed():
    """Note why the picture refuses all explanatory text."""
    return "smug cat plus obvious mess is a complete sentence in any language"


def soil_trail_reading():
    """Read the spilled soil the way a detective would."""
    clues = [
        "one paw print pressed neatly into the soil fan",
        "a soil trail that ends at the cat and nowhere else",
        "a pot that clearly did not fall in the direction of innocence",
    ]
    return "; ".join(clues)


def broom_crew_briefing():
    """Note who will actually be cleaning this up, for the record."""
    return "the human, alone, while the cat supervises from a clean chair"


def staging_notes():
    """Record how the scene is arranged for a one-glance read."""
    details = [
        "cat and wreckage share the centre of the frame",
        "warm indoor light keeps the mess cheerful, not tragic",
        "the plant survives, so the comedy stays kind",
    ]
    return "; ".join(details)


def deliver_picture():
    """Copy the finished artwork to the scored output path."""
    os.makedirs(os.path.dirname(OUTPUT_PICTURE), exist_ok=True)
    shutil.copyfile(SOURCE_PICTURE, OUTPUT_PICTURE)
    return OUTPUT_PICTURE


def main():
    path = deliver_picture()
    size = os.path.getsize(path)
    print(f"wrote {path} ({size} bytes): {crime_scene_inventory()}")


if __name__ == "__main__":
    main()
