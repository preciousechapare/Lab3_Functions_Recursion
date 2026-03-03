def monitor(func):
    """Decorator for tracking process status."""
    def wrapper(*args, **kwargs):
        print("Processing Started")
        result = list(func(*args, **kwargs)) # Consume generator for logging
        print("Processing Completed")
        return result
    return wrapper

def signal_shutdown(power, count=0):
    """Recursive shutdown simulation."""
    if power <= 0:
        print(f"Final signal strength: {power}")
        return count
    
    print(f"Current signal strength: {power}")
    # Requirement: Decrement by 1
    return signal_shutdown(power - 1, count + 1)

def play_count_stream(limit):
    """Generator: Yield squared even numbers up to limit."""
    for i in range(limit + 1):
        if i % 2 == 0:
            yield i ** 2