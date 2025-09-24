import tkinter as tk
import requests
from bs4 import BeautifulSoup


def scrape_url():
    """Gets a URL and a tag, scrapes the site, and shows the results."""

    # 1. Clear the text box
    scrape_result.delete('1.0', tk.END)

    # 2. Get the URL and the tag from the input boxes
    url = url_entry.get()
    tag_to_find = tag_entry.get()

    # Checking if the tag input is empty
    if not tag_to_find:
        scrape_result.insert(tk.END, "Error: Please enter an HTML tag to find.")
        return

    # 3. Making the web request and parse the HTML
    try:
        # Adding a User-Agent header to mimic a real browser.
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        response = requests.get(url, headers=headers, timeout=10)
        # raise an error if the request was not successful (e.g., 404 Not Found)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
    #network-related errors (e.g., no internet, invalid URL)
    except requests.exceptions.RequestException as e:
        scrape_result.insert(tk.END, f"Error: Could not retrieve the URL.\nDetails: {e}")
        return
    # This block catches any other unexpected errors
    except Exception as e:
        scrape_result.insert(tk.END, f"An unexpected error occurred: {e}")
        return

    # 4. Find all tags of the user-specified type
    found_tags = soup.find_all(tag_to_find)

    # 5. Display the results
    scrape_result.insert(tk.END, f"Found {len(found_tags)} <{tag_to_find}> tags:\n\n")
    for tag in found_tags:
        scrape_result.insert(tk.END, tag.get_text(strip=True) + "\n")


# --- Set up the main window ---
root = tk.Tk()
root.title("Web Scraper")
root.geometry("450x350")

# --- Creating widgets ---

# URL Input
url_label = tk.Label(root, text="Enter URL:")
url_label.pack(pady=(10, 0))
url_entry = tk.Entry(root, width=50)
url_entry.pack(pady=5, padx=10)
url_entry.insert(0, "https://en.wikipedia.org/wiki/HTML")

# Tag Input
tag_label = tk.Label(root, text="Enter HTML Tag to Find (e.g., p, h2, a):")
tag_label.pack()
tag_entry = tk.Entry(root, width=50)
tag_entry.pack(pady=5, padx=10)
# Let's change the default tag to h1 to test the fix
tag_entry.delete(0, tk.END)
tag_entry.insert(0, "h1")


# Scrape Button
scrape_button = tk.Button(root, text="Scrape Tags", command=scrape_url)
scrape_button.pack(pady=10)

# Results Text Box
scrape_result = tk.Text(root, wrap=tk.WORD)
scrape_result.pack(pady=10, padx=10, expand=True, fill='both')

# --- Start the application ---
root.mainloop()

