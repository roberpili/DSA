from enum import Enum
from pathlib import Path

PROBLEMS = {
    "array & hashing": 8,
    "two pointers": 3,
    "sliding window": 4,
    "binary search": 2,
    "linked list": 6,
    "stack": 1,
    "trees": 11,
    "tries": 3,
    "backtracking": 2,
    "heap": 1,
    "graphs": 6,
    "advanced graphs": 1,
    "1D dynamic programming": 10,
    "2D dynamic programming": 2,
    "greedy": 2,
    "intervals": 5,
    "bit manipulation": 5,
    "math": 3,
}


class TimeComplexity(Enum):
    CONSTANT = 1
    LOGARITHMIC = 2
    LINEAR = 3
    LINEARITHMIC = 4
    QUADRATIC = 5
    EXPONENTIAL = 6
    FACTORIAL = 7


class SpaceComplexity(Enum):
    CONSTANT = 1
    LOGARITHMIC = 2
    LINEAR = 3
    QUADRATIC = 4
    EXPONENTIAL = 5
    FACTORIAL = 6


def normalize_topic(name: str) -> str:
    normalized = name.replace("_", " ").lower()
    # Handle special mappings
    mappings = {
        "array hashing": "array & hashing",
        "1d dynamic programming": "1d dynamic programming",
        "2d dynamic programming": "2d dynamic programming",
    }
    return mappings.get(normalized, normalized)


def get_problem_complexity(file_path: Path) -> tuple[str, str]:
    try:
        # Import the module dynamically
        import importlib.util

        spec = importlib.util.spec_from_file_location(file_path.stem, file_path)
        if spec is None or spec.loader is None:
            return "?", "?"
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)

        time_complexity = getattr(module, "TIME_COMPLEXITY", None)
        space_complexity = getattr(module, "SPACE_COMPLEXITY", None)

        time_str = time_complexity.name if time_complexity else "?"
        space_str = space_complexity.name if space_complexity else "?"
        return time_str, space_str
    except (ImportError, AttributeError, SyntaxError, OSError):
        return "?", "?"


def main():
    src_dir = Path(__file__).parent
    topics = [
        d.name
        for d in src_dir.iterdir()
        if d.is_dir() and not d.name.startswith(".") and d.name not in {"__pycache__"}
    ]

    print("Roadmap Progress:")
    print("=" * 70)

    if not topics:
        print("No topics found.")
        return

    total_solved = 0
    total_problems = 0

    for i, topic in enumerate(sorted(topics), 1):
        topic_path = src_dir / topic
        files = list(topic_path.glob("*.py"))
        solved = len(files)

        key = normalize_topic(topic)
        total = PROBLEMS.get(key, 0)
        total_solved += solved
        total_problems += total

        if total > 0:
            pct = (solved / total) * 100
            status = f"{solved}/{total} ({pct:.0f}%)"
        else:
            status = f"{solved} problems" if solved else "(not started)"

        print(f"  {i:2}. {topic.replace('_', ' ').title():<25} {status}")

        # Print each problem with its complexity
        for file_path in sorted(files):
            if file_path.name == "__init__.py":
                continue
            time_str, space_str = get_problem_complexity(file_path)
            problem_name = file_path.stem.replace("_", " ").title()
            print(f"      - {problem_name:<30} T: {time_str:<12} S: {space_str}")

    print("=" * 70)
    if total_problems > 0:
        overall_pct = (total_solved / total_problems) * 100
        print(f"  Overall: {total_solved}/{total_problems} ({overall_pct:.0f}%)")
    else:
        print(f"  Overall: {total_solved} problems solved")


if __name__ == "__main__":
    main()
