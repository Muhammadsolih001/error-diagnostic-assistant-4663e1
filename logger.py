import logging
import os
import sys
from logging.handlers import RotatingFileHandler

def setup_logger(name: str = "GlobalAppLogger") -> logging.Logger:
    """
    Enterprise darajadagi xavfsiz va to'liq ishlaydigan logger moduli.
    Xatoliklarni ushlaydi, faylga va konsolga yozadi, rotatsiya qiladi.
    """
    try:
        log_dir = "logs"
        if not os.path.exists(log_dir):
            os.makedirs(log_dir, exist_ok=True)
            
        log_file = os.path.join(log_dir, "app.log")
        
        logger = logging.getLogger(name)
        logger.setLevel(logging.DEBUG)
        
        # Agar logger allaqachon handlerlarga ega bo'lsa, ularni takroran qo'shmaslik
        if logger.handlers:
            return logger
            
        # Formatlovchi yaratish
        formatter = logging.Formatter(
            '%(asctime)s [%(levelname)s] [%(filename)s:%(lineno)d] - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        
        # Faylga yozish handler'i (maksimal 5MB, 3 ta zaxira fayl)
        file_handler = RotatingFileHandler(
            log_file, 
            maxBytes=5 * 1024 * 1024, 
            backupCount=3, 
            encoding='utf-8'
        )
        file_handler.setLevel(logging.INFO)
        file_handler.setFormatter(formatter)
        
        # Konsolga chiqarish handler'i
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.DEBUG)
        console_handler.setFormatter(formatter)
        
        # Handler'larni ulash
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)
        
        logger.info("Logger muvaffaqiyatli ishga tushirildi.")
        return logger
        
    except Exception as e:
        # Fallback (Zaxira mexanizm): Agar fayl tizimida xatolik bo'lsa ham dastur yiqilmaydi
        fallback_logger = logging.getLogger(name + "_Fallback")
        fallback_logger.setLevel(logging.DEBUG)
        if not fallback_logger.handlers:
            handler = logging.StreamHandler(sys.stdout)
            handler.setFormatter(logging.BASIC_FORMAT)
            fallback_logger.addHandler(handler)
        fallback_logger.error(f"Logger'ni sozlashda xatolik yuz berdi: {e}. Zaxira konsol logger ishlatilmoqda.")
        return fallback_logger

# Global ishlatish uchun tayyorlogger instansiyasi
logger = setup_logger()