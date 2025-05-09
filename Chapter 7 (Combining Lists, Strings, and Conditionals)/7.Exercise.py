# Write a program that:

# 1) Has a list of names (with messy formatting)

# 2) Cleans each name (strip + title case)

# 3) If the name starts with "J", add it to a vip_list

# 4) After the loop, print "VIP Guests: <list>"

Names = ["  alice", "bob ", "  charlie", "dAvid", "eve ", "FraNk", "  Grace", "Hannah", "  ian", "Jack"] # Example list with messy formatting
vip_list = [] # Initialize an empty list for VIP guests

for name in Names : # Loop through each name in the list
    name = name.strip().title() # Clean the name by stripping spaces from ends and converting to title case
    if name.startswith("J"): # Check if the name starts with "J"
        vip_list.append(name) # If it does, add it to the vip_list

print (f"VIP Guests: {vip_list}") # Print the list of VIP guests