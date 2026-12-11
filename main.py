import json
import os

_TR = bytes.maketrans(b" \n", b",,")


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = os.listdir(in_dir)
    in_name = names[0]
    with open(os.path.join(in_dir, in_name), "rb") as f:
        data = f.read()
    s = data.translate(_TR)[:-1]
    nums = json.loads(b"[" + s + b"]")
    n = nums[0]
    m = nums[1]
    if n == 1:
        ans = 0
    elif m < n - 1:
        ans = -1
    else:
        us = nums[2::3]
        vs = nums[3::3]
        ws = nums[4::3]
        seen = set(us)
        seen.update(vs)
        if len(seen) < n:
            ans = -1
        else:
            order = sorted(range(m), key=ws.__getitem__)
            parent = [-1] * n
            total = 0
            taken = 0
            need = n - 1
            for i in order:
                w = ws[i]
                u = us[i]
                v = vs[i]
                while parent[u] >= 0:
                    p = parent[u]
                    if parent[p] >= 0:
                        parent[u] = parent[p]
                    u = p
                ru = u
                while parent[v] >= 0:
                    p = parent[v]
                    if parent[p] >= 0:
                        parent[v] = parent[p]
                    v = p
                rv = v
                if ru != rv:
                    if parent[ru] > parent[rv]:
                        ru, rv = rv, ru
                    parent[ru] += parent[rv]
                    parent[rv] = ru
                    total += w
                    taken += 1
                    if taken == need:
                        break
            ans = total if taken == need else -1
    out_name = in_name[:-3] + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write(str(ans) + "\n")


main()
