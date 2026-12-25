def display_answer(result):
    print("\n========== AI ANSWER ==========\n")
    print(result.content)


def display_sources(processed_data):
    print("\n========== SOURCES ==========\n")

    for index, item in enumerate(processed_data, start=1):
        print(f"{index}. {item['title']}")
        print(f"URL: {item['url']}")
        print()
