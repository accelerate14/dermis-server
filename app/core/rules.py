def evaluate_technique_rules(feed_speed: float, split_middle: bool, current_depth: float, min_thickness: float):
    # Rule 1: Middle Split (Yield 59% with vs 9% without) [cite: 97]
    rule_1_ok = split_middle
    
    # Rule 2: Feed Speed (Target <= 1.5) [cite: 97]
    rule_2_ok = feed_speed <= 1.5
    
    # Rule 3: Blade Depth (Target < 0.7mm) [cite: 97]
    blade_budget = min_thickness - current_depth
    rule_3_ok = current_depth < 0.7 

    return {
        "rule_1_status": rule_1_ok,
        "rule_2_status": rule_2_ok,
        "rule_3_status": rule_3_ok,
        "blade_budget": round(blade_budget, 2)
    }