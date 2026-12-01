from django.core.files.images import ImageFile
from django.core.exceptions import ValidationError

def validate_recipe_image_image(image: ImageFile) -> None:
  max_size_mb = 2
  min_width = 500
  min_height = 500

  if image.size > max_size_mb * 1024 * 1024:
    raise ValidationError(f"Максимальный размер изображения - {max_size_mb} Мб")

  if image.width < min_width or image.height < min_height:
    raise ValidationError(f"Минимальный размер изображения - {min_width}x{min_height}")