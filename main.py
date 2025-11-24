import os
import time


def main():
    app_name = os.getenv("APP_NAME", "Railway Python App")
    print(f"Starting {app_name}...")

    # Sonsuz döngü – Railway üzerinde sürekli çalışan bir servis gibi davranır.
    # İstersen burayı kendi kodunla değiştirebilirsin.
    while True:
        print("🚂 Railway üzerinde Python scriptin çalışıyor...")
        time.sleep(30)


if __name__ == "__main__":
    main()
