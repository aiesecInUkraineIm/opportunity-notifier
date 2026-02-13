import requests
from io import BytesIO
from PIL import Image
import pillow_avif
from aiogram.types.input_file import BufferedInputFile

def convert(url: str) -> BufferedInputFile:
    response = requests.get(url)
    response.raise_for_status()

    img = Image.open(BytesIO(response.content))
    output = BytesIO()
    img.convert("RGB").save(output, format="JPEG", quality=95)
    output.seek(0)

    # Передаємо raw bytes
    return BufferedInputFile(output.getvalue(), filename="photo.jpg")
