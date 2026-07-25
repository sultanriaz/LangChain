import tiktoken

# Example text
text = "Hello, how are you doing today?"

# Count tokens
encoding = tiktoken.get_encoding("cl100k_base")
tokens = encoding.encode(text)

print(f"Original text: {text}")
print(f"Number of tokens: {len(tokens)}")
print(f"Token IDs: {tokens}")
print(f"Decoded tokens: {[encoding.decode([t]) for t in tokens]}")
# Output: ['Hello', ',', ' how', ' are', ' you', ' doing', ' today', '?']