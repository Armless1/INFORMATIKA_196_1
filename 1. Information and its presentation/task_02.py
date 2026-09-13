def bytes_to_kilobytes(a):
    return a/1024
def kilobytes_to_bytes(b):
    return b*1024

if __name__ == "__main__":
    print(kilobytes_to_bytes(2))
    print(bytes_to_kilobytes(2048))

