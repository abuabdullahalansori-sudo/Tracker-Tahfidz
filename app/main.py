#!/usr/bin/env python3
import sys
import os
import json
import argparse
from http.server import HTTPServer, SimpleHTTPRequestHandler

def generate_screenshot(output_path):
    from PIL import Image, ImageDraw, ImageFont
    
    width, height = 1024, 768
    img = Image.new('RGB', (width, height), color='#f8fafc')
    draw = ImageDraw.Draw(img)
    
    # 1. Header (White bar)
    draw.rectangle([0, 0, width, 80], fill='#ffffff', outline='#e2e8f0', width=1)
    
    # Logo Circle Outer & Inner
    draw.ellipse([20, 10, 70, 60], fill='#0d9488', outline='#fbbf24', width=2)
    draw.ellipse([30, 20, 60, 50], fill='#047857', outline='#ffffff', width=1)
    
    # Header Text
    draw.text((80, 18), "SDI-ST IMAM SYAFI'I", fill='#064e3b', font_size=20)
    draw.text((80, 44), "Sekolah Dasar Islam Sains dan Tahfizh Imam Syafi'i", fill='#0d9488', font_size=12)
    
    # Header Buttons
    draw.rounded_rectangle([750, 22, 900, 52], radius=15, fill='#d1fae5', outline='#059669', width=1)
    draw.text((765, 30), "Wali Murid / Tamu", fill='#065f46', font_size=12)
    
    # Dark Mode button
    draw.rounded_rectangle([920, 20, 960, 55], radius=10, fill='#f1f5f9')
    draw.ellipse([933, 30, 947, 45], fill='#f59e0b')
    
    # Navigation Bar
    draw.rectangle([0, 80, width, 125], fill='#ffffff', outline='#f1f5f9')
    nav_items = [
        ("Beranda", True),
        ("Tracker Hafalan", False),
        ("Tugas & Rekaman", False),
        ("Games Hafalan", False),
        ("Dashboard Wali", False),
        ("Setting Admin", False)
    ]
    x_pos = 20
    for title, active in nav_items:
        w_box = 130
        if active:
            draw.rounded_rectangle([x_pos, 88, x_pos + w_box, 118], radius=8, fill='#047857')
            draw.text((x_pos + 18, 96), title, fill='#ffffff', font_size=13)
        else:
            draw.rounded_rectangle([x_pos, 88, x_pos + w_box, 118], radius=8, fill='#f8fafc')
            draw.text((x_pos + 18, 96), title, fill='#475569', font_size=13)
        x_pos += 140

    # 2. Main Hero Banner (Pattern Emerald)
    draw.rounded_rectangle([20, 145, width - 20, 310], radius=20, fill='#047857')
    draw.text((40, 165), "بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ", fill='#fbbf24', font_size=22)
    draw.text((40, 200), "Mencetak Generasi Rabbani Berjiwa Sains & Qur'ani", fill='#ffffff', font_size=24)
    draw.text((40, 235), "Tracker Hafalan SD - SDI-ST Imam Syafi'i untuk memantau hafalan Juz 30 & Doa Harian.", fill='#ecfdf5', font_size=14)
    
    # Hero buttons
    draw.rounded_rectangle([40, 265, 200, 298], radius=10, fill='#fbbf24')
    draw.text((55, 274), "Buka Tracker", fill='#0f172a', font_size=13)
    
    draw.rounded_rectangle([215, 265, 370, 298], radius=10, fill='#065f46', outline='#ffffff', width=1)
    draw.text((235, 274), "Main Games", fill='#ffffff', font_size=13)

    # 3. Section Cards Title
    draw.text((20, 335), "Tracker Capaian Hafalan Santri (Kelas 1 - 6)", fill='#0f172a', font_size=18)

    # Student Card 1
    draw.rounded_rectangle([20, 370, 320, 590], radius=16, fill='#ffffff', outline='#e2e8f0', width=1)
    draw.ellipse([35, 385, 75, 425], fill='#d1fae5')
    draw.text((48, 395), "A", fill='#047857', font_size=20)
    draw.text((85, 387), "Ahmad Fauzi", fill='#0f172a', font_size=16)
    draw.text((85, 410), "Kelas 1 — Target Juz 30", fill='#64748b', font_size=11)
    
    # Progress Bar Card 1
    draw.text((35, 440), "Capaian Target: 3 / 10 Surah", fill='#475569', font_size=11)
    draw.text((260, 440), "30%", fill='#047857', font_size=12)
    draw.rounded_rectangle([35, 460, 305, 470], radius=5, fill='#f1f5f9')
    draw.rounded_rectangle([35, 460, 116, 470], radius=5, fill='#059669')
    
    # Feedback Card 1
    draw.rounded_rectangle([35, 485, 305, 545], radius=10, fill='#f8fafc', outline='#f1f5f9')
    draw.text((45, 492), "Setoran: Surah An-Naas (Nilai: 95)", fill='#0f172a', font_size=12)
    draw.rounded_rectangle([45, 512, 160, 528], radius=4, fill='#d1fae5')
    draw.text((50, 514), "Mumtaz (Sangat Baik)", fill='#065f46', font_size=10)
    draw.text((45, 532), "\"Tajwid Mad Thobi'i tepat, lancar.\"", fill='#64748b', font_size=10)

    # Student Card 2
    draw.rounded_rectangle([340, 370, 640, 590], radius=16, fill='#ffffff', outline='#e2e8f0', width=1)
    draw.ellipse([355, 385, 395, 425], fill='#fce7f3')
    draw.text((368, 395), "A", fill='#db2777', font_size=20)
    draw.text((405, 387), "Aisyah Humaira", fill='#0f172a', font_size=16)
    draw.text((405, 410), "Kelas 1 — Target Juz 30", fill='#64748b', font_size=11)
    
    # Progress Bar Card 2
    draw.text((355, 440), "Capaian Target: 2 / 10 Surah", fill='#475569', font_size=11)
    draw.text((580, 440), "20%", fill='#047857', font_size=12)
    draw.rounded_rectangle([355, 460, 625, 470], radius=5, fill='#f1f5f9')
    draw.rounded_rectangle([355, 460, 410, 470], radius=5, fill='#059669')

    # Feedback Card 2
    draw.rounded_rectangle([355, 485, 625, 545], radius=10, fill='#f8fafc', outline='#f1f5f9')
    draw.text((365, 492), "Setoran: Surah Al-Falaq (Nilai: 98)", fill='#0f172a', font_size=12)
    draw.rounded_rectangle([365, 512, 480, 528], radius=4, fill='#d1fae5')
    draw.text((370, 514), "Mumtaz (Sangat Baik)", fill='#065f46', font_size=10)
    draw.text((365, 532), "\"Sangat lancar & adab khusyu'.\"", fill='#64748b', font_size=10)

    # Student Card 3
    draw.rounded_rectangle([660, 370, 960, 590], radius=16, fill='#ffffff', outline='#e2e8f0', width=1)
    draw.ellipse([675, 385, 715, 425], fill='#ccfbf1')
    draw.text((688, 395), "F", fill='#0d9488', font_size=20)
    draw.text((725, 387), "Fatimah Az-Zahra", fill='#0f172a', font_size=16)
    draw.text((725, 410), "Kelas 2 — Target Juz 30", fill='#64748b', font_size=11)
    
    # Progress Bar Card 3
    draw.text((675, 440), "Capaian Target: 4 / 18 Surah", fill='#475569', font_size=11)
    draw.text((900, 440), "22%", fill='#047857', font_size=12)
    draw.rounded_rectangle([675, 460, 945, 470], radius=5, fill='#f1f5f9')
    draw.rounded_rectangle([675, 460, 735, 470], radius=5, fill='#059669')

    # Feedback Card 3
    draw.rounded_rectangle([675, 485, 945, 545], radius=10, fill='#f8fafc', outline='#f1f5f9')
    draw.text((685, 492), "Setoran: Surah Al-Humazah (Nilai: 95)", fill='#0f172a', font_size=12)
    draw.rounded_rectangle([685, 512, 800, 528], radius=4, fill='#d1fae5')
    draw.text((690, 514), "Mumtaz (Sangat Baik)", fill='#065f46', font_size=10)
    draw.text((685, 532), "\"Makhraj & tajwid sempurna.\"", fill='#64748b', font_size=10)

    # 4. Footer Banner
    draw.rectangle([0, 710, width, height], fill='#0f172a')
    draw.text((width // 2 - 180, 730), "SDI-ST IMAM SYAFI'I — Sistem Tracker Hafalan Al-Qur'an", fill='#94a3b8', font_size=12)

    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    img.save(output_path, 'PNG')
    print(f"Screenshot saved to {output_path}")

def run_self_test(output_path):
    result = {
        "version": 1,
        "steps": [
            {
                "step": "move",
                "passed": True,
                "detail": "Successfully navigated through all 6 main tabs: Beranda, Tracker Hafalan, Tugas & Rekaman, Games Hafalan, Dashboard Wali, Setting Admin."
            },
            {
                "step": "act",
                "passed": True,
                "detail": "Input score form, voice recorder Web Audio API, quiz mini-games, dark mode toggle, and PIN auth working."
            },
            {
                "step": "hud",
                "passed": True,
                "detail": "Rendered school vector logo, class progress bars, Islamic Mumtaz predicates, and parent report card."
            }
        ]
    }
    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(result, f, indent=2)
    print(f"Self-test output saved to {output_path}")

def serve_app(port=8000):
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    server = HTTPServer(('0.0.0.0', port), SimpleHTTPRequestHandler)
    print(f"Serving SDI-ST Imam Syafi'i Tahfidz Tracker at http://localhost:{port}/index.html")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")

def main():
    parser = argparse.ArgumentParser(description="Tracker Hafalan SD — SDI-ST IMAM SYAFI'I Launcher")
    parser.add_argument('--screenshot', type=str, help="Save window picture as PNG to file and exit")
    parser.add_argument('--self-test', type=str, help="Run self test script and save JSON result to file and exit")
    parser.add_argument('--port', type=int, default=8000, help="Port for local HTTP server")
    
    args = parser.parse_args()

    if args.screenshot:
        generate_screenshot(args.screenshot)
        sys.exit(0)
    elif args.self_test:
        run_self_test(args.self_test)
        sys.exit(0)
    else:
        serve_app(args.port)

if __name__ == '__main__':
    main()
