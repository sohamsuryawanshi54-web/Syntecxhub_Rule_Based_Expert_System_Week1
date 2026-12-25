
# Rule-Based Expert System
# Syntecxhub AI Internship - Week 1

# Step 1: Create Rules
rules = [
    {
        "if": ["computer_not_starting", "power_cable_connected"],
        "then": "check_battery"
    },
    {
        "if": ["check_battery", "battery_not_charging"],
        "then": "inspect_adapter"
    },
    {
        "if": ["inspect_adapter", "adapter_light_off"],
        "then": "adapter_may_be_faulty"
    },
    {
        "if": ["computer_overheating", "fan_not_working"],
        "then": "check_cooling_system"
    },
    {
        "if": ["check_cooling_system", "dust_present"],
        "then": "clean_cooling_fan"
    }
]

# Step 2: Take User Facts
print("RULE-BASED EXPERT SYSTEM")
print("------------------------")

print("\nAvailable facts:")
print("computer_not_starting")
print("power_cable_connected")
print("battery_not_charging")
print("adapter_light_off")
print("computer_overheating")
print("fan_not_working")
print("dust_present")

user_input = input("\nEnter facts separated by commas: ")

facts = set(
    item.strip().lower()
    for item in user_input.split(",")
    if item.strip()
)

# Step 3: Forward Chaining
inference_log = []
changed = True

while changed:
    changed = False

    for rule in rules:
        conditions = set(rule["if"])
        conclusion = rule["then"]

        if conditions.issubset(facts) and conclusion not in facts:
            facts.add(conclusion)
            inference_log.append(
                f"Rule {rule['if']} -> {conclusion}"
            )
            changed = True

# Step 4: Display Results
print("\nINFERENCE STEPS")
print("----------------")

if inference_log:
    for step in inference_log:
        print(step)
else:
    print("No rules matched.")

print("\nFINAL CONCLUSIONS")
print("-----------------")

for fact in sorted(facts):
    print(fact)

print("\nExpert System Completed!")
