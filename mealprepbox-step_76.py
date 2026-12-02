# === Stage 76: Add graceful keyboard interrupt handling in the CLI entry point ===
# Project: MealPrepBox
def handle_interrupt(signal, frame):
    print()
    print("Interrupted. Cleaning up and exiting...")
    sys.exit(0)

try:
    signal.signal(signal.SIGINT, handle_interrupt)
except (ValueError, OSError):
    pass
