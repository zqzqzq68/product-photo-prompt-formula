import os

TEXT = (
    "Formula: Studio e-commerce photo of [product: material, colour, key detail], "
    "centred, filling 80% of frame, on [background: seamless colour/surface], "
    "lit by [lighting: softbox direction + fill], shot at "
    "[angle: 45-degree three-quarter / straight-on / top-down] with "
    "[lens: 85mm, f/8], [style: clean minimal / lifestyle], 1:1 crop, crisp label, "
    "true colour, soft natural shadow, no hands, props, text or clutter.\n\n"
    "Example: Studio e-commerce photo of a matte sage ceramic mug with speckled "
    "glaze, centred, filling 80% of frame, on seamless warm-white backdrop, "
    "lit by large left softbox plus gentle right fill, shot at 45-degree "
    "three-quarter with 85mm, f/8, clean minimal style, 1:1 crop, crisp glaze, true "
    "colour, soft natural shadow, no hands, props, text or clutter.\n"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
