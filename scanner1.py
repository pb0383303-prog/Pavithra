import datetime

# 📁 Student Database
students = {
    "24AG1A66D9": ("Pavithra","2026-05-30"),
    "24AG1A66F1": ("Abhilash","2026-03-20"),
    "24AG1A66E2": ("Varshith","2026-07-30"),
    "24AG1A66D5": ("Abinayy","2026-06-30"),
    "24AG1A66F0": ("teju","2026-05-15"),
    "24AG1A66I8": ("Shrija","2025-05-30"),
}

print("===== Smart Bus Pass System =====")
print("Scan barcode (type 'exit' to stop)\n")

inside = {}      # Students currently inside
completed = set()  # Completed journeys

while True:   #  LOOP START

    barcode = input("Scan Barcode: ").strip()

    # Exit condition
    if barcode.lower() == "exit":
        print("System Stopped.")
        break

    # Skip empty input
    if not barcode:
        continue   #  inside loop

    # Current time
    now = datetime.datetime.now()
    time_str = now.strftime("%Y-%m-%d %H:%M:%S")

    # Time limits
    in_start = now.replace(hour=6, minute=0, second=0, microsecond=0)
    in_end = now.replace(hour=11, minute=0, second=0, microsecond=0)

    out_start = now.replace(hour=16, minute=25, second=0, microsecond=0)
    out_end = now.replace(hour=19, minute=0, second=0, microsecond=0)

    # Check valid student
    if barcode in students:

        name, expiry = students[barcode]
        expiry_date = datetime.datetime.strptime(expiry, "%Y-%m-%d")

        # Already used
        if barcode in completed:
            print(f"{name} - Pass Already Used")

            with open("bus_log.txt", "a") as file:
                file.write(f"{barcode}, {name}, ALREADY USED, {time_str}\n")
            continue

        # Expiry check
        if expiry_date < now:
            print(f"{name} - Pass Expired")

            with open("bus_log.txt", "a") as file:
                file.write(f"{barcode}, {name}, EXPIRED, {time_str}\n")
            continue

        #  IN Process
        if barcode not in inside:

            if not (in_start <= now <= in_end):
                print(f"{name} - IN not allowed at this time")

                with open("bus_log.txt", "a") as file:
                    file.write(f"{barcode}, {name}, IN DENIED (TIME), {time_str}\n")
                continue

            inside[barcode] = now
            print(f"{name} - IN at {time_str}")

            with open("bus_log.txt", "a") as file:
                file.write(f"{barcode}, {name}, IN, {time_str}\n")

        #  OUT Process
        else:

            if not (out_start <= now <= out_end):
                print(f"{name} - OUT not allowed at this time")

                with open("bus_log.txt", "a") as file:
                    file.write(f"{barcode}, {name}, OUT DENIED (TIME), {time_str}\n")
                continue

            in_time = inside.pop(barcode)
            duration = now - in_time
            minutes = int(duration.total_seconds() / 60)

            print(f"{name} - OUT at {time_str}")
            print(f"⏱ Travel Time: {minutes} minutes")

            completed.add(barcode)

            with open("bus_log.txt", "a") as file:
                file.write(f"{barcode}, {name}, OUT, {time_str}, Duration: {minutes} mins\n")

    else:
        print("Invalid Barcode")

        with open("bus_log.txt", "a") as file:
            file.write(f"{barcode}, INVALID, {time_str}\n")