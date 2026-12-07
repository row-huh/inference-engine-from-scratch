import struct
import json

safetensors_file = open('Llama-3.2-1B-Instruct/model.safetensors', "rb")

# notes for roha
# <Q is to just interpret
with open("Llama-3.2-1B-Instruct/model.safetensors", "rb") as f:
    header_size = struct.unpack("<Q", f.read(8))[0]
    header = f.read(header_size)

print(header_size)
print("HEADEWR", json.loads(header))
print("HEADER but prettier", json.dumps(json.loads(header), indent=4))
