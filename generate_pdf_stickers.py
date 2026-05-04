import os
import qrcode
from PIL import Image, ImageDraw, ImageFont

def generate_codes(count=1000):
    """
    Generates unique codes matching the regex: /^[0-9]{5}[A-Z]$/
    The letter is calculated based on the sum of the digits modulo 26.
    """
    codes = []
    for i in range(1, count + 1):
        digits = f"{i:05d}"
        digit_sum = sum(int(d) for d in digits)
        remainder = digit_sum % 26
        letter = chr(65 + remainder)
        codes.append(f"{digits}{letter}")
    return codes

def create_pdf_sticker_sheets(codes, output_filename="participants_qr_codes.pdf"):
    print(f"Generating PDF with {len(codes)} QR codes...")
    
    # A4 paper size in pixels at 300 DPI
    A4_WIDTH = 2480
    A4_HEIGHT = 3508
    
    # Grid settings (2 columns and 2 rows = 4 stickers per page)
    cols = 2
    rows = 2
    stickers_per_page = cols * rows
    
    margin_x = 100
    margin_y = 100
    
    cell_w = (A4_WIDTH - 2 * margin_x) // cols
    cell_h = (A4_HEIGHT - 2 * margin_y) // rows
    
    # Size the QR code to fit within the cell, leaving room for text
    qr_size = min(cell_w, cell_h) - 250 
    
    try:
        # Using Segoe UI Bold for a premium, modern look on Windows
        font = ImageFont.truetype("segoeuib.ttf", 100)
        small_font = ImageFont.truetype("segoeuib.ttf", 60)
    except IOError:
        try:
            # Fallback to standard Arial Bold
            font = ImageFont.truetype("arialbd.ttf", 100)
            small_font = ImageFont.truetype("arialbd.ttf", 60)
        except IOError:
            font = ImageFont.load_default()
            small_font = ImageFont.load_default()
        
    pages = []
    
    total_pages = (len(codes) + stickers_per_page - 1) // stickers_per_page
    
    for page_num in range(total_pages):
        # Create a blank white A4 sheet for each page
        sheet = Image.new('RGB', (A4_WIDTH, A4_HEIGHT), 'white')
        draw = ImageDraw.Draw(sheet)
        
        start_idx = page_num * stickers_per_page
        end_idx = min(start_idx + stickers_per_page, len(codes))
        page_codes = codes[start_idx:end_idx]
        
        for idx, code in enumerate(page_codes):
            row = idx // cols
            col = idx % cols
            
            # Generate the QR Code containing JUST the unique ID string
            qr = qrcode.QRCode(version=1, box_size=10, border=2)
            qr.add_data(code)
            qr.make(fit=True)
            qr_img = qr.make_image(fill_color="black", back_color="white")
            qr_img = qr_img.resize((qr_size, qr_size))
            
            # Calculate positions
            x = margin_x + col * cell_w
            y = margin_y + row * cell_h
            
            # Draw "Marathon 17.0" at the top left of the cell
            draw.text((x + 30, y + 30), "Marathon 17.0", fill="black", font=small_font)
            
            # Shift QR code down to make room for the top text
            qr_x = x + (cell_w - qr_size) // 2
            qr_y = y + 120
            
            sheet.paste(qr_img, (qr_x, qr_y))
            
            # Draw the unique code text under the QR code
            bbox = draw.textbbox((0, 0), str(code), font=font)
            text_w = bbox[2] - bbox[0]
            text_x = x + (cell_w - text_w) // 2
            text_y = qr_y + qr_size + 30
            
            draw.text((text_x, text_y), str(code), fill="black", font=font)
            
            # Draw a light border around each cell for cutting guidelines
            draw.rectangle([x, y, x+cell_w, y+cell_h], outline="#dddddd", width=2)
            
        pages.append(sheet)
        print(f"Rendered page {page_num + 1} of {total_pages}...")
        
    if pages:
        # Save all generated pages into a single multi-page PDF document
        pages[0].save(
            output_filename, 
            "PDF", 
            resolution=300.0, 
            save_all=True, 
            append_images=pages[1:]
        )
        # Removed emoji to avoid Windows cp1252 print errors
        print(f"\nSuccessfully saved all {len(codes)} codes to '{output_filename}'")

if __name__ == "__main__":
    participant_codes = generate_codes(1000)
    create_pdf_sticker_sheets(participant_codes)
