# ascii-decoder

My code is a solution for the Data Annotations programming check.

Its purpose is to decode ASCII artwork hidden inside a webpage by extracting coordinate‑based character data and reconstructing the final image.

The program works by:

Importing the Beautiful Soup Python library to parse HTML content.

Scanning the webpage’s HTML and filtering out only the useful elements — the ASCII character and its X/Y grid coordinates.

Rebuilding and printing the ASCII artwork based on those coordinates.

Fetching the webpage from a provided URL and running it through the decoding logic automatically.

<img width="1676" height="348" alt="decoded_ascii_screenshot" src="https://github.com/user-attachments/assets/da48867f-26cc-4904-82a7-4a85320aad32" />
