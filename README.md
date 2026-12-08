# Ludendorff to Stockholm, 26 July 1918

Craig Vander Galien identified the five-part telegram w791 as Stockholm *Satzbuch* variant SBi and recovered its 22-column transposition key. Each part carries the indicator *urachi*. **George Lasry completed the reading** using the reconstructed codebook. His WWI Cipher Repository credits Vander Galien first and Lasry second and publishes the German text and English translation. [Lasry’s edition and translation](https://www.ww1ciphers.com/message/nara-rg59-m367-r141-1264-sbi)

The numerical replay traces all 171 declared groups through the key. In Vander Galien’s transcription, 65 positions match values in four earlier SBi messages and one gives the numeral 27. Those 66 positions (38.6%) include punctuation and word endings. Lasry’s edition supplies glosses at 165 positions, including some that depend on restored digits. [Replay with the 66 glosses](replay.tsv) · [Attestations in the earlier messages](attestations.tsv)

**Archived:** [doi:10.5281/zenodo.24962245](https://doi.org/10.5281/zenodo.24962245) (version 1.0.0; all versions: [doi:10.5281/zenodo.24962244](https://doi.org/10.5281/zenodo.24962244)).

## Historical setting

The German Supreme Army Command sent telegram Nr. 34298 P. IV to the German military attaché in Stockholm. The surviving American record gives the five parts together. Relay copies from Christiania preserve some figures lost or damaged on the Stockholm sheet. [Stockholm sheet, NARA M367 roll 141, frame 1264](https://catalog.archives.gov/medialz/dc-metro/rg-059/M367/M367_Box_4_122-175/M367_Roll141/M367_Roll141-1264.jpg) · [Sources and rights](SOURCES_AND_RIGHTS.md)

## Recovery and evidence

The sender wrote the SBi digits left to right in rows 22 columns wide, then read the columns in this order, numbered from zero.

```text
3 12 7 17 21 15 2 9 14 19 0 4 20 13 8 1 11 18 10 5 16 6
```

To reverse this, take each part separately. Fill the columns in key order, giving one extra digit to each column occupied in the last, incomplete row. Read across the rows and divide the result into five-digit groups. For example, digits 18.4, 27.3, 11.4, 1.1 and 20.3 of part 1 give 92406. The notation 18.4 means the fourth digit of wire group 18. The result matches *der* in the earlier SBi messages. [Key](key.txt) · [Wire transcription](transcription.txt)

Only parts 1 and 4 entered the key fit. An independent search over widths 12–25 on those parts recovered the same order. With the order fixed, part 2 yielded 12 exact matches in 30 positions and ended with the SBi paragraph marker 20013. Parts 3 and 5 were also checked with that order. Their damaged groups required editorial decisions after the fit. A comparison across alternative gap placements retains 51 of the 171 positions under every placement tested, keeping the part 2 duplicate correction fixed.

## Reading the replay

The two wire columns show the digits in transmission order. The two SBi columns show the decoded groups in reading order. A wire group and the SBi group on the same row share an ordinal. The five entries in `wire_digit_origins` identify the actual source digits. The gloss column gives the matches on Vander Galien’s reading. A blank means there was no assignment from the earlier evidence. Leading zeros are significant. [Numerical replay](replay.tsv)

- **Part 2.** Both transcriptions omit the second occurrence of 22121, bringing the count to the 30 groups declared in the heading.
- **Part 3.** Four struck groups repeat an earlier stretch. The heading calls for 38 groups and only 37 survive after the cancellations. Vander Galien leaves the last group unknown. Lasry restores 44103 there and also repairs the short group 5776. At groups 30–31 Vander Galien preserves the transmitted order of the ten digits in `2108 803388`. Lasry reads `21080 80388`. [Part 3 alignment](part3_alignment.tsv)
- **Parts 4 and 5.** The overwritten digit in part 4 gives 51482 in Vander Galien’s transcription and 51432 in Lasry’s. Two short groups in part 5 have uncertain gap positions. The replay preserves both treatments. A question mark is a missing or doubtful digit. At decoded position 5.28 the numerical replay gives 30067. Lasry emends this to 36067 for the codebook lookup.

## Sources and prior publication

George Lasry and Gerhard Lang-Valchs reconstructed SBi and published the earlier message values used here. Dan Bourdeau’s Cyphersolver catalogued w791 under no. 656. Searches of its target and issue history, the WWI Cipher Repository and archival catalogues for Stockholm, Ludendorff and telegram 34298 yielded no earlier key for this particular dispatch. A dated contemporary decrypt or key sheet could change that conclusion. [SBi description](https://www.ww1ciphers.com/code/sbi) · [Cyphersolver issue 1446](https://github.com/dbourdeau/cyphersolver/issues/1446) · [Cyphersolver replay submission](https://github.com/dbourdeau/cyphersolver/pull/1459)

## Reproduce the edition

Run `python3 code/reproduce.py` from a fresh clone. It applies the transcription decisions, reverses the key for both readings, checks all 855 digit origins and looks up the supported groups in the attestation table. It works offline with the Python standard library.

## AI disclosure

Anthropic Claude, OpenAI Codex and Google Gemini assisted with the key search, transcription and checks. Craig Vander Galien directed this work and takes responsibility for the key edition. George Lasry is responsible for the completed reading in the WWI Cipher Repository.
