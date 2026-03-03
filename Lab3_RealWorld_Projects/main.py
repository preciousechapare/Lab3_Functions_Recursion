import access_control as ac
import media_engine as me

# --- INITIALIZATION ---
SEED_NUM = 9  # Replace with last digit of your student number
FAVORITE_ARTIST = "BTS" # Replace with your favorite artist
CONTROL_NUM = max(1, SEED_NUM)

print(f"--- Exercise 1: Access Control ---")
level = ac.compute_access_level(CONTROL_NUM, FAVORITE_ARTIST)
decision = ac.validate_access(level, CONTROL_NUM)
print(f"Decision: {decision}\n")

print(f"--- Exercise 2: Recursive Shutdown ---")
# power = CONTROL_NUM + len(FAVORITE_ARTIST)
initial_power = CONTROL_NUM + len(FAVORITE_ARTIST)
total_calls = me.signal_shutdown(initial_power)
print(f"Total Recursive Calls: {total_calls}\n")

print(f"--- Exercise 3: Streaming Analytics ---")
# limit = CONTROL_NUM + len(FAVORITE_ARTIST)
stream_limit = CONTROL_NUM + len(FAVORITE_ARTIST)

# Apply decorator logic
@me.monitor
def run_analytics(limit):
    return me.play_count_stream(limit)

results = run_analytics(stream_limit)
total_plays = sum(results)
num_records = len(results)

print(f"Total Plays: {total_plays}")
print(f"Records Processed: {num_records}")