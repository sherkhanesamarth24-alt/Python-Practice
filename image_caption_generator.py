

from transformers import pipeline
from PIL import Image
import os

print("Loading AI Image Captioning Model...")

captioner = pipeline(
    "image-to-text",
    model="Salesforce/blip-image-captioning-base"
)

def generate_caption(image_path):

    if not os.path.exists(image_path):
        print("Image file not found!")
        return

    try:
        image = Image.open(image_path).convert("RGB")

        result = captioner(image)

        caption = result[0]["generated_text"]

        print("\nAI Generated Caption:")
        print(caption)

    except Exception as error:
        print("Error:", error)


def main():

    print("===== AI IMAGE CAPTION GENERATOR =====")

    while True:

        path = input(
            "\nEnter image path (or exit): "
        )

        if path.lower() == "exit":
            print("Program closed.")
            break

        generate_caption(path)


if __name__ == "__main__":
    main()
