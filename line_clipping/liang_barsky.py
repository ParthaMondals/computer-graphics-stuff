import matplotlib.pyplot as plt

# Define the fixed boundaries of the clipping window.
X_MIN = 50
X_MAX = 200
Y_MIN = 50
Y_MAX = 150
print(f"The Clipping window: from ({X_MIN},{Y_MIN}) to ({X_MAX},{Y_MAX})\n")

def compute_pq(p1,p2):
    x1, y1 = p1
    x2, y2 = p2

    dx = x2 - x1
    dy = y2 - y1

    p = [-dx, dx, -dy, dy] ## k = 0,1,2,3 represents left, right, bottom, top edges of the clipping window
    q = [x1 - X_MIN, X_MAX - x1, y1 - Y_MIN, Y_MAX - y1]

    return p, q


def line_clip(p1,p2):
    p,q = compute_pq(p1,p2)
    x1,y1 = p1
    x2,y2 = p2
    print(f"\nLine from {p1} to {p2}")
    print(f"dx = {x2-x1}, dy = {y2-y1}")
    ##Initially
    t_enter = 0
    t_exit = 1

    for k in range(4):
        if p[k] == 0:
            print(f"p[{k}] = {p[k]}, q[{k}] = {q[k]} (Line is parallel to clipping edge)")
            if q[k] < 0:
                return None ## Line is outside, hence REJECT
            continue
        
        r = q[k]/p[k]
        print(f"p[{k}] = {p[k]}, q[{k}] = {q[k]}, r = {r}")
        if(p[k] < 0):
            t_enter = max(t_enter,r)
        else:
            t_exit = min(t_exit,r)

    if(t_enter > t_exit):
        return None

    clipped_p1 = (x1 + t_enter*(x2-x1) , y1+t_enter*(y2-y1))
    clipped_p2 = (x1 + t_exit*(x2-x1) , y1+t_exit*(y2-y1))

    return (clipped_p1,clipped_p2)


class line:
    def __init__(self):
        pass
    
    def input(self):
        self.xstart = int(input("Enter x1: "))
        self.ystart = int(input("Enter y1: "))
        self.xend = int(input("Enter x2: "))
        self.yend = int(input("Enter y2: "))
        return ((self.xstart, self.ystart), (self.xend, self.yend)) # returns the line as a tuple of 2 points [tuple of 2 coordinates]

def get_line_input():
##    """Read the line's endpoints, check their coordinate range, and return them."""
    lines_list = []
    num = int(input("How many lines: "))
    for i in range(num):
        l = line()
        print(f"\nEnter line {i+1}: \n")
        pts = l.input()
        lines_list.append(pts)
        
    return lines_list


def display_result(original_line, clipped_line,ax,first):
    # Extract the original endpoint coordinates.
    (x1, y1), (x2, y2) = original_line

    # Print the original line information.
    print("\nOriginal Line:")
    print("P1 =", (x1, y1))
    print("P2 =", (x2, y2))

    if clipped_line is None:
        # The line lies completely outside the window.
        print("\nStatus: Rejected")
        print("The line is completely outside the clipping window.")

    else:

        # Extract the resulting clipped endpoints.
        p1_new, p2_new = clipped_line

        # Check whether the resulting endpoints are unchanged.
        if p1_new == original_line[0] and p2_new == original_line[1]:

            print("\nStatus: Accepted")

        else:

            print("\nStatus: Clipped")

        # Display the resulting endpoints.
        print("Clipped P1 =", p1_new)
        print("Clipped P2 =", p2_new)

    # Display the original line using a dashed red line.
    ax.plot(
        [x1, x2],
        [y1, y2],
        color="red",
        linestyle="--",
        linewidth=1.5,
        label="Input Line" if first else "_nolegend_"
    )
    
    # Draw the resulting line only if it was accepted.
    if clipped_line is not None:

        # Extract the clipped endpoint coordinates.
        (cx1, cy1), (cx2, cy2) = clipped_line

        # Highlight the clipped portion using a blue line.
        ax.plot(
            [cx1, cx2],
            [cy1, cy2],
            color="blue",
            linewidth=3,
            label="Part kept after clipping" if first else "_nolegend_"
        )


## MAIN FUNCTION BEGINES
    
# Get the original line segment from the keyboard.
all_lines = get_line_input()

fig, ax = plt.subplots(figsize=(8, 8))

# Draw clipping window only once
ax.plot(
    [X_MIN, X_MAX, X_MAX, X_MIN, X_MIN],
    [Y_MIN, Y_MIN, Y_MAX, Y_MAX, Y_MIN],
    color="black",
    linewidth=2,
    label=f"Clipping Window: ({X_MIN},{Y_MIN}) to ({X_MAX},{Y_MAX})"
)
for i,aline in enumerate(all_lines):
    clipped_line = line_clip(aline[0], aline[1])
    display_result(aline, clipped_line, ax,i==0,)

# Configure graph only once
ax.set_xlim(0, 250)
ax.set_ylim(0, 200)
ax.set_xlabel("X-coordinate")
ax.set_ylabel("Y-coordinate")
ax.set_title("Liang-Barsky Line Clipping Algorithm")
ax.grid(True)
ax.set_aspect("equal")

# Display legend only once
plt.legend()

plt.show()