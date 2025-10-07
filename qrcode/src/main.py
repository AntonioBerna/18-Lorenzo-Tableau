import qrcode
from qrcode.constants import ERROR_CORRECT_H
from PIL import Image, ImageDraw, ImageFont
import os

# Tavoli
table_names = ["SALENTO", "ER CAFA", "OLD SCHOOL", "CLASS", "SOCCER", "FAMILY"]

# Colori e stile
GOLD = "#C5A44D"   # Oro satinato
BLACK = "#0C0C0C"  # Nero opaco
OUTPUT_DIR = "imgs"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Font eleganti (prova anche Cinzel, PlayfairDisplay o Montserrat)
try:
    font_title = ImageFont.truetype("Cinzel-Bold.ttf", 70)
    font_table_label = ImageFont.truetype("Cinzel-Regular.ttf", 60)
    font_table_name = ImageFont.truetype("Cinzel-Bold.ttf", 85)
except IOError:
    font_title = ImageFont.truetype("DejaVuSans-Bold.ttf", 60)
    font_table_label = ImageFont.truetype("DejaVuSans.ttf", 50)
    font_table_name = ImageFont.truetype("DejaVuSans-Bold.ttf", 75)

if __name__ == "__main__":
    for name in table_names:
        # === 1️⃣ Crea il QR ===
        qr = qrcode.QRCode(
            version=2,
            error_correction=ERROR_CORRECT_H,
            box_size=16,
            border=1,
        )

        qr.add_data(f"Tavolo {name} - 18° compleanno di Lorenzo")
        qr.make(fit=True)
        qr_img = qr.make_image(fill_color=GOLD, back_color=BLACK).convert("RGBA")

        qr_w, qr_h = qr_img.size

        # === 2️⃣ Layout complessivo ===
        top_space = 180
        bottom_space = 220
        margin = 80
        total_h = top_space + qr_h + bottom_space
        total_w = qr_w + margin * 2

        canvas = Image.new("RGBA", (total_w, total_h), BLACK)
        draw = ImageDraw.Draw(canvas)

        # === 3️⃣ Titolo in alto ===
        title_text = "18° LORENZO"
        bbox = draw.textbbox((0, 0), title_text, font=font_title)
        title_w = bbox[2] - bbox[0]
        title_x = (total_w - title_w) // 2
        title_y = 40
        draw.text((title_x, title_y), title_text, font=font_title, fill=GOLD)

        # === 4️⃣ Posiziona QR al centro verticale ===
        qr_x = (total_w - qr_w) // 2
        qr_y = top_space
        canvas.paste(qr_img, (qr_x, qr_y))

        # === 5️⃣ Testo in basso (TAVOLO + nome tavolo) ===
        label_text = "TAVOLO"
        name_text = name.upper()

        # Disegna “TAVOLO”
        bbox_label = draw.textbbox((0, 0), label_text, font=font_table_label)
        label_w = bbox_label[2] - bbox_label[0]
        label_x = (total_w - label_w) // 2
        label_y = qr_y + qr_h + 40
        draw.text((label_x, label_y), label_text, font=font_table_label, fill=GOLD)

        # Disegna nome tavolo sotto
        bbox_name = draw.textbbox((0, 0), name_text, font=font_table_name)
        name_w = bbox_name[2] - bbox_name[0]
        name_x = (total_w - name_w) // 2
        name_y = label_y + 70
        draw.text((name_x, name_y), name_text, font=font_table_name, fill=GOLD)

        # === 6️⃣ Cornice sottilissima opzionale ===
        draw.rectangle([(0, 0), (total_w - 1, total_h - 1)], outline=GOLD, width=3)

        # === 7️⃣ Salva il file ===
        output_path = f"{OUTPUT_DIR}/qr_{name.lower().replace(' ', '_')}.png"
        canvas.save(output_path)
        print(f"✨ Creato: {output_path}")
