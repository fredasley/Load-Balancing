# --- Step 2: Implement Round Robin Algorithm ---
print("--- Round Robin ---")
# define your servers
servers_rr = ["server1", "server2", "server3"]

index = 0

def round_robin():
    global index
    # Assign the current server
    server = servers_rr[index]
    # Update index
    index = (index + 1) % len(servers_rr)
    return server

# Simulate 20 requests:
for i in range(20):
    print("Request", i+1, "handled by", round_robin())


# --- Step 3: Implement Weighted Round Robin Algorithm ---
print("\n--- Weighted Round Robin ---")
# Define Weighted Servers
servers_wrr = [("Server1", 3), ("Server2", 1), ("Server3", 2)]

# Convert weights into repeated entries
weighted_list = []
# Expand servers based on weight
for server, weight in servers_wrr:
    for _ in range(weight):
        weighted_list.append(server)

wrr_index = 0
def weighted_round_robin():
    global wrr_index
    # Apply round robin on weighted_list
    server = weighted_list[wrr_index]
    wrr_index = (wrr_index + 1) % len(weighted_list)
    return server

# Simulate 20 requests
for i in range(20):
    print("Request", i+1, "handled by", weighted_round_robin())


# --- Step 4: Implement Least Connections Algorithm ---
print("\n--- Least Connections ---")
# Initialize connections
servers_lc = {
    "Server1": 0,
    "Server2": 0,
    "Server3": 0
}

def least_connections():
    # Find server with minimum connections
    min_server = min(servers_lc, key=servers_lc.get)
    # Increment its connection count
    servers_lc[min_server] += 1
    return min_server

# Simulate 20 requests
for i in range(20):
    server_assigned = least_connections()
    print("Request", i+1, "handled by", server_assigned, f"(Current load: {servers_lc})")
    
    # After every few requests, reduce some connection counts to simulate requests completing
    if (i + 1) % 4 == 0:
        print("   --> Simulating some connections closing...")
        # Simulating random connections closing for demonstration
        if servers_lc["Server1"] > 0: servers_lc["Server1"] -= 1
        if servers_lc["Server2"] > 0: servers_lc["Server2"] -= 1
        if servers_lc["Server3"] > 0: servers_lc["Server3"] -= 1

print("\nFinal connection counts:", servers_lc)
