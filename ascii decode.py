import requests # Allows this program to access websites, like published Google Doc
from bs4 import BeautifulSoup # A library for parsing HTML, which helps intepret the Google doc HTML file

# All in one function to decode the Google Doc and print the ASCII art
# Takes in "url" as the argument, which is the link to the published Google Doc
def decode_google_doc(url):

    # 1. Creates the object "html" by using the "requests" library to get the HTML content from the argument "url"
    html = requests.get(url).text

    # 2. Uses the "BeautifulSoup" library to parse the HTML content and create a "soup" object.  
    soup = BeautifulSoup(html, "html.parser")  # The "soup" object is easier to read.   

    # 3. Find the table and extract all rows in the html file.
    table = soup.find("table") # tables
    rows = table.find_all("tr") # rows

    coords = [] # This list will hold the coordinates and ascii characters

    # 4. Grabs x, ascii character, y from every row via for loop
    for row in rows:
        cells = row.find_all("td")  # Gets all <td> cells from this row and puts them into a list (x, character, y).
        if len(cells) != 3: #Checks if there are exactly 3 cells (x, char, y). If not, its probally trash.
            continue

        # Extract raw text and store them in the list. "strip=True" removes any extra whitespace.
        x_text = cells[0].get_text(strip=True)
        char = cells[1].get_text(strip=True)
        y_text = cells[2].get_text(strip=True)

        # Skip trash, non useful lines like header row, etc. 
        if not x_text.isdigit() or not y_text.isdigit():
            continue

        # Saves the x, char, y as a tuple in the "coords" list. Converts x and y to integers so we can output it.
        x = int(x_text)
        y = int(y_text)
        coords.append((x, char, y)) # Master list! This is important!

    # 5. Determine the max grid size for the art.
    max_x = max(x for x, _, _ in coords)
    max_y = max(y for _, _, y in coords)

    # 6. "Grid" is the actually picture object. We will fill it with spaces for now.
    grid = [[" " for _ in range(max_x + 1)] for _ in range(max_y + 1)]

    # 7. Transfers characters from "coord" into the "grid" via for loop
    for x, char, y in coords:
        grid[max_y - y][x] = char

    # 8. Print the final ASCII art via for loop, row by row.
    for row in grid:
        print("".join(row)) #Note "print" creates a new line after each row, and "join" combines all the characters in the row into one string.

# Example url with the "F"
example_url = "https://docs.google.com/document/d/e/2PACX-1vTMOmshQe8YvaRXi6gEPKKlsC6UpFJSMAk4mQjLm_u1gmHdVVTaeh7nBNFBRlui0sTZ-snGwZM4DBCT/pub?output=html"

# True url for the assignment with the "HCMIDBO"
true_url    = "https://docs.google.com/document/d/e/2PACX-1vSvM5gDlNvt7npYHhp_XfsJvuntUhq184By5xO_pA4b_gCWeXb6dM6ZxwN8rE6S4ghUsCj2VKR21oEP/pub"

#Console output baby! Pull the lever, Krunk!
print("Testing the example url:\n" + example_url + "\n")
decode_google_doc(example_url)

print("\nOutputing the true url:\n" + true_url + "\n")
decode_google_doc(true_url)