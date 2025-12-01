import wikipedia

title = input("Enter a page title: ")

try:
    page = wikipedia.page(title, auto_suggest=False)
    print(page.title)
    print(page.url)
    print(page.summary)
except wikipedia.exceptions.DisambiguationError as e:
    print("That title is ambiguous. Here are some options:")
    print(e.options)
except wikipedia.exceptions.PageError:
    print("No matching Wikipedia page found.")
except KeyError:
    print("Wikipedia returned incomplete page data (missing fullurl). Try a different title.")



