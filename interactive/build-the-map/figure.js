/* I1, chapter 3: the map of chlorine at pH 0, one point after the other. See figure.yaml. */
chbFigure("build-the-map", (function () {
  var W = 440, H = 290, PULL = "#1D4ED8", OK = "#0F6868", MINE = "#B3471B";
  var NAME = ["Cl⁻", "HClO", "HClO₂", "ClO₃⁻", "ClO₄⁻"], Z = [-1, 1, 3, 5, 7], HIGH = [-1.3601, 1.6296, 4.9765, 7.2906, 9.7424];
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, at, cls) { return '<text class="' + (cls || "lab") + '" text-anchor="' + (at || "start") + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '">' + s + "</text>"; }
  function X(z) { return 78 + (z + 1) * 41; }
  function Y(h) { return 20 + (11 - h) * 18; }
  function before(i) { return i < 2 ? [0, 0] : [Z[i - 1], HIGH[i - 1]]; }
  function slope(i, h) { var b = before(i); return (h - b[1]) / (Z[i] - b[0]); }
  function bar(a, b, hex, dash) { return '<line x1="' + X(a[0]) + '" y1="' + Y(a[1]).toFixed(1) + '" x2="' + X(b[0]) + '" y2="' + Y(b[1]).toFixed(1) + '" style="stroke-width:2.6;' + (dash ? "stroke-dasharray:6 4;" : "") + ink("stroke", hex) + '"/>'; }
  function spot(p, hex) { return '<circle cx="' + X(p[0]) + '" cy="' + Y(p[1]).toFixed(1) + '" r="5" style="stroke:none;' + ink("fill", hex) + '"/>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = slope(v.point, v.height), e = slope(v.point, HIGH[v.point]);
      return { slope: s, need: e, say: Math.abs(s - e) < 0.03 ? "hit" : s < e ? "low" : "high" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, last = [0, 0], hex = m.say === "hit" ? OK : MINE;
      for (i = -2; i <= 10; i += 2) {
        out.push('<line class="grid" x1="56" y1="' + Y(i) + '" x2="' + (W - 12) + '" y2="' + Y(i) + '"/>');
        out.push(word(50, Y(i) + 4, (i < 0 ? "−" : "") + Math.abs(i), "end", "num"));
      }
      for (i = -1; i <= 7; i++) out.push(word(X(i), H - 14, (i < 0 ? "−" : i ? "+" : "") + Math.abs(i), "middle", "num"));
      out.push(word(12, 14, "h (V)", "start", "num"));
      if (v.point > 0) out.push(bar([Z[0], HIGH[0]], last, PULL), spot([Z[0], HIGH[0]], PULL), word(X(-1) + 10, Y(HIGH[0]) + 14, NAME[0]));
      for (i = 1; i < v.point; i++) {
        out.push(bar(last, [Z[i], HIGH[i]], PULL), spot([Z[i], HIGH[i]], PULL), word(X(Z[i]) - 8, Y(HIGH[i]) - 9, NAME[i], "end"));
        last = [Z[i], HIGH[i]];
      }
      out.push(spot([0, 0], PULL), word(X(0) - 8, Y(0) - 9, "Cl₂", "end"));
      out.push(bar(before(v.point), [Z[v.point], v.height], hex, m.say !== "hit"), spot([Z[v.point], v.height], hex));
      out.push(word(X(Z[v.point]) + (v.point ? -8 : 10), Y(v.height) + (v.point ? -9 : 14), NAME[v.point] + "  " + (v.height < 0 ? "−" : "") + t.num(Math.abs(v.height), 2), v.point ? "end" : "start"));
      return out.join("");
    }
  };
})());
