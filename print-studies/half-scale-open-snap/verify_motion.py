"""Check interference at sampled poses, export true journal/keeper sections and record the limits."""
import json
import numpy as np
from build_study import OUT, WORK, CODES, SITES, RAD, GAP, BACK_RADIUS, AZ, load_npz, mount, trim_box, old


def overlap(a, b):
    return max(0., (a ^ b).volume())


def section(part, side, station, window=(-6, -5, 8, 13)):
    origin, radial, tangent = map(np.array, SITES[side])
    local = part.transform([[*radial, 0, -origin @ radial], [0, 0, 1, 0],
                            [*tangent, 0, -origin @ tangent]])
    left, bottom, right, top = window
    outline = local.slice(station) ^ old.cross([(left, bottom), (right, bottom), (right, top), (left, top)])
    mesh = outline.extrude(.12).to_mesh()
    return dict(v=mesh.vert_properties[:, :3], f=mesh.tri_verts)


def flex(tab, side, travel, shoulder):
    normal = np.array(SITES[side][1])
    def bend(points):
        p = points.copy()
        u = np.clip((p[:, 2] + 7.25) / (shoulder + 7.25), 0, 1)
        fraction = .5*u*u*(3-u) + np.maximum(0, (p[:, 2]-shoulder)/(shoulder+7.25))*1.5
        p[:, :2] -= travel * fraction[:, None] * normal
        return p
    return tab.warp_batch(bend)


def main():
    pivot = np.array((0., SITES["Back"][0][1] + BACK_RADIUS, AZ))
    def swing(lid, degrees, feed=0):
        return lid.translate((0, -feed, 0)).translate(-pivot).rotate((-degrees, 0, 0)).translate(pivot)
    report = {}
    for code in CODES:
        wall, lid = [load_npz(WORK/f"{code}-{i}.npz") for i in (0, 1)]
        side, station = ("Back", 16) if code == "hybrid" else ("Front", 2.7)
        for i, part in enumerate((wall, lid)):
            np.savez_compressed(WORK/f"section-{code}-{i}.npz", **section(part, side, station))
            low, high = part.bounding_box()[2::3]
            previous = None
            for height in np.arange(low+.10, high, .20):
                layer = part.slice(float(height))
                if previous is not None:
                    for island in layer.decompose():
                        assert island.area() <= .01 or (previous ^ island).area() > 1e-5, (code, i, height)
                previous = layer
        seated = overlap(wall, lid)
        blocked = overlap(wall, lid.translate((0, 0, .60)))
        assert seated < 1e-5 and blocked > 2
        result = dict(seated_overlap_mm3=round(seated, 6), straight_lift_overlap_at_0_60_mm3=round(blocked, 3),
                      unsupported_new_layer_islands_above_0_01_mm2=0)
        report[code] = result
        if code == "control":
            continue
        if code == "hybrid":
            steps = [("Back", 16, swing(lid, 25, 6)), ("Back", 16, swing(lid, 25)),
                     ("Back", 16, lid), ("Front", 2.7, lid)]
            for step, (end, offset, pose) in enumerate(steps):
                for i, part in enumerate((wall, pose)):
                    np.savez_compressed(WORK/f"hinge-step-{step}-{i}.npz",
                                        **section(part, end, offset, (-8, -5, 9, 14)))
            tab = wall ^ mount(trim_box(-6, 0, 6, 14, 48), "Front")
            fixed = wall - tab
            bent = flex(tab, "Front", 1.92, 7.30)
            insert = [overlap(wall, swing(lid, 25, float(d))) for d in np.linspace(9, 0, 37)]
            near = [swing(lid, float(a)) for a in np.linspace(0, 25, 101)]
            closing = [max(overlap(bent, pose), overlap(fixed, pose)) for pose in near]
            recovery = [overlap(flex(tab, "Front", float(d), 7.30), lid) for d in np.linspace(0, 1.92, 33)]
            # Axial cheeks should stop drift to either side when the front is disengaged.
            axial = [overlap(wall, swing(lid, 25).translate((d, 0, 0))) for d in (-.60, .60)]
            assert min(axial) > 1
            result.update(rear_feed_mm=9, feed_angle_degrees=25, front_trial_deflection_mm=1.92,
                          axial_stop_overlap_at_plus_minus_0_60_mm3=[round(q,3) for q in axial])
            checks = insert + closing + recovery
        else:
            fixed = wall
            moving = []
            for side in SITES:
                tab = wall ^ mount(trim_box(-5, 0, 5, 12, 12.03), side)
                fixed -= tab
                moving.append((side, tab))
            bent = [flex(tab, side, 1., AZ) for side, tab in moving]
            checks = []
            for h in np.linspace(0, 8, 41):
                pose = lid.translate((0, 0, float(h)))
                checks.extend(overlap(part, pose) for part in [fixed, *bent])
            for d in np.linspace(0, 1, 21):
                checks.extend(overlap(flex(tab, side, float(d), AZ), lid) for side, tab in moving)
            result.update(radial_trial_deflection_mm=1., sampled_reverse_path_with_flex=True)
        assert max(checks) < 1e-5, (code, max(checks), np.argmax(checks))
        result["max_sampled_insertion_or_recovery_overlap_mm3"] = round(max(checks), 6)
    (OUT/"motion-results.json").write_text(json.dumps(report, indent=2)+"\n", encoding="utf-8")
    print(report)


if __name__ == "__main__":
    main()

