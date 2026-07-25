"""Uygulama genelinde kullanılan yardımcı fonksiyonlar."""

import json
import logging
import os
from typing import Any, Dict, Iterable, List, Optional

SIZE_UNITS = ('B', 'KB', 'MB', 'GB', 'TB', 'PB')


def warn_missing_dependency(feature: str, package: str) -> None:
    """Eksik opsiyonel kütüphane için standart uyarı yazdır."""
    print(f"Uyarı: {package} kütüphanesi kurulu değil. {feature} devre dışı.")
    print(f"Kurmak için: pip install {package}")


def format_size(size: float, decimals: int = 2) -> str:
    """Bayt cinsinden boyutu okunabilir metne çevir."""
    value = float(size)
    for unit in SIZE_UNITS:
        if value < 1024.0:
            return f"{value:.{decimals}f} {unit}"
        value /= 1024.0
    return f"{value:.{decimals}f} {SIZE_UNITS[-1]}"


def read_json(path: str, default: Any = None, error_message: str = "JSON okuma hatası") -> Any:
    """JSON dosyasını oku; dosya yoksa veya hata olursa varsayılanı döndür."""
    try:
        if os.path.exists(path):
            with open(path, 'r', encoding='utf-8') as f:
                return json.load(f)
    except Exception as e:
        logging.error(f"{error_message} {path}: {e}")
    return default


def write_json(path: str, data: Any, indent: int = 4,
               error_message: str = "JSON kaydetme hatası") -> bool:
    """JSON dosyası yaz; başarı durumunu döndür."""
    try:
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=indent, ensure_ascii=False)
        return True
    except Exception as e:
        logging.error(f"{error_message} {path}: {e}")
        return False


def ensure_dir(path: str) -> str:
    """Klasörü oluştur (varsa dokunma) ve yolunu döndür."""
    os.makedirs(path, exist_ok=True)
    return path


def unique_path(target_dir: str, filename: str) -> str:
    """Hedef klasörde çakışmayan bir dosya yolu üret."""
    name, ext = os.path.splitext(filename)
    candidate = os.path.join(target_dir, filename)
    counter = 1
    while os.path.exists(candidate):
        candidate = os.path.join(target_dir, f"{name}_{counter}{ext}")
        counter += 1
    return candidate


def get_extension(filepath: str) -> str:
    """Dosya uzantısını küçük harf olarak döndür."""
    return os.path.splitext(filepath)[1].lower()


def increment_count(counts: Dict[str, int], key: str, amount: int = 1) -> None:
    """Sayaç sözlüğündeki değeri artır."""
    counts[key] = counts.get(key, 0) + amount


def join_row(cells: Iterable[Any], separator: str = " | ") -> str:
    """Satırdaki boş olmayan hücreleri tek satırda birleştir."""
    values = [str(cell).strip() for cell in cells
              if cell is not None and str(cell).strip()]
    return separator.join(values)


def sheet_to_text(sheet_name: str, rows: Iterable[Iterable[Any]]) -> str:
    """Bir çalışma sayfasını başlıklı metin bloğuna çevir."""
    lines = [line for line in (join_row(row) for row in rows) if line]
    if not lines:
        return ""
    return f"### {sheet_name} ###\n" + "\n".join(lines) + "\n\n"


def read_text_file(filepath: str, encodings: Optional[List[str]] = None) -> str:
    """Metin dosyasını sırayla denenen kodlamalarla oku."""
    for encoding in encodings or ['utf-8', 'latin-1']:
        try:
            with open(filepath, 'r', encoding=encoding) as f:
                return f.read().strip()
        except UnicodeDecodeError:
            continue
        except Exception as e:
            logging.error(f"Metin okuma hatası {filepath}: {e}")
            return ""
    return ""
