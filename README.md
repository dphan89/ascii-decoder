# ascii-decoder

My python script for the Data Annotations programming challenge.

Its purpose is to decode ASCII artwork hidden inside a webpage by extracting coordinate‑based character data and reconstructing the final image.

The program works by:

Importing the Beautiful Soup Python library to parse HTML content.

Scanning the webpage’s HTML and filtering out only the useful elements — the ASCII character and its X/Y grid coordinates.

Rebuilding and printing the ASCII artwork based on those coordinates.

Fetching the webpage from a provided URL and running it through the decoding logic automatically.

<img width="1676" height="348" alt="decoded_ascii_screenshot" src="https://github.com/user-attachments/assets/da48867f-26cc-4904-82a7-4a85320aad32" />

Original challenge: 

Coding Exercise: Decoding a Secret Message

In this exercise, you will write code to solve a problem. Your code must be in Python (preferred), JavaScript, TypeScript, Java, Kotlin, C#, C++, Go, Rust, Swift or Ruby—solutions in other languages will not be accepted! You can write your code using any IDE you want.

Problem

You are given a published Google Doc like this one that contains a list of Unicode characters and their positions in a 2D grid. Your task is to write a function that takes in the URL for such a Google Doc as an argument, retrieves and parses the data in the document, and prints the grid of characters. When printed in a fixed-width font, the characters in the grid will form a graphic showing a sequence of uppercase letters, which is the secret message.

    The document specifies the Unicode characters in the grid, along with the x- and y-coordinates of each character.

    The minimum possible value of these coordinates is 0. There is no maximum possible value, so the grid can be arbitrarily large.

    Any positions in the grid that do not have a specified character should be filled with a space character.

    You can assume the document will always have the same format as the example document linked above.

For example, the simplified example document linked above draws out the letter 'F':

█▀▀▀
█▀▀ 
█   

Note that the coordinates (0, 0) will always correspond to the same corner of the grid as in this example, so make sure to understand in which directions the x- and y-coordinates increase.

Specifications

    Your code must be written in Python (preferred), JavaScript, TypeScript, Java, Kotlin, C#, C++, Go, Rust, Swift or Ruby.

    You may use external libraries.

    You may write helper functions, but there should be one function that:

    1. Takes in one argument, which is a string containing the URL for the Google Doc with the input data, AND

    2. When called, prints the grid of characters specified by the input data, displaying a graphic of correctly oriented uppercase letters.

    Example ascii page: https://docs.google.com/document/d/e/2PACX-1vTMOmshQe8YvaRXi6gEPKKlsC6UpFJSMAk4mQjLm_u1gmHdVVTaeh7nBNFBRlui0sTZ-snGwZM4DBCT/pub
