from django.core.files.images import ImageFile
from django.core.exceptions import ValidationError
from pathlib import Path

def validate_recipe_image_image(image: ImageFile) -> None:
  ALLOWED_FORMATS = [".jpg", ".jpeg", ".png", ".webp"]
  MAX_SIZE_MB = 2
  MIN_WIDTH_PX = 500
  MIN_HEIGHT_PX = 500

  if not Path(image.name).suffix in ALLOWED_FORMATS:
    raise ValidationError(f"Разрешенные форматы фото: {", ".join(ALLOWED_FORMATS)}")

  if image.size > MAX_SIZE_MB * 1024 * 1024:
    raise ValidationError(f"Максимальный размер изображения - {MAX_SIZE_MB} Мб")

  if image.width < MIN_WIDTH_PX or image.height < MIN_HEIGHT_PX:
    raise ValidationError(f"Минимальный размер изображения - {MIN_WIDTH_PX}x{MIN_HEIGHT_PX}")