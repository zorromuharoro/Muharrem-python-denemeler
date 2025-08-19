from PIL import Image

def ascii_art(image_path, width=100):
    chars = ["@", "#", "S", "%", "?", "*", "+", ";", ":", ",", "."]
    
    try:
        img = Image.open(image_path).convert("L")
        w, h = img.size
        ratio = h / w / 1.65
        new_height = int(width * ratio)
        img = img.resize((width, new_height))
        
        pixels = img.getdata()
        ascii_str = "".join([chars[pixel//25]for pixel in pixels])
        
        return "\n" .join(ascii_str[i:(i+width)] for i in range(0, len(ascii_str), width))
    except Exception as e:
        return f"Hata: {str(e)}"

if __name__ == "__main__":
    result = ascii_art("karsilastirma_arac1_vs_arac2.png")
    print(result)
        