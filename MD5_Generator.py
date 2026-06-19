from Cryptodome.Hash import MD5
message="look"
h=MD5.new()
h.update(message.encode())
print(h.hexdigest())
