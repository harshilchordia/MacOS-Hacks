import re
import os
import subprocess

result = subprocess.run(["displayplacer", "list"], capture_output=True, text=True)
lines = result.stdout.strip().split("\n")
last_line = lines[-1]

# print("Last line:")
# print(last_line)

# Extract ID + origin pairs
pattern = r'id:([^\s]+).*?origin:\(([^)]+)\)'
matches = re.findall(pattern, last_line)

display_ids = []
display_origins = []
mirrored_display = None

for match in matches:
    # Check if match[0] has a string appended with a + sign
    # if '+' in match[0]:
    #     parts = match[0].split('+')
    #     mirrored_display = parts[1]
    #     display_ids.append(parts[0])  # Only append the first part
    # else:
    display_ids.append(match[0])  # Append the whole string if no +
    
    display_origins.append(match[1])

# print("Display IDs:", display_ids)
# print("Display Origins:", display_origins)
# print("Mirrored Display:", mirrored_display)


# Append mirrored_display based on which display_origins value is "0,0"
if display_origins[1] == "0,0":
    print("running first condition")
    combined1 = f'id:{display_ids[0]} origin:({display_origins[1]})'
    combined2 = f'id:{display_ids[1]} origin:({display_origins[0]})'
elif display_origins[0] == "0,0":
    print("running second condition")
    combined1 = f'id:{display_ids[0]} origin:({display_origins[1]})'
    combined2 = f'id:{display_ids[1]} origin:({display_origins[0]})'
# else:
#     # Fallback: use original logic if neither is "0,0"
#     combined1 = f'id:{display_ids[0]}+{mirrored_display} origin:({display_origins[1]})'
#     combined2 = f'id:{display_ids[1]} origin:({display_origins[0]})'

print("\nRunning:")
print(f'displayplacer "{combined1}" "{combined2}"')

subprocess.run(["displayplacer", combined1, combined2])