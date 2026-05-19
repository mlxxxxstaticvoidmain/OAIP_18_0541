import os
import time
from multiprocessing import Pool
from PIL import Image

INPUT_DIR = "images"
OUTPUT_DIR = "processed"
TARGET_SIZE = (800, 600)


def create_test_images():
    os.makedirs(INPUT_DIR, exist_ok=True)
    if os.listdir(INPUT_DIR):
        return
    colors = [
        (255, 0, 0),     
        (0, 255, 0),     
        (0, 0, 255),     
        (255, 255, 0),
        (255, 0, 255),   
        (0, 255, 255), 
        (255, 128, 0),   
        (128, 0, 255),   
        (255, 192, 203)
        (0, 128, 128)    
    ]
    for i in range(10):
        img = Image.new("RGB", (1920, 1080), color=colors[i])
        img.save(os.path.join(INPUT_DIR, f"img_{i}.jpg"))
    print(f"Создано 10 ЦВЕТНЫХ тестовых изображений в {INPUT_DIR}/")


def process_image(filename):
    img = Image.open(os.path.join(INPUT_DIR, filename))
    
    img = img.rotate(-90, expand=True)
    
    img = img.resize(TARGET_SIZE, Image.LANCZOS)
    
    img = img.convert("L")
    
    # Сохранение
    img.save(os.path.join(OUTPUT_DIR, "out_" + filename))
    return filename


def run_sequential(files):
    start = time.time()
    for f in files:
        process_image(f)
    print(f"Последовательно: {time.time() - start} сек")


def run_parallel(files):
    start = time.time()
    with Pool() as pool:
        pool.map(process_image, files)
    print(f"Параллельно: {time.time() - start} сек")


def main():
    create_test_images()
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    files = [f for f in os.listdir(INPUT_DIR) if f.endswith(".jpg")]
    print(f"Найдено изображений: {len(files)}\n")
    run_sequential(files)
    run_parallel(files)


if __name__ == "__main__":
    main()
