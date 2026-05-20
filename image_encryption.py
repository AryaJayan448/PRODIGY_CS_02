from PIL import Image
import os


# ──────────────────────────────────────────
#   This function encrypts an image using
#   a simple XOR trick on each pixel
# ──────────────────────────────────────────
def encrypt_image(image_path, key):
    print("\n🔄 Opening your image...")
    
    try:
        # Open the image and convert to RGB format
        img = Image.open(image_path)
        img = img.convert('RGB')
        pixels = img.load()
        width, height = img.size

        print(f"📐 Image size: {width} x {height} pixels")
        print("🔐 Encrypting pixels... please wait...")

        # Go through every single pixel and XOR it with the key
        for i in range(width):
            for j in range(height):
                r, g, b = pixels[i, j]
                # XOR flips the bits — making pixel unrecognizable
                pixels[i, j] = (r ^ key, g ^ key, b ^ key)

        # Save the encrypted image next to the original
        base_name = os.path.splitext(image_path)[0]
        encrypted_path = base_name + "_encrypted.png"
        img.save(encrypted_path)

        print(f"\n✅ Done! Your image has been encrypted.")
        print(f"📁 Encrypted image saved at:\n   {encrypted_path}")
        print("\n💡 Tip: Use the SAME key to decrypt it later!")

    except FileNotFoundError:
        print("\n❌ Oops! We couldn't find that image.")
        print("   Please double-check the file path and try again.")
    except Exception as e:
        print(f"\n❌ Something went wrong: {e}")


# ──────────────────────────────────────────
#   This function decrypts the image by
#   applying the same XOR key again
# ──────────────────────────────────────────
def decrypt_image(image_path, key):
    print("\n🔄 Opening encrypted image...")

    try:
        img = Image.open(image_path)
        img = img.convert('RGB')
        pixels = img.load()
        width, height = img.size

        print(f"📐 Image size: {width} x {height} pixels")
        print("🔓 Decrypting pixels... please wait...")

        # XOR with the same key reverses the encryption
        for i in range(width):
            for j in range(height):
                r, g, b = pixels[i, j]
                pixels[i, j] = (r ^ key, g ^ key, b ^ key)

        # Save the decrypted image
        base_name = os.path.splitext(image_path)[0]
        decrypted_path = base_name + "_decrypted.png"
        img.save(decrypted_path)

        print(f"\n✅ Done! Your image has been decrypted.")
        print(f"📁 Decrypted image saved at:\n   {decrypted_path}")
        print("\n🎉 Your original image is restored!")

    except FileNotFoundError:
        print("\n❌ Oops! We couldn't find that image.")
        print("   Make sure you entered the correct file path.")
    except Exception as e:
        print(f"\n❌ Something went wrong: {e}")


# ──────────────────────────────────────────
#   Main menu — where the user interacts
# ──────────────────────────────────────────
def main():
    print("=" * 50)
    print("       🔐 IMAGE ENCRYPTION TOOL")
    print("       Powered by Pixel Manipulation")
    print("=" * 50)
    print("\nWelcome! This tool lets you encrypt and")
    print("decrypt images using a secret key. 🗝️")

    while True:
        print("\n" + "-" * 50)
        print("What would you like to do?")
        print("  1. 🔒 Encrypt an Image")
        print("  2. 🔓 Decrypt an Image")
        print("  3. 🚪 Exit")
        print("-" * 50)

        choice = input("Enter your choice (1/2/3): ").strip()

        if choice == '3':
            print("\n👋 Thanks for using Image Encryption Tool!")
            print("   Stay secure out there! 🛡️")
            break

        elif choice not in ['1', '2']:
            print("\n⚠️  That's not a valid option.")
            print("   Please enter 1, 2, or 3.")
            continue

        # Get the image path from the user
        print("\n📂 Please enter the full path to your image.")
        print("   Example: C:\\Users\\hp\\Desktop\\photo.jpg")
        image_path = input("Image path: ").strip()

        # Get the secret key
        print("\n🗝️  Choose a secret key between 1 and 255.")
        print("   Remember this key — you'll need it to decrypt!")
        while True:
            try:
                key = int(input("Enter key: "))
                if 1 <= key <= 255:
                    break
                else:
                    print("⚠️  Please enter a number between 1 and 255.")
            except ValueError:
                print("⚠️  That doesn't look like a number. Try again!")

        # Run the chosen operation
        if choice == '1':
            encrypt_image(image_path, key)
        else:
            decrypt_image(image_path, key)


if __name__ == "__main__":
    main()