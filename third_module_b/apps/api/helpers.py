from django.http import HttpRequest

def get_nth_page_url(request: HttpRequest, n: int) -> str:
  result = f"{request.get_host()}{request.get_full_path()}"
  
  page_query_index = result.find("?page")
  if page_query_index == -1:
    page_query_index = result.find("&page")

  if page_query_index == -1:
    result += f"?page={n}" if not "?" in result else f"&page={n}"
  else:
    page_query_value_start = page_query_index + 6
    page_query_value_end = result.find("&", page_query_value_start)
    page_query_value_end = len(result)-1 if page_query_value_end == -1 else page_query_value_end
    result = result[:page_query_value_start] + str(n) + result[page_query_value_end+1:]

  return result