from frames import frames, get_slot

HOURS = [9, 10, 11, 12]


def build_domains(places):
    domains = {}
    for place in places:
        opens = get_slot(frames, place, "opens")
        closes = get_slot(frames, place, "closes")
        domains[place] = [h for h in HOURS if opens <= h and h + 1 <= closes]
    return domains


def trim(domains, a, b):
    kept = [x for x in domains[a] if any(x != y for y in domains[b])]
    changed = len(kept) != len(domains[a])
    domains[a] = kept
    return changed


def propagate(domains, verbose=False):
    passes = 0
    changed = True
    while changed:
        changed = False
        for a in domains:
            for b in domains:
                if a != b and trim(domains, a, b):
                    changed = True
        passes += 1
        if verbose:
            print("After pass", passes, domains)
    return domains


def solve(domains):
    domains = {name: list(values) for name, values in domains.items()}
    propagate(domains)
    if any(len(values) == 0 for values in domains.values()):
        return None
    if all(len(values) == 1 for values in domains.values()):
        return {name: values[0] for name, values in domains.items()}
    name = next(n for n, values in domains.items() if len(values) > 1)
    for value in domains[name]:
        attempt = {n: list(values) for n, values in domains.items()}
        attempt[name] = [value]
        result = solve(attempt)
        if result is not None:
            return result
    return None


def solve_all(domains):
    domains = {name: list(values) for name, values in domains.items()}
    propagate(domains)
    if any(len(values) == 0 for values in domains.values()):
        return []
    if all(len(values) == 1 for values in domains.values()):
        return [{name: values[0] for name, values in domains.items()}]
    name = next(n for n, values in domains.items() if len(values) > 1)
    plans = []
    for value in domains[name]:
        attempt = {n: list(values) for n, values in domains.items()}
        attempt[name] = [value]
        plans.extend(solve_all(attempt))
    return plans


if __name__ == "__main__":
    errands = ["Library", "StudentAffairs", "Cafeteria", "ScienceLab"]
    domains = build_domains(errands)
    for name, hours in domains.items():
        print(name + ":", hours)

    print()
    print("Propagate result:")
    before = {n: list(v) for n, v in domains.items()}
    after = propagate({n: list(v) for n, v in domains.items()})
    print(after)
    print("Changed anything?", before != after)

    print()
    print("One valid plan:")
    print(solve(domains))

    print()
    exams = {"Math": [1], "Physics": [1, 2], "Chem": [1, 2, 3]}
    print("Exam puzzle, pass by pass:")
    print("Start", exams)
    propagate(exams, verbose=True)
    print("Exam answer:", solve({"Math": [1], "Physics": [1, 2], "Chem": [1, 2, 3]}))

    print()
    plans = solve_all(domains)
    print("All valid plans (" + str(len(plans)) + "):")
    for plan in plans:
        print(plan)
