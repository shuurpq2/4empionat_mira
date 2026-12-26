from django.core.files.images import ImageFile
from django.core.exceptions import ValidationError
from .consts import RECIPE_IMAGE_MAX_SIZE_MB

def recipe_image_validator(image: ImageFile):
  if image.size > RECIPE_IMAGE_MAX_SIZE_MB * 1024 * 1024:
    raise ValidationError(f"Max image size - {RECIPE_IMAGE_MAX_SIZE_MB} Mb")