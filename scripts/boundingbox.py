#!/usr/bin/env python3

filename = "ascii_segm_digimouse_corrige.txt"

bounds = {}

with open(filename, "r") as f:
    for line in f:
        p = line.split()
        if len(p) < 4:
            continue

        x = int(p[0])
        y = int(p[1])
        z = int(p[2])
        organ = int(p[3])

        if organ not in bounds:
            bounds[organ] = {
                "xmin": x, "xmax": x,
                "ymin": y, "ymax": y,
                "zmin": z, "zmax": z,
                "sumx": x, "sumy": y, "sumz": z,
                "count": 1
            }
        else:
            b = bounds[organ]
            b["xmin"] = min(b["xmin"], x)
            b["xmax"] = max(b["xmax"], x)
            b["ymin"] = min(b["ymin"], y)
            b["ymax"] = max(b["ymax"], y)
            b["zmin"] = min(b["zmin"], z)
            b["zmax"] = max(b["zmax"], z)
            b["sumx"] += x
            b["sumy"] += y
            b["sumz"] += z
            b["count"] += 1

for organ in sorted(bounds):
    b = bounds[organ]
    x_mean = b["sumx"] / b["count"]
    y_mean = b["sumy"] / b["count"]
    z_mean = b["sumz"] / b["count"]

    print(
        f"Organ {organ}: "
        f"x=({b['xmin']},{b['xmax']}), "
        f"y=({b['ymin']},{b['ymax']}), "
        f"z=({b['zmin']},{b['zmax']}), "
        f"mean=({x_mean:.2f},{y_mean:.2f},{z_mean:.2f}), "
        f"voxels={b['count']}"
    )
