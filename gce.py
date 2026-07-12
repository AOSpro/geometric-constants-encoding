"""
# Start:🕒 2026-07-12 Sunday 16:00:06
# Owner:🔧 AOSpro
# Call: 📞 t.me/aospro
# Project: 📌 Geometric Encoding of Constants (GEC)
"""
import math
import turtle


def get_optimal_polygon(value):
    """
    choses the polygon
    """
    if value == 0:
        return 3, "Triangle"
    required_sides = math.ceil(math.log2(value + 1))
    n = max(3, required_sides)
    polygon_names = {
        3: "(Triangle)",
        4: "(Square)",
        5: "(Pentagon)",
        6: "(Hexagon)",
        7: "(Heptagon)",
        8: "(Octagon)",
    }
    name = polygon_names.get(n, f"{n}_gon")
    return n, name


def get_activated_edges(value, total_sides):
    """
    calculates needed edges
    """
    activated = []
    temp = int(value)
    for k in range(total_sides):
        if (temp >> k) & 1:
            activated.append(k)
    return activated


def draw_single_polygon(t, total_sides, activated_edges, side_length):
    """
    draws a polygon
    """
    external_angle = 360 / total_sides
    for k in range(total_sides):
        if k in activated_edges:
            t.pencolor("red")
            t.pensize(6)
        else:
            t.pencolor("black")
            t.pensize(2)

        t.forward(side_length)
        t.right(external_angle)


def draw_complete_gec(int_val, frac_val, full_string, zeros):
    """
    draws everything
    """
    int_sides, int_name = get_optimal_polygon(int_val)
    int_activated = get_activated_edges(int_val, int_sides)

    frac_sides, frac_name = get_optimal_polygon(frac_val)
    frac_activated = get_activated_edges(frac_val, frac_sides)

    screen = turtle.Screen()
    canvas = screen.getcanvas()
    root = canvas.winfo_toplevel()
    ws = root.winfo_screenwidth()
    hs = root.winfo_screenheight()
    w = 800
    h = 500
    screen.setup(w, h, startx=ws/2, starty=hs/2)
    screen.title("(GEC) - aospro")

    t = turtle.Turtle()
    t.speed(4)

    t.penup()  # the text on the top
    t.goto(-350, 180)
    t.write(f"number: {full_string}", font=("Arial", 16, "bold"))
    t.goto(-350, 150)
    t.write(
        f"int [{int_val}]: {int_name} | gon: {int_activated}",
        font=("Arial", 11, "normal"),
    )
    t.goto(-350, 120)
    t.write(
        f"frac [{frac_val}]: {frac_name} | gon: {frac_activated}",
        font=("Arial", 11, "normal"),
    )

    t.goto(-250, -50)
    t.pendown()
    draw_single_polygon(t, int_sides, int_activated, side_len(int_sides))

    t.penup()  # the | between
    t.goto(0, -170)
    t.setheading(90)
    t.pendown()
    t.pencolor("blue")
    t.pensize(4)
    t.forward(140)

    for z in range(zeros):
        t.penup()  # the zeros
        t.goto(50, -30-10*z)
        t.setheading(0)
        t.pendown()
        t.pencolor("green")
        t.pensize(4)
        t.forward(10)

    t.penup()
    t.setheading(0)

    t.goto(150, -50)
    t.pendown()
    draw_single_polygon(t, frac_sides, frac_activated, side_len(frac_sides))

    t.hideturtle()
    print("\nDone!.")
    screen.mainloop()


def side_len(case):
    """
    calculates side length
    """
    return 460/case

def intro(prompt):
    print("=" * 50)
    print("(GEC)")
    print("=" * 50)
    return input(prompt)


if __name__ == "__main__":
    user_input = intro("Enter any number(ex: 3.14):")
    zeros = 0
    if "." in user_input:
        parts = user_input.split(".")
        integer_part = int(parts[0])

        fractional_part = int(parts[1]) if parts[1] else 0
        for x in parts[1]:
            if x == '0':
                zeros += 1
            else:
                break
        print(zeros)
    else:
        integer_part = int(user_input)
        fractional_part = 0

    draw_complete_gec(integer_part, fractional_part, user_input, zeros)
