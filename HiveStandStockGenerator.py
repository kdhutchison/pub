def calculate_wood_requirements(
    stock_length,
    wood_width,
    wood_thickness,
    inner_width,
    leg_length
):
    # --- DERIVED DIMENSIONS ---
    outer_width = inner_width + (2 * wood_thickness)
    brace_length = inner_width + (4 * wood_thickness)

    # --- DEFINE PARTS ---
    parts = []

    def add_parts(name, length, qty):
        for i in range(qty):
            parts.append({
                "name": f"{name} #{i+1}",
                "length": length,
                "width": wood_width,
                "thickness": wood_thickness
            })

    # Build full part list
    add_parts("Top bar", stock_length, 2)
    add_parts("Inner support", inner_width, 2)
    add_parts("Outer support", outer_width, 2)
    add_parts("Leg", leg_length, 4)
    add_parts("Leg brace", brace_length, 4)

    # Sort largest first
    parts.sort(key=lambda x: x["length"], reverse=True)

    # --- CUTTING SIMULATION ---
    boards = []  # each board: {"remaining": x, "cuts": []}

    for part in parts:
        placed = False

        for board in boards:
            if board["remaining"] >= part["length"]:
                board["cuts"].append(part)
                board["remaining"] -= part["length"]
                placed = True
                break

        if not placed:
            boards.append({
                "remaining": stock_length - part["length"],
                "cuts": [part]
            })

    # --- OUTPUT: CUT LIST ---
    print("\n=== CUT LIST (ALL PARTS) ===\n")
    for part in parts:
        print(f"{part['name']}: {part['length']} x {part['width']} x {part['thickness']} mm")

    # --- OUTPUT: CUT PLAN ---
    print("\n=== CUT PLAN BY BOARD ===\n")

    for i, board in enumerate(boards):
        print(f"Board {i+1}:")
        print(f"  Starting length: {stock_length} mm")

        used = 0
        for cut in board["cuts"]:
            print(f"   - {cut['name']} ({cut['length']} mm)")
            used += cut["length"]

        print(f"  Used: {used} mm")
        print(f"  Offcut: {board['remaining']:.2f} mm\n")

    total_waste = sum(b["remaining"] for b in boards)

    print("=== SUMMARY ===")
    print(f"Total boards required: {len(boards)}")
    print(f"Total waste: {total_waste:.2f} mm")
    print(f"Outer support length: {outer_width:.2f} mm")
    print(f"Leg brace length: {brace_length:.2f} mm")


# --- USER INPUT ---
if __name__ == "__main__":
    print("Enter all dimensions in millimetres (mm)\n")

    stock_length = float(input("Stock wood length (e.g. 1800): "))
    wood_width = float(input("Wood width: "))
    wood_thickness = float(input("Wood thickness: "))
    inner_width = float(input("Desired inner width between top bars: "))
    leg_length = float(input("Desired leg length: "))

    calculate_wood_requirements(
        stock_length,
        wood_width,
        wood_thickness,
        inner_width,
        leg_length
    )