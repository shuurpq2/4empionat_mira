from django.core.files.images import ImageFile
from django.core.exceptions import ValidationError
import os
from .consts import RECIPE_IMAGE_MAX_SIZE_MB, RECIPE_IMAGE_MIN_WIDTH_PX, RECIPE_IMAGE_MIN_HEIGHT_PX, RECIPE_IMAGE_ALLOWED_FORMATS

def recipe_image_validator(image: ImageFile):
  if image.size > RECIPE_IMAGE_MAX_SIZE_MB * 1024 * 1024:
    raise ValidationError(f"Max image size - {RECIPE_IMAGE_MAX_SIZE_MB} Mb")

  if image.width < RECIPE_IMAGE_MIN_WIDTH_PX or image.height < RECIPE_IMAGE_MIN_HEIGHT_PX:
    raise ValidationError(f"Min image size - {RECIPE_IMAGE_MIN_WIDTH_PX}x{RECIPE_IMAGE_MIN_HEIGHT_PX} px")

  if os.path.splitext(image.name)[1][1:].lower() not in RECIPE_IMAGE_ALLOWED_FORMATS:
    raise ValidationError(f"Allowed image formats - {", ".join(RECIPE_IMAGE_ALLOWED_FORMATS)}")