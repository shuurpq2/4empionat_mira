const EndpointRequest = async (e) => {
  e.preventDefault()

  const form = e.target
  const url = form.getAttribute("data-url")
  const method = form.getAttribute("method")

  const formData = new FormData(form)

  const response = await fetch(url, {
    method: method,
    body: method !== "get" ? formData : null,
  })

  const data = await response.json()
  console.log(data)
}