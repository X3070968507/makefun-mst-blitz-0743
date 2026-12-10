import os


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()

    nums = map(int, data.split())
    n = next(nums)
    next(nums)  # m: the edge lines themselves carry the count
    # Pack each edge into one int: weight in the high bits (w < 2**62),
    # then u and v (each < 50000 < 2**16). Sorting ints is the fastest
    # ordering available, and it orders by weight first.
    edges = sorted((w << 32) | (u << 16) | v for u, v, w in zip(nums, nums, nums))

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for e in edges:
        u = e >> 16 & 65535
        v = e & 65535
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        if u == v:
            continue
        if size[u] < size[v]:
            u, v = v, u
        parent[v] = u
        size[u] += size[v]
        total += e >> 32
        taken += 1
        if taken == need:
            break

    answer = total if taken == need else -1
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + name[:-3] + ".out", "w") as f:
        f.write(str(answer) + "\n")


main()
