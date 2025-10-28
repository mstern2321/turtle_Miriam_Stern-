"""
1. setup
    A. Import turtle
    B. Import random
2. Helper Functions
    1. move_to
        A. lifts pen, Moves it to x, y position, puts pen down
    2. draw_line
        A. Moves pen from one x, y position to another.
    3. fill_rect_center
        A. Get the center x, center y, width, and height
        B. choose pencolor and fillcolor
        C. Fill in range
    4. fill_triangle
        A. Choose pencolor and fillcolor
        B. find 3 points and fill them in.
    5. fill_circle_center
        A. Choose pencolor and fillcolor
        B. Find the bottom point of circle and draw circle from there using the radius

3. User input
    1.	ask_choice_int (prompt, allowed)
        A.	print the allowed set for the user to see
        B.	Ask user for an integer within the allowed list
        C.	Validate the users input by using try and except to prevent user from entering a non-integer number
        D.	Repeat until a valid input is entered
        E.	Return integer

    2.	ask_choice_str (prompt, allowed)
        A.	Print the allowed set for the user to see.
        B.	Ask user for a string (case-insensitive) from the allowed list
        C.	Validate users input using try and except
        D.	Repeat until valid
        E.	Return lowercase string

4. Draw shapes
    1.	draw_roads(cols, rows, cell_w, cell_h)
        A.	get the top, bottom, left, and right boundaries
        B.	Set pen color and thickness
        C.	For each row (except last):
            A.	Compute y position for horizontal line
            B.	Draw line from left to right
        D.	For each column (except last):
            A.	Compute x position for vertical line
            B.	Draw line from top to bottom
    2.	draw_house_centered(cx, cy, size_key, theme_key, roof_style)
        A.	Get house width w and height h from size dictionary
        B.	Get color set from theme dictionary
        C.	Draw house body:
            A.	Draw filled rectangle centered at (cx, cy)
        D.	Draw roof:
            A.	If roof_style == "triangle"
                1.	Compute left, right, and apex points
                2.	Draw filled triangle
            B.	Else
                1.	Draw thin rectangular roof above body
        E.	Draw door:
            A.	Centered on cx, height is half of body, width 20% of body
        F.	Draw window:
            A.	Positioned slightly above and to the left of center
    3.	draw_tree_near(cx, cy, size_key)
        A.	Get house width/height for scale
        B.	Randomly choose left or right side of house
        C.	Compute trunk position (tx, ty)
        D.	Draw brown rectangular trunk
        E.	Move the canopy position above trunk
        F.	Draw green circular canopy

    4. if sun_flag is 'y' --> draw sun using draw_circle
5. Main program
    1. Print "welcome to Turtle village"
    2. call user input functions --> ask_choice_int, ask_choice_str
    3. Setup window and size of property
    4. call draw village with user's selections.
    5. Finish with T.done
    """
# Turtle Village — Lite (Student Scaffold)
# Focus: loops, decisions, try/except, and small functions.
# Run this file locally (IDLE/Thonny/PyCharm).

# ===>>>  REMOVE PASS IN ALL METHODS TO CODE

# NOTE about Turtle coordinate axis.
# turtle centers the origin (x == 0, y == 0 ) in the center of the canvas
# so if our default screen size is : CANVAS_W, CANVAS_H = 800, 600
#  the corners of your screen are :
# Top-left: (-CANVAS_W/2, CANVAS_H/2) → (-400, 300)
# Top-right: ( CANVAS_W/2, CANVAS_H/2) → ( 400, 300)
# Bottom-left: (-CANVAS_W/2, -CANVAS_H/2) → (-400, -300)
# Bottom-right: ( CANVAS_W/2, -CANVAS_H/2) → ( 400, -300)

import turtle as T
import random

# ---------- constants ----------
CANVAS_W, CANVAS_H = 800, 600
TOP_MARGIN, BOTTOM_MARGIN = 40, 40


# size of houses 
SIZES = {
    "s": (120, 80),
    "m": (150, 100),
    "l": (180, 120),
}

'''
How to use Themes : 
# Use a theme like this:
colors = THEMES[theme_key]          # where theme_key is either "pastel" or "primary"
body_c  = colors["body"]            # we then can access the colors for the body of the house
roof_c  = colors["roof"]            # color of the roof of the house 
door_c  = colors["door"]            # door 
win_c   = colors["window"]          # window -- feel free to add or change the colors 
                                    # there is are beautiful pallette choices at coolors.co

# how to apply :
fill_rect_center(cx, cy, w, h, body_c)  # house body
'''
THEMES = {
    "pastel": dict(body="#ffd1dc", roof="#c1e1c1", door="#b5d3e7", window="#fff7ae"),
    "primary": dict(body="red", roof="blue", door="gold", window="#aee3ff"),
}

# ---------- tiny turtle helpers (provided) ----------
def move_to(x, y):
    '''
    x - position on x coordinate axis
    y - position on y coordinate axis
    '''
    T.penup(); T.goto(x, y); T.pendown()

def draw_line(x1, y1, x2, y2):
    '''
       we draw a line from x1,y1
       x1 - position on x coordinate axis
       y1 - position on y coordinate axis
       
       to x2, y2
       x2 - position on x coordinate axis
       y2 - position on y coordinate axis
       '''
    move_to(x1, y1); T.goto(x2, y2)

def fill_rect_center(cx, cy, w, h, color):
    '''
    cx - center of rectangle x coordinate 
    cy - center of rectangle y coordinate 
    w - width of rectangle 
    h - height of rectangle 
    color - color of rectangle 
    '''
    T.fillcolor(color); T.pencolor("black")
    move_to(cx - w/2, cy + h/2)
    T.begin_fill()
    for _ in range(2):
        T.forward(w); T.right(90); T.forward(h); T.right(90)
    T.end_fill()

def fill_triangle(p1, p2, p3, color):
    """
    Draw a filled triangle defined by three points.
    
    p1 — point 1 (x1, y1)
    p2 — point 2 (x2, y2)
    p3 — point 3 (x3, y3)
    color — fill color for the triangle
    
    Notes:
    - Each point is an (x, y) tuple.
    - Depending on your triangle, some x’s or y’s may be equal (e.g., flat base).
    
    Example:
    p1 = (x1, y1)
    p2 = (x2, y2)
    p3 = (x3, y3)
    fill_triangle(p1, p2, p3, color)
    """

    T.fillcolor(color); T.pencolor("black")
    move_to(*p1); T.begin_fill()
    T.goto(*p2); T.goto(*p3); T.goto(*p1)
    T.end_fill()

def fill_circle_center(cx, cy, r, color):
    '''
    a circle is defined by 
    cx - the center of your circle, x coordinate 
    cy - center of your circle, y coordinate 
    r - radius 
    color - color of circle 
    '''
    T.fillcolor(color); T.pencolor("black")
    move_to(cx, cy - r)  # turtle draws circles from the bottom
    T.begin_fill(); T.circle(r); T.end_fill()

# ---------- input helpers (complete; you may extend) ----------
def ask_choice_int(prompt, allowed):
    """
    Ask for an integer in the allowed set; reprompt on error.
    in a while loop, ask for a valid number from allowed list, exception is printed if incorrect number given,
    while loop continues until true
        
    prompt for :
    1. houses per roq
    2. how many houses
    """

    # a set is a list which only allows one unique item to exist, not any duplicates
    # if duplicates are given, set removes all duplicates
    allowed_set = set(allowed)
    prompt = prompt + str(allowed)  # Prints the allowed set for the user.

    # Gets user input and validates it to make sure it is in allowed set.
    while True:
        try:
            user_input = int(input(prompt))  # Displays the prompt for the user.
            if user_input in allowed_set:
                return user_input
            raise ValueError()
        except ValueError:
            print("Invalid input")


def ask_choice_str(prompt, allowed):
    """
    Ask for a string in the allowed list (case-insensitive); reprompt on error.
    in a while loop, ask for a valid string from allowed list, exception is printed if incorrect number given,
        while loop continues until true
        
        prompt for : 
        1. house size 
        2. color theme
        3. roof type 
        4. sun 
    """
    prompt = prompt + str(allowed) # Displays the allowed list for the user.
    allowed_lower = [a.lower() for a in allowed] # converting to lower case all in allowed list

    # Gets user input and validates it to make sure it is in allowed set.
    while True:
        user_input = input(prompt).lower() # Converts users input to lower case
        try:
            if user_input in allowed_lower:
                return user_input
            raise ValueError()  # Raises an error if user enters invalid input.
        except ValueError:
            print("Input is not in allowed list. Please try again.")




def draw_roads(cols, rows, cell_w, cell_h):
    """Draw straight separator lines between rows and columns (simple roads)."""
    top_y = CANVAS_H / 2 - TOP_MARGIN
    bot_y = -CANVAS_H / 2 + BOTTOM_MARGIN
    left_x = -CANVAS_W / 2
    right_x = CANVAS_W / 2

    T.pencolor("black"); T.pensize(2)

    # Loop through each row except the top border.
    for r in range(1, rows):
        y = top_y - r * cell_h  # Computes the value of the y-point.
        draw_line(left_x, y, right_x, y)  # Draws a line from right to left.

    # Loops through each column except the left border.
    for c in range(1, cols):
        x = left_x + c * cell_w  # Computes the value of the x point.
        draw_line(x, top_y, x, bot_y)  # Draws a line from top to bottom across the grid.



def draw_house_centered(cx, cy, size_key, theme_key, roof_style):
    """Draw a simple house centered at (cx, cy)."""
    # width/height
    w, h = SIZES[size_key]
    colors = THEMES[theme_key]

    # Draws a rectangle centered at cx and cy with the colors used for the house walls.
    fill_rect_center(cx, cy, w, h, colors["body"])
    yT = cy + h / 2 # Top edge of the body

    # If user enters triangle, a triangle is drawn on top of the body.
    if roof_style == 'triangle':
        pr = (cx + 0.5 * w, yT)
        pl = (cx - 0.5 * w, yT)
        apex = (cx, yT + 0.5 * h)  # Maximum height of triangle, located halfway above the body height.
        fill_triangle(pr, pl, apex, colors["roof"])

    # If user enters flat, a flat roof is drawn on top of the body.
    else:
        roof_y = cy + 0.5 * h
        roof_h = 0.25 * h
        fill_rect_center(cx, roof_y, w, roof_h, colors["roof"])
    # Suggestion is that the roof apex at (cx, yT + 0.5*h), keeping the house centered


    # add a small door centered on x=cx
    x = cx
    door_y = cy - 0.25 * h # Door is positioned .25 under the body height.
    fill_rect_center(cx, door_y, 0.2 * w, 0.5 * h, colors["door"])

    # (optional) add one window off to the left
    window_x = cx - 0.20 * w # Window is positioned .20 to the left.
    window_y = cy + 0.1 * h # Window is positioned .1 above body height.
    fill_rect_center(window_x, window_y, 0.20 * w, 0.20 * h, colors["window"])


def draw_tree_near(cx, cy, size_key):
    """Draw a small tree near the house (left or right)."""
    # trunk
    w, h = SIZES[size_key]
    # trunk size (ratios)
    tw, th = w*0.10, h*0.40  # Width and height of tree trunk.
    # place to left or right of the house randomly
    side = random.choice([-1, 1])  # Randomly places tree near the house.
    tx = cx + side * (w*0.45)
    ty = cy - h*0.5 + th/2

    trunk_color = "#8B4513"  # brown
    canopy_color = "#228B22"  # forest green

    fill_rect_center(tx, ty, tw, th, trunk_color)

    canopy_y = ty + 0.8 * th  # Places the canopy above the trunk.
    fill_circle_center(tx, canopy_y, 25, canopy_color)



def draw_village(cols, rows, size_key, theme_key, sun_flag, roof_style):
    """Compute cell sizes, draw roads, and loop over grid to place houses/trees."""
    cell_w = CANVAS_W / cols
    cell_h = (CANVAS_H - TOP_MARGIN - BOTTOM_MARGIN) / rows
    left_x = -CANVAS_W / 2
    top_y = CANVAS_H / 2 - TOP_MARGIN

    # loops through the grid's rows and columns.
    draw_roads(cols, rows, cell_w, cell_h)
    for r in range(rows):
        for c in range(cols):
            # Computes the center of each house.
            cx = left_x + (c + 0.5) * cell_w
            cy = top_y - (r + 0.5) * cell_h
            # Draws house.
            draw_house_centered(cx, cy, size_key, theme_key, roof_style)

            # Draws treen nearby.
            draw_tree_near(cx, cy, size_key)
    # sun (optional)
    # If user inputs 'y' for sun, a sun is drawn in the corner.
    if sun_flag == 'y':
        sun_r = 35  # Radius is 35.
        cx = CANVAS_W/2 - sun_r - 20 # cx is the x-point of the sun.
        cy = CANVAS_H/2 - sun_r - 20 # cy is the y-point of the sun.
        fill_circle_center(cx, cy, sun_r, "yellow")

# ---------- main ----------
def main():
    print("Welcome to Turtle Village — Lite!")
    cols = ask_choice_int("How many houses per row?", [2, 3])
    rows = ask_choice_int("How many rows?", [2])  # you may change to [2, 3]
    size_key = ask_choice_str("House size", ["S","M","L"]).lower()
    theme_key = ask_choice_str("Color theme", ["pastel","primary"])
    roof_style = ask_choice_str("Roof type", ["triangle","flat"]).lower()
    sun_flag = ask_choice_str("Draw a sun?", ["y","n"]).lower()

    # window
    T.setup(CANVAS_W, CANVAS_H); T.speed(0); T.tracer(False)

    # the size of the property
    cell_w = CANVAS_W / cols
    cell_h = (CANVAS_H - TOP_MARGIN - BOTTOM_MARGIN) / rows

    # call draw_village with inputs
    draw_village(cols, rows, size_key, theme_key, sun_flag, roof_style)
    # finalize
    T.tracer(True); T.hideturtle(); T.done()

if __name__ == "__main__":
    main()
