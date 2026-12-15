"""One Formula, Same Face: A Reusable AI Image Recipe — make.fun entry.

Writes the entry line to /output/entry.txt (gate: 1000 characters).

Consistency fails when people paraphrase the character each shot. So the formula is a verbatim lock block (face, scar side, hair, outfit, jewellery), a separate style lock for light and film stock, a fill-in template, the same woman proven across three scenes, and a checklist that regenerates one shot instead of drifting the lock.
"""
import os

# Why this formula is built the way it is:
# - Consistency dies when the character gets
#   paraphrased, so the lock block is verbatim.
# - Scar side, fringe, earrings and outfit are the
#   anchors a generator drifts on first.
# - Light direction and film stock get their own
#   style lock, separate from the person.
# - Three scenes prove the same woman survives a
#   cafe, a bicycle repair and a night train.
# - The checklist regenerates one bad shot instead
#   of ever editing the lock itself.
LINE = "SAME-FACE FORMULA. LOCK (paste verbatim every shot): 'Mara, 34, oval face, green eyes, small scar through left brow, copper bob with blunt fringe, freckles across nose, mustard turtleneck, silver hoop earrings.' STYLE LOCK: 'shot on 35mm, soft window light from camera-left, warm Kodak Portra colours, shallow depth of field.' TEMPLATE: '[LOCK], [ACTION], [SETTING], [STYLE LOCK], same face, same hair, same outfit, no redesign, no extra people.' THREE SCENES: 1) Mara laughing in a rainy Lisbon cafe, steam on window. 2) Mara fixing a bicycle at golden hour, sleeves pushed up. 3) Mara reading on a night train, lamp glow. CHECKLIST: scar on correct brow? fringe blunt? earrings both hoops? light from left? If any fail, regenerate that shot only - never edit the lock."
# Gate from the competition rules: entry.txt, 1-1000 characters, UTF-8.
GATE = 1000


def write_entry(line, out_dir):
    """Validate the formula against the gate, then write entry.txt."""
    text = line.strip()
    if not text:
        raise ValueError("line is empty")
    if len(text) > GATE:
        raise ValueError("line is over the 1000-character gate")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as stream:
        stream.write(text)
    return path


def main():
    write_entry(LINE, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
