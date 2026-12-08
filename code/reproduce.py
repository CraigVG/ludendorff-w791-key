"""Invert the transmitted columns and verify the published numerical and lexical tables."""
import csv
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LENGTHS = (39, 30, 38, 31, 33)


def records(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source, delimiter="\t"))


def check(condition, message):
    if not condition:
        raise ValueError(message)


def normalized_parts():
    """Editorial readings of doubtful digits and group boundaries on the Stockholm sheet."""
    source = (ROOT / "transcription.txt").read_text(encoding="utf-8")
    parts = [line.split() for line in source.splitlines() if line and not line.startswith("#")]
    check(len(parts) == 5, "Expected five transmitted parts")
    duplicate = parts[1][13:15]
    check(duplicate == ["22121", "22121"], "Part 2 duplicate differs")
    del parts[1][14]
    parts[2].append("")  # The header declares one more group than survives.
    # The first column is part.group, one-based. Keep unknown digits as question marks.
    readings = {
        (3, 16): ("5776", "5776?"), (3, 24): ("752?0", "75280"),
        (3, 30): ("2108", "21088"), (3, 31): ("803388", "03388"),
        (3, 38): ("", "?????"), (4, 19): ("514?2", "51482"),
        (5, 19): ("2632", "26?32"), (5, 28): ("6730", "67?30"),
        (5, 32): ("7w?612", "71612"),
    }
    for (p, i), (original, reading) in readings.items():
        check(parts[p-1][i-1] == original, f"Transcription differs at {p}.{i}")
        parts[p-1][i-1] = reading
    check(tuple(map(len, parts)) == LENGTHS, "Declared lengths differ")
    return parts


def origins(length, key):
    """Map each digit in row order to its transmitted offset in a ragged rectangle."""
    inverse = [None] * length
    wire = 0
    for column in key:
        for plain in range(column, length, len(key)):
            inverse[plain] = wire
            wire += 1
    return inverse


def main():
    key = list(map(int, (ROOT / "key.txt").read_text().split()))
    check(sorted(key) == list(range(22)), "Expected a permutation of the 22 columns")
    parts = normalized_parts()
    replay = records("replay.tsv")
    alignment = records("part3_alignment.tsv")
    attestations = records("attestations.tsv")
    lexicon = {r["code"]: r for r in attestations}
    check(len(lexicon) == len(attestations), "Repeated attestation code")
    check(len(replay) == sum(LENGTHS), "Replay length differs")
    check(len(alignment) == LENGTHS[2], "Part 3 alignment length differs")

    counts = Counter()
    assigned = []
    endings = []
    cursor = 0
    for part, original in enumerate(parts, 1):
        rows = replay[cursor:cursor + len(original)]
        cursor += len(original)
        restored = [r["wire_Lasry"] for r in rows]
        check(all(re.fullmatch(r"[0-9]{5}", g) for g in restored),
              f"Invalid restored group in part {part}")
        wire = "".join(original)
        repaired_wire = "".join(restored)
        inverse = origins(len(wire), key)
        part_count = 0
        for i, row in enumerate(rows, 1):
            address = f"{part}.{i}"
            check((int(row["part"]), int(row["index"])) == (part, i),
                  f"Unexpected row at {address}")
            check(row["wire_Vander_Galien"] == original[i-1], f"Wire differs at {address}")
            if part == 3:
                a = alignment[i-1]
                check((int(a["wire_index"]), a["Vander_Galien"], a["Lasry"]) ==
                      (i, original[i-1], restored[i-1]), f"Alignment differs at {address}")
            offsets = inverse[5*(i-1):5*i]
            locations = " ".join(f"{j//5+1}.{j%5+1}" for j in offsets)
            code = "".join(wire[j] for j in offsets)
            repaired_code = "".join(repaired_wire[j] for j in offsets)
            check(row["wire_digit_origins"] == locations, f"Digit origins differ at {address}")
            check((row["SBi_Vander_Galien"], row["SBi_Lasry"]) == (code, repaired_code),
                  f"Decoded group differs at {address}")
            entry = lexicon.get(code)
            word = entry["gloss"] if entry else ""
            check(row["attested_gloss"] == word, f"Gloss differs at {address}")
            if entry:
                counts[code] += 1
                part_count += 1
        assigned.append(part_count)
        endings.append(rows[-1]["SBi_Vander_Galien"])
    for code, entry in lexicon.items():
        check(counts[code] == int(entry["w791_slots"]), f"Attestation count differs at {code}")
        reference = entry["published_message/block/group"]
        if code == "72127":
            check(entry["gloss"] == str(int(code[-2:])) and "721" in reference, "Numeral differs")
        else:
            for location in reference.split(","):
                check(re.fullmatch(r"(29421|29602|30050|32299)/[1-9]\d*/[1-9]\d*", location),
                      f"Invalid reference at {code}")
    check(assigned == [17, 12, 9, 12, 16], f"Counts by part differ: {assigned}")
    check(endings == ["33150", "20013", "33150", "33150", "34383"], "Closing signs differ")
    total = len(replay)
    n = sum(assigned)
    print(f"{total} groups verified for both transcriptions, with {5*total} digit origins.")
    print(f"{n}/{total} positions assigned ({100*n/total:.1f}%): "
          f"{n-counts['72127']} matches to reference messages and {counts['72127']} numeral.")
    print("Assignments by part: " + ", ".join(map(str, assigned)) + ".")


if __name__ == "__main__":
    main()
