import os
from django.core.files.storage import default_storage
from django.conf import settings
from .consts import RECIPE_IMAGE_THUMBNAIL_NAME, RECIPE_IMAGE_THUMBNAIL_FORMAT

def file_exists_without_ext(folder: str, target_name: str) -> bool:
  try:
    _, files = default_storage.listdir(folder)
  except FileNotFoundError:
    return False
  
  return any(os.path.splitext(f)[0] == target_name for f in files)

def recipe_image_path(instance, filename: str) -> str:
  ext = os.path.splitext(filename)[1].lower()
  folder = f"recipes/{instance.recipe.id}"

  count = 1
  while file_exists_without_ext(folder, f"image{count}"):
    count += 1

  return f"{folder}/image{count}{ext}"

def recipe_image_thumbnail_path(instance, filename: str) -> str:
  path = f"recipes/{instance.recipe.id}/{RECIPE_IMAGE_THUMBNAIL_NAME}.{RECIPE_IMAGE_THUMBNAIL_FORMAT}"
  if default_storage.exists(path):
    default_storage.delete(path)

  return path