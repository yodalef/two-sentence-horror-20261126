STORY = "My smart speaker started reading my search history aloud at 2am, in a voice that wasn't mine. When I unplugged it, the voice continued from inside the wall."


def validated_text() -> str:
    text = STORY.strip()
    sentences = [s for s in text.split(".") if s.strip()]
    assert len(sentences) == 2, f"the story must be exactly two sentences, got {len(sentences)}"
    assert 1 <= len(text) <= 400, f"the story must be 1-400 characters, got {len(text)}"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    return text


def main() -> None:
    import os
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(validated_text() + "\n")
    print(validated_text())


if __name__ == "__main__":
    main()
