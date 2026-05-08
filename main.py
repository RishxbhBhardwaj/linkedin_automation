# main.py

import sys
from scheduler.scheduler import PostScheduler

def main():
    print("=== LinkedIn Post Automation ===")
    print("1. TPE Polymers")
    print("2. Hotel & Hospitality")
    print("3. Both")

    choice = input("\nSelect industry (1/2/3): ").strip()

    if choice == "1":
        industries = ["tpe"]
    elif choice == "2":
        industries = ["hotel"]
    elif choice == "3":
        industries = ["tpe", "hotel"]
    else:
        print("❌ Invalid choice.")
        sys.exit(1)

    mode = input("Run now once or schedule daily? (now/schedule): ").strip().lower()

    for industry in industries:
        scheduler = PostScheduler(industry)
        if mode == "now":
            scheduler.run_once()
        else:
            scheduler.start()

if __name__ == "__main__":
    main()