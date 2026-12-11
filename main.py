
import tkinter as tk

# ==========================================
# STADTIUM SYSTEM
# Stage 1 - Graphical Stadium Interface
# ==========================================

root = tk.Tk()
root.title("Stadtium System - Stadium Reservation")
root.geometry("1100x900")
root.configure(bg="#17212b")

# Heading
heading = tk.Label(
    root,
    text="STADTIUM SYSTEM",
    font=("Arial", 26, "bold"),
    bg="#17212b",
    fg="white"
)
heading.pack(pady=15)

subtitle = tk.Label(
    root,
    text="Smart Stadium Seat Reservation System",
    font=("Arial", 12),
    bg="#17212b",
    fg="#bdc3c7"
)
subtitle.pack()

# ==========================================
# STADIUM SECTION INFORMATION
# ==========================================

sections = [
    {
        "name": "NORTH STAND",
        "price": 2000,
        "color": "#3498db",
        "x": 390,
        "y": 25,
        "vip_side": "bottom"
    },
    {
        "name": "SOUTH STAND",
        "price": 2000,
        "color": "#2ecc71",
        "x": 390,
        "y": 355,
        "vip_side": "top"
    },
    {
        "name": "EAST STAND",
        "price": 3500,
        "color": "#e67e22",
        "x": 680,
        "y": 190,
        "vip_side": "left"
    },
    {
        "name": "WEST STAND",
        "price": 3500,
        "color": "#9b59b6",
        "x": 165,
        "y": 190,
        "vip_side": "right"
    }
]

VIP_PRICE = 5000
VIP_COLOR = "#f1c40f"

# ==========================================
# STADIUM DRAWING AREA
# ==========================================

stadium = tk.Canvas(
    root,
    width=1000,
    height=650,
    bg="#263746",
    highlightthickness=0
)
stadium.pack(pady=15)

# ==========================================
# FOOTBALL FIELD
# ==========================================

stadium.create_rectangle(
    350, 190, 650, 330,
    fill="#238b45",
    outline="white",
    width=3
)

stadium.create_line(
    500, 190, 500, 330,
    fill="white",
    width=2
)

stadium.create_oval(
    460, 230, 540, 290,
    outline="white",
    width=2
)

stadium.create_text(
    500, 260,
    text="FOOTBALL FIELD",
    fill="white",
    font=("Arial", 13, "bold")
)

# ==========================================
# DRAW STADIUM SECTION
# ==========================================

def draw_section(section):

    name = section["name"]
    price = section["price"]
    color = section["color"]
    start_x = section["x"]
    start_y = section["y"]
    vip_side = section["vip_side"]

    # Section label with colour square
    stadium.create_rectangle(
        start_x,
        start_y - 21,
        start_x + 12,
        start_y - 9,
        fill=color,
        outline="white"
    )

    stadium.create_text(
        start_x + 19,
        start_y - 15,
        text=f"{name} | Rs. {price:,} | VIP: Rs. {VIP_PRICE:,}",
        fill="white",
        font=("Arial", 9, "bold"),
        anchor="w"
    )

    # Draw 100 seats
    for row in range(10):
        for col in range(10):

            x = start_x + col * 16
            y = start_y + row * 14

            # Determine which seats face the football field
            if vip_side == "bottom":
                is_vip = (row == 9)

            elif vip_side == "top":
                is_vip = (row == 0)

            elif vip_side == "left":
                is_vip = (col == 0)

            elif vip_side == "right":
                is_vip = (col == 9)

            else:
                is_vip = False

            # VIP or standard seat colour
            if is_vip:
                seat_color = VIP_COLOR
            else:
                seat_color = color

            stadium.create_oval(
                x, y,
                x + 11, y + 11,
                fill=seat_color,
                outline="white"
            )


# ==========================================
# DRAW ALL FOUR STANDS
# ==========================================

for section in sections:
    draw_section(section)


# ==========================================
# COLOUR LEGEND
# ==========================================

legend = tk.Label(
    root,
    text=(
        "GOLD: VIP Front Row (Rs. 5,000) | "
        "BLUE: North | GREEN: South | "
        "ORANGE: East | PURPLE: West"
    ),
    font=("Arial", 10, "bold"),
    bg="#17212b",
    fg="white"
)
legend.pack(pady=10)

# Footer
footer = tk.Label(
    root,
    text="Stadtium System | Stage 1 - Stadium Design",
    font=("Arial", 9),
    bg="#17212b",
    fg="#bdc3c7"
)
footer.pack(side="bottom", pady=10)

# Run application
root.mainloop()
