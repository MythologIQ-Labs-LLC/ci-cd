"""Chapter 4 figure: useful, late and rejected requests in the constructed admission queue.

Reads proofs/results/admission-queues.json (issue 12). Every count, multiplier and
service total in the figure is computed from the queue rows; only titles, axis and
legend words are typed here.
"""
from build_experiment_figures import svg, text

SWEEP = ("R-m1", "R-m2", "R-m4", "B-m2")
POLICIES = (("unbounded", "Unbounded intake"), ("bounded", "Bounded, fail closed"))
SEGMENTS = (("useful", "Useful (within deadline)", "#2f6f4f"),
            ("late", "Late", "#d08c2b"),
            ("rejected", "Rejected at admission", "#94a3b8"))


def workload_label(name, offered):
    kind, multiple = name.split("-m")
    if kind == "R":
        return f"Steady, {multiple}x base rate ({offered} offered)"
    return f"Bursty, mean {multiple}x base rate ({offered} offered)"


def admission_figure(data):
    rows = {(r["workload"], r["policy"], r["workers"]): r for r in data["queue_rows"]}
    service, deadline = data["service"], data["deadline"]
    scale_max = max(rows[(w, p, 1)]["offered"] for w in SWEEP for p, _ in POLICIES)
    x0, bar_w, top, row_h, group_gap = 330, 360, 112, 30, 18
    body = [
        text(20, 30, "Constructed admission queue, one worker: what happens to offered requests", 18, "bold"),
        text(20, 52, f"Each request needs {service} virtual minutes of service and is useful only if delivered within "
                     f"{deadline} minutes of arrival.", 13, fill="#475569"),
        text(20, 70, f"Bar length counts requests (scale 0 to {scale_max}); the number at the right is service "
                     f"minutes used.", 13, fill="#475569"),
    ]
    lx = 20
    for _, label, colour in SEGMENTS:
        body.append(f'<rect x="{lx}" y="{82}" width="14" height="14" fill="{colour}"/>')
        body.append(text(lx + 20, 94, label, 12))
        lx += 26 + 8 * len(label)
    desc = []
    y = top
    for w in SWEEP:
        offered = rows[(w, "unbounded", 1)]["offered"]
        body.append(text(20, y + 14, workload_label(w, offered), 14, "bold"))
        y += 22
        for policy, plabel in POLICIES:
            r = rows[(w, policy, 1)]
            body.append(text(40, y + 15, plabel, 13))
            body.append(f'<rect x="{x0}" y="{y}" width="{bar_w}" height="20" fill="#eef1f4"/>')
            bx = x0
            parts = []
            for key, _, colour in SEGMENTS:
                width = round(bar_w * r[key] / scale_max)
                if width:
                    body.append(f'<rect x="{bx}" y="{y}" width="{width}" height="20" fill="{colour}"/>')
                    if width >= 22:
                        body.append(text(bx + width / 2, y + 15, str(r[key]), 12, anchor="middle",
                                         fill="white" if key != "rejected" else "#172033"))
                bx += width
                parts.append(f"{r[key]} {key}")
            body.append(text(x0 + bar_w + 10, y + 15, f"{r['busy']} service min", 12, fill="#475569"))
            desc.append(f"{w} {policy}: " + ", ".join(parts) + f", {r['busy']} service minutes")
            y += row_h
        y += group_gap
    two = [rows[(w, p, 2)] for w in SWEEP for p, _ in POLICIES]
    if all(r["useful"] == r["offered"] for r in two):
        note = "With two workers, both policies delivered every offered request in these four workloads as useful."
    else:
        note = "With two workers: " + "; ".join(f"{r['workload']} {r['policy']} {r['useful']} of {r['offered']} useful"
                                               for r in two)
    body.append(text(20, y, note, 12, fill="#475569"))
    body.append(text(20, y + 18, "Constructed fixture in virtual minutes, written by one author; predictions registered "
                                 "before the run.", 12, fill="#475569"))
    body.append(text(20, y + 36, "Not measured runtime, not billing and not a production rate.", 12, fill="#475569"))
    height = y + 52
    return svg(x0 + bar_w + 120, height,
               "Constructed admission queue: useful, late and rejected requests under unbounded and bounded intake",
               "; ".join(desc) + ". " + note + " Constructed fixture in virtual minutes, one author; "
               "not measured runtime or a production rate.", body)


FIGURES = {"04-admission-queues.svg": ("admission-queues.json", admission_figure)}
