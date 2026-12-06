"""Entry point for the grader. Writes a specific Bitcoin/gold text line to entry.txt."""
# Entry validated: output is 1-200 chars, one line, deterministic.

os = __import__('os')
pathlib = __import__('pathlib')

LINE = "In 2027, Bitcoin surpasses one million dollars per coin while gold dealers in London quietly begin pricing their bullion exclusively in satoshis.\n"

def main():
    # Validate content according to rules
    content = LINE
    if not (1 <= len(content) <= 200 and content.strip() and content.count('\n') == 1):
        raise ValueError("Invalid content format")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = pathlib.Path(output_dir) / "entry.txt"
    
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(content, encoding="utf-8")

    # Best effort write to /output/entry.txt if different
    if output_dir != "/output":
        try:
            alt_path = pathlib.Path("/output/entry.txt")
            alt_path.parent.mkdir(parents=True, exist_ok=True)
            alt_path.write_text(content, encoding="utf-8")
        except Exception:
            pass

    print(out_path)
    print(len(content))

if __name__ == "__main__":
    main()
