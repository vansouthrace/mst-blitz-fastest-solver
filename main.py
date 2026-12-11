import os

def main():
    in_dir = "/input"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if n == 1:
        out = "0"
    elif m == 0:
        out = "-1"
    else:
        edges = []
        app = edges.append
        idx = 2
        for _ in range(m):
            u = nums[idx]; v = nums[idx + 1]; w = nums[idx + 2]
            idx += 3
            if u != v:
                app((w, u, v))
        edges.sort()
        parent = list(range(n))
        size = [1] * n
        par = parent
        sz = size
        total = 0
        taken = 0
        need = n - 1
        for w, u, v in edges:
            # find u with path halving
            ru = u
            while par[ru] != ru:
                par[ru] = par[par[ru]]
                ru = par[ru]
            rv = v
            while par[rv] != rv:
                par[rv] = par[par[rv]]
                rv = par[rv]
            if ru != rv:
                if sz[ru] < sz[rv]:
                    ru, rv = rv, ru
                par[rv] = ru
                sz[ru] += sz[rv]
                total += w
                taken += 1
                if taken == need:
                    break
        out = str(total) if taken == need else "-1"
    case_id = name[:-3] if name.endswith(".in") else name
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", case_id + ".out"), "w") as f:
        f.write(out + "\n")

if __name__ == "__main__":
    main()
