import os

TEXT = """Black Opium-inspired DIY perfume (30g spray, ~15% concentrate)
Weigh (g): perfumer's alcohol 25.50; vanilla absolute 1.20; cedarwood oil 0.75; coffee absolute 0.60; pear fragrance oil 0.60; jasmine absolute 0.45; patchouli oil 0.45; orange blossom absolute 0.30; pink pepper oil 0.15.
Mix: Warm vanilla/coffee jars in lukewarm water so they flow. In a glass bottle add patchouli, cedar, vanilla, coffee; swirl. Add jasmine + orange blossom, then pear + pink pepper. Pour in alcohol, cap, shake 1 minute.
Macerate: Store dark and cool 14 days, shaking daily in week 1. Filter through a coffee filter into a spray bottle; cure 7 more days before use, as scent softens and blends.
Safety: Patch-test 1 spray on inner elbow; wait 24h and stop if red or itchy. Flammable: keep from flame/heat. Avoid eyes, broken skin and ingestion; keep from children. If absolutes are undiluted/very strong, use less and top up with alcohol; do not exceed amounts."""


def main():
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    else:
        print(TEXT)


if __name__ == "__main__":
    main()
