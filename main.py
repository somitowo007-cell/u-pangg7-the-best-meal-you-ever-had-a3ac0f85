import os

TEXT = "On a rainy night in Jakarta, my grandmother set down rendang so dark and tender it fell apart at a touch, and one spoonful — smoky, sweet, slow with chili — made the whole house feel fed."


def main() -> None:
    path = os.environ.get("OUTPUT_PATH") or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output") + "/entry.txt"
    if os.environ.get("OUTPUT_PATH"):
        path = os.environ["OUTPUT_PATH"]
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
