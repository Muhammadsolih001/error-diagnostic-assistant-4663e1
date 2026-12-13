import sys
import json
import logging
from analyzer import CodeAnalyzer
from logger import setup_logger

setup_logger()
logger = logging.getLogger("MainApp")

def load_config():
    try:
        with open("config.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        logger.error(f"config.json faylini o'qishda xatolik: {e}. Standart qiymatlar ishlatiladi.")
        return {"default_path": ".", "strict_mode": False}

def main():
    try:
        config = load_config()
        target_path = config.get("default_path", ".")
        strict_mode = config.get("strict_mode", False)

        logger.info(f"Dastur ishga tushdi. Tahlil qilinayotgan yo'l: {target_path}")

        analyzer = CodeAnalyzer(target_path=target_path, strict_mode=strict_mode)
        results = analyzer.run_analysis()

        print("=== TAHLIL NATIJALARI ===")
        for key, value in results.items():
            print(f"{key}: {value}")

        logger.info("Dastur muvaffaqiyatli yakunlandi.")
    except Exception as e:
        logger.critical(f"Kutilmagan xatolik yuz berdi: {e}", exc_info=True)
        sys.exit(1)

if __name__ == "__main__":
    main()