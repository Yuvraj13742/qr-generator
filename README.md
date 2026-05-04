# QR Code Sticker Generator

This project contains a Python script to generate high-quality, printable QR code stickers in a multi-page PDF format. It was designed for generating unique QR codes for event participants (e.g., a marathon), laying them out efficiently for printing on A4 paper.

## Files

- `generate_pdf_stickers.py`: The main script that generates the QR codes and creates the PDF.

## Features

- Generates a specified number of unique QR codes (default is 1000).
- QR code IDs follow the format: 5 digits followed by a checksum letter (e.g., `00001B`).
- Arranges QR codes in a 2x2 grid per A4 page (4 stickers per page), which is optimized for printing and cutting.
- Saves the complete set as a single, high-resolution (300 DPI) multi-page PDF file (`participants_qr_codes.pdf`).

## Requirements

You need Python installed on your system. Install the required dependencies using pip:

```bash
pip install qrcode[pil] Pillow
```

## Usage

To generate the QR code stickers, simply run the script:

```bash
python generate_pdf_stickers.py
```

This will run the generation process and output a `participants_qr_codes.pdf` file in the same directory. 

## Customization

You can customize the script by editing `generate_pdf_stickers.py`:
- **Number of QR codes:** Change the argument passed to `generate_codes(1000)` at the bottom of the script.
- **Grid Layout:** Adjust the `cols` and `rows` variables in `create_pdf_sticker_sheets` (currently 2x2).
- **Text:** Change the `"Marathon 17.0"` text drawn on the stickers.
- **Output Filename:** Modify the `output_filename` parameter in `create_pdf_sticker_sheets`.
