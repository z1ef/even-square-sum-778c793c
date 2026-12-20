import os


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    # Sorted listing keeps the pick deterministic; the grader mounts
    # exactly one .in file, so this is simply that file.
    names = sorted(os.listdir(input_dir))
    in_name = None
    for name in names:
        if name.endswith(".in"):
            in_name = name
            break
    if in_name is None:
        # Fall back to the sole file present, whatever its name.
        if not names:
            return
        in_name = names[0]
    case_id = in_name[:-3] if in_name.endswith(".in") else in_name

    with open(os.path.join(input_dir, in_name), "rb") as fh:
        data = fh.read()

    total = 0
    cache = {}
    for tok in data.split():
        # Parity from the last digit byte: ASCII '0'..'9' are 48..57,
        # so an even digit has an even byte value. Odd tokens are
        # skipped without any big-int conversion.
        if tok[-1] & 1:
            continue
        sq = cache.get(tok)
        if sq is None:
            value = int(tok)
            sq = value * value
            cache[tok] = sq
        total += sq

    out_path = os.path.join(output_dir, case_id + ".out")
    with open(out_path, "wb") as fh:
        fh.write(str(total).encode("ascii"))
        fh.write(b"\n")


if __name__ == "__main__":
    main()
