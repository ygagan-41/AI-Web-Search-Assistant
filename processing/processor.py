def process_results(response):
    results = response.get("results", [])

    result_list = []

    for result in results:
        title = result.get("title")
        url = result.get("url")
        content = result.get("content")

        result_list.append({
            "title": title,
            "url": url,
            "content": content
        })

    return result_list
