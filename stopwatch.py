import time

def format_time(seconds):
    minutes = int(seconds // 60)
    seconds = int(seconds % 60)
    milliseconds = int((seconds % 1) * 1000)
    return f"{minutes:02d}:{seconds:02d}:{milliseconds:03d}"

def stopwatch():
    print("Stopwatch Running Commands:")
    print("s = start, t = stop, r = reset, l = lap, q = quit")
    
    running = False
    start_time = 0
    elapsed = 0
    lap_count = 1

    while True:
        cmd = input("\nEnter command: ").strip().lower()

        if cmd == "s":
            if not running:
                start_time = time.time() - elapsed
                running = True
                print("Stopwatch started")
            else:
                print("Already running")

        elif cmd == "t":
            if running:
                elapsed = time.time() - start_time
                running = False
                print("Stopped at:", format_time(elapsed))
            else:
                print("Not running")

        elif cmd == "r":
            running = False
            elapsed = 0
            lap_count = 1
            print("Reset to 00:00:000")

        elif cmd == "l":
            if running:
                lap_time = time.time() - start_time
                print(f"Lap {lap_count}: {format_time(lap_time)}")
                lap_count += 1
            else:
                print("Start first to record laps")

        elif cmd == "q":
            print("Exiting stopwatch")
            break

        else:
            print("Invalid command")

if __name__ == "__main__":
    stopwatch()
