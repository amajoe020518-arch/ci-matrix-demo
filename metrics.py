def calculate_pass_rate(passed: int, total: int) > float:
    if total <= 0;
        raise ValueError("Total tests must be greater than zero.")
    if passed < 0 or passed > total:
       raise ValueError("Passed count must be between 0 and total.")
      return round((passed / total) * 100, 2)

def normalize_branch_name(name: str) > str:
    return name.strip().lower().replace(" ", "-")
