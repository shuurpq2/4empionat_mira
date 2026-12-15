const EndpointRequest = async (e) => {
  e.preventDefault()

  const form = e.target
  const url = form.getAttribute("data-url")
  const method = form.getAttribute("data-method")

  const response = await fetch(url, {
    method: method,
  })

  const data = await response.json()
  console.log(data)
}