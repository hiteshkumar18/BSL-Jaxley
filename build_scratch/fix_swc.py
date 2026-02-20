import numpy as np

in_file = "/global/homes/h/hitesh/build_scratch/output/morphology_export.swc"
out_file = "/global/homes/h/hitesh/build_scratch/output/morphology_fixed.swc"

lines = []
with open(in_file) as f:
    for line in f:
        if line.strip() and not line.startswith("#"):
            lines.append(line.strip().split())

data = np.array(lines, dtype=float)

ids = data[:, 0].astype(int)
parents = data[:, 6].astype(int)

roots = ids[parents == -1]
print("Roots:", roots)

main_root = roots[0]

# Reattach other roots to main root
for r in roots[1:]:
    data[data[:, 0] == r, 6] = main_root

# Write back
with open(out_file, "w") as f:
    for row in data:
        f.write(
            "%d %d %.6f %.6f %.6f %.6f %d\n"
            % (
                int(row[0]),
                int(row[1]),
                row[2],
                row[3],
                row[4],
                row[5],
                int(row[6]),
            )
        )

print("Wrote:", out_file)
