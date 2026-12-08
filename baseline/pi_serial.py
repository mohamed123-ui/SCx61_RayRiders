import random
import time


def estimate_pi_serial(num_samples: int, seed: int = 42) -> tuple[float, float]:
    rng = random.Random(seed)
    inside = 0
    start = time.perf_counter()

    for _ in range(num_samples):
        x = rng.random()
        y = rng.random()
        if x * x + y * y <= 1.0:
            inside += 1

    elapsed = time.perf_counter() - start
    pi_est = 4.0 * inside / num_samples
    return pi_est, elapsed


if __name__ == "__main__":
    samples = 10_000_000
    pi_val, elapsed = estimate_pi_serial(samples)
    print(f"Samples: {samples:,}")
    print(f"Estimated pi (serial): {pi_val:.6f}")
    print(f"Elapsed time: {elapsed:.3f}s")