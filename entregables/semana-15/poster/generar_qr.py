"""Genera img/qr-video.svg (QR al video demostrativo) localmente con segno."""
import os
import segno

URL = "https://drive.google.com/drive/folders/1dJCWy13CQq6d3bLTRy0zw0bePgdTTKhG?usp=sharing"
destino = os.path.join(os.path.dirname(os.path.abspath(__file__)), "img", "qr-video.svg")
segno.make(URL, error="m").save(destino, scale=10, border=2, dark="#5a1f24", light="#ffffff")
print("QR generado en", destino)
