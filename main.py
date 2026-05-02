import time, sys

def countdown(label, minutes):
    total = minutes * 60
    for s in range(total, -1, -1):
        m, sec = divmod(s, 60)
        sys.stdout.write(f"\r{label}  {m:02d}:{sec:02d}  ")
        sys.stdout.flush()
        time.sleep(1)
    print(f"\n{label} done!")

def main():
    cycles = 4
    work, brk = 25, 5
    for i in range(1, cycles+1):
        print(f"\n=== Cycle {i}/{cycles} ===")
        countdown('WORK ', work)
        if i < cycles: countdown('BREAK', brk)
    print("All cycles complete!")

if __name__ == '__main__':
    try: main()
    except KeyboardInterrupt: print("\nStopped.")