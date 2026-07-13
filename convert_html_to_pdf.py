from __future__ import annotations

import argparse
from pathlib import Path

from playwright.sync_api import sync_playwright


def html_to_pdf(input_html: Path, output_pdf: Path) -> None:
    input_html = input_html.resolve()
    output_pdf = output_pdf.resolve()

    if not input_html.exists():
        raise FileNotFoundError(f"HTML file not found: {input_html}")

    output_pdf.parent.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        page = browser.new_page()

        page.goto(input_html.as_uri(), wait_until="networkidle")
        page.emulate_media(media="screen")
        page.pdf(
            path=str(output_pdf),
            format="A4",
            print_background=True,
            prefer_css_page_size=True,
            margin={
                "top": "10mm",
                "right": "10mm",
                "bottom": "10mm",
                "left": "10mm",
            },
        )

        browser.close()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Convert a local HTML file, such as index.html, to a PDF."
    )
    parser.add_argument(
        "input",
        nargs="?",
        default="index.html",
        help="Path to the HTML file. Defaults to index.html.",
    )
    parser.add_argument(
        "output",
        nargs="?",
        default="index.pdf",
        help="Path for the generated PDF. Defaults to index.pdf.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    html_to_pdf(Path(args.input), Path(args.output))
    print(f"Created PDF: {Path(args.output).resolve()}")


if __name__ == "__main__":
    main()
