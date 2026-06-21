import requests
from bs4 import BeautifulSoup

## Parse and print the google doc grid
def buildGoogleDocGrid(url: str) -> str:
    response = requests.get(url)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    # Extract visible text
    text = soup.get_text(separator="\n")

    points = []
    endStatement = ['y','-','c','o','o','r','d','i','n','a','t','e']
    checkEnd = ['' for _ in range(len(endStatement))]

    n = 0
    i = 0
    # go through the blob of text until the statement "y-coordinate" is reached
    while checkEnd != endStatement:
        if text[n] == '\n' or text[n] == ' ':
            checkEnd = ['' for _ in range(len(endStatement))]
            i = 0
        else:
            try:
                checkEnd[i] = text[n]
            except:
                checkEnd = ['' for _ in range(len(endStatement))]
            i += 1
        n += 1
    n += 1

    # the below loop is O(n^2), I know, but the amount of times the second while loop runs is equal to the character length of the x and y coordinates
    # the first loop is equal to the length of the remaining text
    builder = ""
    while n <= len(text):
            try:
                while text[n] != '\n':
                    builder += text[n]
                    n += 1
                points.append(builder)
                builder = ""
                n += 1
                while text[n] != '\n':
                    builder += text[n]
                    n += 1
                points.append(builder)
                # print("==============================================================", "\n", builder)
                builder = ""
                n += 1
                while text[n] != '\n':
                    builder += text[n]
                    n += 1
                n += 1
                points.append(builder)
                builder = ""
            except:
                points.append(text[n-1])
                builder = ""
                n += 1

    return points

# prints the information stored within the google doc grid according to the instructions provided
def printGoogleDocGrid(points: str) -> None:
    # creates grid
    max_x = 0
    max_y = 0
    n=0
    while n < len(points):
        # print(n)
        x = int(points[n])
        y = int(points[n+2])
        max_x = max(max_x, x)
        max_y = max(max_y, y)
        n += 3
    n=0
    grid = [[' ' for _ in range(max_x + 2)] for _ in range(max_y + 2)]
    
    # assign the values to the correct space within the grid ((87, '|', 3) assigns a '|' to the 87th slot of the 3rd array in the grid)
    while n < len(points):
        x = int(points[n])
        y = int(points[n+2])
        grid[y][x] = points[n+1]
        n += 3

    # prints grid
    x = 0
    y = max_y
    for n in range((max_x+1) * (max_y+1)):
        # starting at point 0, 0 count up in x
        print(grid[y][x], end="")
        x += 1
        # at max_x make a new line and count y up by one
        if x > max_x:
            y -= 1
            x = 0
            print("\n")
        
    # print("\n")
    return
     


printGoogleDocGrid(
    buildGoogleDocGrid("https://docs.google.com/document/d/e/2PACX-1vSvM5gDlNvt7npYHhp_XfsJvuntUhq184By5xO_pA4b_gCWeXb6dM6ZxwN8rE6S4ghUsCj2VKR21oEP/pub")
)

# printGoogleDocGrid(
#     buildGoogleDocGrid("https://docs.google.com/document/d/e/2PACX-1vTMOmshQe8YvaRXi6gEPKKlsC6UpFJSMAk4mQjLm_u1gmHdVVTaeh7nBNFBRlui0sTZ-snGwZM4DBCT/pub")
# )
