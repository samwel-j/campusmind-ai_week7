rules = [
    {"if": ["needs_registration"], "then": "visit_AdminBlock"},
    {"if": ["feeling_stressed"], "then": "visit_StudentAffairs"},
    {"if": ["wants_to_study", "needs_quiet"], "then": "go_to_Library"},
    {"if": ["needs_experiment", "has_lab_coat"], "then": "go_to_ScienceLab"},
]


def rule_fires(rule, facts):
    for condition in rule["if"]:
        if condition not in facts:
            return False
    return True


if __name__ == "__main__":
    rule = rules[2]
    facts = ["wants_to_study"]
    print("Facts:", facts)
    print("Fires?", rule_fires(rule, facts))

    facts.append("needs_quiet")
    print("Facts:", facts)
    print("Fires?", rule_fires(rule, facts))
    print("Advice:", rule["then"])
