
import tkinter as tk

# ==========================================
# STADTIUM SYSTEM
# Stage 2 - Clickable Seats and Price Calculation
# ==========================================

root = tk.Tk()
root.title("Stadtium System - Stadium Reservation")
root.geometry("1100x950")
root.configure(bg="#17212b")

# ==========================================
# APPLICATION HEADING
# ==========================================

heading = tk.Label(
    root,
    text="STADTIUM SYSTEM",
    font=("Arial", 26, "bold"),
    bg="#17212b",
    fg="white"
)
heading.pack(pady=10)

subtitle = tk.Label(
    root,
    text="Smart Stadium Seat Reservation System",
    font=("Arial", 12),
    bg="#17212b",
    fg="#bdc3c7"
)
subtitle.pack()

# ==========================================
# SEAT INFORMATION
# ==========================================

sections = [
    {
        "name": "NORTH STAND",
        "code": "N",
        "price": 2000,
        "color": "#3498db",
        "x": 390,
        "y": 25,
        "vip_side": "bottom"
    },
    {
        "name": "SOUTH STAND",
        "code": "S",
        "price": 2000,
        "color": "#2ecc71",
        "x": 390,
        "y": 355,
        "vip_side": "top"
    },
    {
        "name": "EAST STAND",
        "code": "E",
        "price": 3500,
        "color": "#e67e22",
        "x": 680,
        "y": 190,
        "vip_side": "left"
    },
    {
        "name": "WEST STAND",
        "code": "W",
        "price": 3500,
        "color": "#9b59b6",
        "x": 165,
        "y": 190,
        "vip_side": "right"
    }
]

VIP_PRICE = 5000
VIP_COLOR = "#f1c40f"
SELECTED_COLOR = "#e74c3c"

seat_details = {}
selected_seats = {}

# ==========================================
# BOOKING SUMMARY - NOW ABOVE THE STADIUM
# ==========================================

selected_label = tk.Label(
    root,
    text="Selected Seats: No seats selected",
    font=("Arial", 10, "bold"),
    bg="#17212b",
    fg="white",
    wraplength=1000
)
selected_label.pack(pady=5)

summary_frame = tk.Frame(
    root,
    bg="#17212b"
)
summary_frame.pack(pady=5)

count_label = tk.Label(
    summary_frame,
    text="Seats Selected: 0",
    font=("Arial", 11, "bold"),
    bg="#17212b",
    fg="white"
)
count_label.pack(side="left", padx=15)

total_label = tk.Label(
    summary_frame,
    text="TOTAL PRICE: Rs. 0",
    font=("Arial", 15, "bold"),
    bg="#17212b",
    fg="#f1c40f"
)
total_label.pack(side="left", padx=15)

# ==========================================
# UPDATE BOOKING SUMMARY
# ==========================================

def update_selection_display():

    total_price = sum(
        seat["price"] for seat in selected_seats.values()
    )

    seat_names = list(selected_seats.keys())

    if seat_names:
        selected_text = ", ".join(seat_names)
    else:
        selected_text = "No seats selected"

    selected_label.config(
        text=f"Selected Seats: {selected_text}"
    )

    count_label.config(
        text=f"Seats Selected: {len(selected_seats)}"
    )

    total_label.config(
        text=f"TOTAL PRICE: Rs. {total_price:,}"
    )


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
stadium.pack(pady=8)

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
# SEAT CLICK FUNCTION
# ==========================================

def seat_clicked(event):

    clicked_items = stadium.find_overlapping(
        event.x - 2,
        event.y - 2,
        event.x + 2,
        event.y + 2
    )

    for item in reversed(clicked_items):

        if item in seat_details:

            seat = seat_details[item]
            seat_id = seat["seat_id"]

            # Deselect seat if already selected
            if seat_id in selected_seats:

                del selected_seats[seat_id]

                stadium.itemconfig(
                    item,
                    fill=seat["original_color"]
                )

            # Select seat
            else:

                selected_seats[seat_id] = seat

                stadium.itemconfig(
                    item,
                    fill=SELECTED_COLOR
                )

            update_selection_display()
            return


# ==========================================
# DRAW EACH STADIUM SECTION
# ==========================================

def draw_section(section):

    name = section["name"]
    price = section["price"]
    color = section["color"]
    start_x = section["x"]
    start_y = section["y"]
    vip_side = section["vip_side"]
    code = section["code"]

    # Section colour label
    stadium.create_rectangle(
        start_x,
        start_y - 21,
        start_x + 12,
        start_y - 9,
        fill=color,
        outline="white"
    )

    # Section name and ticket prices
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

            # Identify VIP seats facing the field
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

            # Set seat price and colour
            if is_vip:
                seat_price = VIP_PRICE
                seat_color = VIP_COLOR
                seat_type = "VIP"
            else:
                seat_price = price
                seat_color = color
                seat_type = "Standard"

            # Unique seat ID
            seat_id = f"{code}{row + 1}-{col + 1}"

            # Draw seat
            seat_item = stadium.create_oval(
                x, y,
                x + 11, y + 11,
                fill=seat_color,
                outline="white",
                width=1
            )

            # Save seat information
            seat_details[seat_item] = {
                "seat_id": seat_id,
                "stand": name,
                "price": seat_price,
                "type": seat_type,
                "original_color": seat_color
            }


# ==========================================
# DRAW ALL FOUR STANDS
# ==========================================

for section in sections:
    draw_section(section)

# Enable clicking
stadium.bind("<Button-1>", seat_clicked)

# ==========================================
# CLEAR SELECTION FUNCTION
# ==========================================

def clear_selection():

    for item, seat in seat_details.items():

        seat_id = seat["seat_id"]

        if seat_id in selected_seats:

            stadium.itemconfig(
                item,
                fill=seat["original_color"]
            )

    selected_seats.clear()

    update_selection_display()


# ==========================================
# CLEAR SELECTION BUTTON
# ==========================================

clear_button = tk.Button(
    summary_frame,
    text="CLEAR SELECTION",
    font=("Arial", 9, "bold"),
    bg="#c0392b",
    fg="white",
    activebackground="#e74c3c",
    activeforeground="white",
    command=clear_selection,
    padx=12,
    pady=5
)
clear_button.pack(side="left", padx=15)

# ==========================================
# COLOUR LEGEND
# ==========================================

legend = tk.Label(
    root,
    text=(
        "GOLD: VIP Front Row (Rs. 5,000) | "
        "BLUE: North | GREEN: South | "
        "ORANGE: East | PURPLE: West | "
        "RED: Selected Seat"
    ),
    font=("Arial", 10, "bold"),
    bg="#17212b",
    fg="white"
)
legend.pack(pady=5)

# ==========================================
# FOOTER
# ==========================================

footer = tk.Label(
    root,
    text="Stadtium System | Stage 2 - Seat Selection",
    font=("Arial", 9),
    bg="#17212b",
    fg="#bdc3c7"
)
footer.pack(side="bottom", pady=8)

# ==========================================
# RUN APPLICATION
# ==========================================

root.mainloop()
