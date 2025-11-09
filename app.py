# Set and get a value
r.set('greeting', 'Hello from Docker Compose + Redis!')
message = r.get('greeting').decode()

print(" Connected to Redis successfully!")
print(" Stored message:", message)