import os

for name in os.listdir("/input"):
    lines = open("/input/" + name)
    next(lines)
    out = []
    for line in lines:
        r, c = map(int, line.split())
        w = c + 1
        grid = "".join(next(lines) for _ in range(r))
        cells = {i for i, x in enumerate(grid) if x in ".E"}
        queue = {grid.find("S")}
        end = grid.find("E")
        step = 0
        while queue and end in cells:
            queue = {p + d for p in queue for d in (1, -1, w, -w)} & cells
            cells -= queue
            step += 1
        out.append(str(step if queue else -1))
    open("/output/" + name[:-2] + "out", "w").write("\n".join(out) + "\n")
