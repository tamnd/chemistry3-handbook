/* A1, chapter 14: one laboratory, two control samples and one unknown sample, with a knob for the shift and one for the tilt; see figure.yaml. */
chbFigure("turn-the-knobs", (function () {
  var W = 420, H = 290, LEFT = 52, RIGHT = 292, TOP = 24, LOW = 244, KNOWN = [15.4, 46.2], FOUND = [23.8, 53.4], SAMPLE = 62.2;
  var DOT = "#1D4ED8", CONTROL = "#B45309", LINE = "#6B7280", GAP = "#BE123C";

  function X(x) { return LEFT + (RIGHT - LEFT) * x / 90; }
  function Y(y) { return LOW - (LOW - TOP) * y / 90; }
  function clean(x, v) { return (x - v.a) / v.b; }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function path(points, colour, w, dash) {
    return '<path fill="none" stroke-linejoin="round" stroke-width="' + w + '"' + (dash ? ' stroke-dasharray="5 4"' : "") + ' style="' + ink("stroke", colour) + '" d="M' +
      points.map(function (p) { return X(p[0]).toFixed(1) + " " + Y(p[1]).toFixed(1); }).join("L") + '"/>';
  }
  function word(x, y, s, side, colour) {
    return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '"' + (colour ? ' style="' + ink("fill", colour) + '"' : "") + ">" + s + "</text>";
  }
  function tick(a, b, c, d) { return '<line class="axis" x1="' + a.toFixed(1) + '" y1="' + b.toFixed(1) + '" x2="' + c.toFixed(1) + '" y2="' + d.toFixed(1) + '"/>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var one = clean(FOUND[0], v), two = clean(FOUND[1], v), p = one - KNOWN[0], q = two - KNOWN[1];
      return { one: one, two: two, sample: clean(SAMPLE, v), say: Math.abs(p) < 0.5 && Math.abs(q) < 0.5 ? "home" : Math.abs(p - q) < 1.5 ? "shift" : "tilt" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", k, y, at = [m.one, m.two];
      out.push(tick(LEFT, TOP - 4, LEFT, LOW), tick(LEFT, LOW, RIGHT + 4, LOW));
      for (k = 0; k <= 80; k += 20) out.push(tick(LEFT - 4, Y(k), LEFT, Y(k)), word(LEFT - 8, Y(k) + 4, String(k), "end"), tick(X(k), LOW, X(k), LOW + 4), word(X(k), LOW + 18, String(k)));
      out.push(word(LEFT + 6, 14, vi ? "tìm được, sau khi hiệu chỉnh, µmol/L" : "found, after the correction, µmol/L", "start"), word(RIGHT, LOW + 38, vi ? "cái có ở đó, µmol/L" : "what is there, µmol/L", "end"));
      out.push(path([[0, 0], [90, 90]], LINE, 1.6, true));
      out.push(path([[0, m.sample], [m.sample, m.sample], [m.sample, 0]], DOT, 1.8), word(RIGHT + 12, Y(m.sample) + 4, (vi ? "mẫu: " : "sample: ") + t.num(m.sample, 1), "start", DOT));
      for (k = 0; k < 2; k++) {
        y = Y(at[k]);
        out.push(path([[KNOWN[k], KNOWN[k]], [KNOWN[k], at[k]]], GAP, 2));
        out.push('<rect x="' + (X(KNOWN[k]) - 5).toFixed(1) + '" y="' + (y - 5).toFixed(1) + '" width="10" height="10" style="' + ink("fill", CONTROL) + '"/>');
      }
      out.push(word(RIGHT + 12, LOW - 24, vi ? "hai mẫu kiểm soát" : "two controls", "start", CONTROL), '<rect x="' + (RIGHT - 4) + '" y="' + (LOW - 33) + '" width="10" height="10" style="' + ink("fill", CONTROL) + '"/>');
      return out.join("");
    },
  };
})());
