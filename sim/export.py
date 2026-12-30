"""Export a verified NAND witness to structural Verilog and an SVG netlist.

The exporter does not search or supply a target solution. P0 outputs are not an
RTL implementation of the adaptive fabric or proof of synthesized hardware.
"""
from html import escape
from pathlib import Path
from sim.discovery import INPUTS, Result, search, verify


def export_verilog(result: Result, module: str = "p0_discovered") -> str:
    if not verify(result):
        raise ValueError("expected a verified primitive witness")
    names = dict(zip(INPUTS, ("a", "b")))
    lines = [f"module {module}(input wire a, input wire b, output wire y);"]
    for i, n in enumerate(result.nodes):
        name = f"n{i}"
        lines.extend([f"    wire {name};", f"    assign {name} = ~({names[n.a]} & {names[n.b]});"])
        names[n.value] = name
    lines += [f"    assign y = {names[result.goal]};", "endmodule"]
    return "// Generated from an exhaustively verified P0 witness; not adaptive RTL.\n" + "\n".join(lines) + "\n"


def export_svg(result: Result) -> str:
    if not verify(result):
        raise ValueError("expected a verified primitive witness")
    values = {INPUTS[0]: ("A", 0, 0), INPUTS[1]: ("B", 0, 1)}
    layers = {0: 2}
    for i, n in enumerate(result.nodes):
        depth = max(values[n.a][1], values[n.b][1]) + 1
        slot = layers.get(depth, 0)
        values[n.value] = (f"NAND {i}", depth, slot)
        layers[depth] = slot + 1
    max_depth = max(layers)
    width = max(860, 200 + (max_depth + 1) * 160)
    height = max(420, 170 + max(layers.values()) * 95)
    def pos(v):
        _, d, s = values[v]
        return 90 + d*160, 152 + s*92
    elements = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">',
                '<rect width="100%" height="100%" rx="22" fill="#0c1d2f"/>',
                '<g font-family="Arial,sans-serif" fill="#eaf7fa"><text x="32" y="42" font-size="15" fill="#80d8ce">HYDROCHIP / P0 DISCOVERED NETLIST</text>',
                '<text x="32" y="82" font-size="26" font-weight="bold">Goal truth table → verified NAND network</text></g>',
                '<defs><marker id="arr" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0L7 3.5 0 7Z" fill="#75d7ce"/></marker></defs>']
    for n in result.nodes:
        tx, ty = pos(n.value)
        for j, v in enumerate((n.a, n.b)):
            sx, sy = pos(v)
            ey = ty + (-9 if j == 0 else 9)
            if values[n.value][1] - values[v][1] > 1:
                # Route longer hops outside intervening cells, not through blocks.
                bypass = 106 if values[v][2] == 0 else height - 87
                path = f"M{sx+49} {sy} H{sx+64} V{bypass} H{tx-70-j*8} V{ey} H{tx-50}"
            else:
                path = f"M{sx+49} {sy} H{tx-70-j*8} V{ey} H{tx-50}"
            elements.append(f'<path d="{path}" stroke="#75d7ce" stroke-width="2" fill="none" marker-end="url(#arr)"/>')
    for v, (label, depth, _) in values.items():
        x, y = pos(v)
        color = "#147d79" if v == result.goal else ("#274963" if depth else "#435f78")
        elements.append(f'<rect x="{x-49}" y="{y-27}" width="98" height="54" rx="8" fill="{color}" stroke="#8ac7cf"/>')
        elements.append(f'<text x="{x}" y="{y-2}" text-anchor="middle" fill="#fff" font-family="Arial" font-size="15" font-weight="bold">{escape(label)}</text><text x="{x}" y="{y+17}" text-anchor="middle" fill="#d5eef0" font-family="Arial" font-size="12">table {v:04b}</text>')
    x,y=pos(result.goal)
    elements.append(f'<path d="M{x+49} {y} H{x+79}" stroke="#75d7ce" stroke-width="2" marker-end="url(#arr)"/><text x="{x+86}" y="{y+5}" fill="#fff" font-family="Arial" font-size="15">Y</text>')
    elements.append(f'<text x="32" y="{height-32}" fill="#9bb4c6" font-family="Arial" font-size="14">Generated from the searched witness; all 4 input assignments checked. Not a physical chip layout.</text></svg>')
    return "\n".join(elements)+"\n"


def main():
    result=search(6)
    assert result is not None and verify(result)
    Path("experiments/generated").mkdir(parents=True, exist_ok=True)
    Path("experiments/generated/xor.v").write_text(export_verilog(result, "p0_discovered_xor"))
    Path("assets/p0-xor-netlist.svg").write_text(export_svg(result))


if __name__ == "__main__":
    main()
