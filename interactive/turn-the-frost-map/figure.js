/* I1, chapter 3: one map out of six, point by point. See figure.yaml. */
chbFigure("turn-the-frost-map", (function () {
  var W = 440, H = 290, PULL = "#1D4ED8", HILL = "#B3471B", VALLEY = "#0F6868";
  var ALL = [
    ["Cl", [[-1, "Cl⁻", -1.3601], [0, "Cl₂", 0.0], [1, "HClO", 1.6296], [3, "HClO₂", 4.9765], [5, "ClO₃⁻", 7.2906], [7, "ClO₄⁻", 9.7424]]],
    ["N", [[-3, "NH₄⁺", -0.822], [-2, "N₂H₅⁺", 0.4275], [0, "N₂", 0.0], [1, "N₂O", 1.7688], [2, "NO", 3.3547], [3, "HNO₂", 4.3909], [5, "NO₃⁻", 6.246]]],
    ["O", [[-2, "H₂O", -2.4577], [-1, "H₂O₂", -0.6946], [0, "O₂", 0.0]]],
    ["S", [[-2, "H₂S", -0.2884], [0, "S", 0.0], [4, "SO₂", 1.7991], [6, "SO₄²⁻", 2.1142]]],
    ["P", [[-3, "PH₃", 0.1389], [0, "P", 0.0], [5, "H₃PO₄", -2.0109]]],
    ["Mn", [[0, "Mn", 0.0], [2, "Mn²⁺", -2.3641], [3, "Mn₂O₃", -0.8795], [4, "MnO₂", 0.0945], [7, "MnO₄⁻", 5.1958]]]
  ];
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, at, cls) { return '<text class="' + (cls || "lab") + '" text-anchor="' + (at || "start") + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '">' + s + "</text>"; }
  function X(z) { return 80 + (z + 3) * 34.5; }
  function Y(h) { return 24 + (10.4 - h) * 17.2; }
  function at(v) { return Math.min(ALL[v.element][1].length, v.point) - 1; }
  function kind(e, i) {
    var p = ALL[e][1], a = p[i - 1], q = p[i], b = p[i + 1];
    if (!e && q[0] > 0) return "number";
    if (!a || !b) return "end";
    return q[2] > a[2] + (b[2] - a[2]) * (q[0] - a[0]) / (b[0] - a[0]) ? "hill" : "valley";
  }
  function trace(p, style) { return '<polyline points="' + p.map(function (q) { return X(q[0]).toFixed(1) + "," + Y(q[2]).toFixed(1); }).join(" ") + '" style="fill:none;' + style + '"/>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var i = at(v), q = ALL[v.element][1][i];
      return { z: q[0], h: q[2], say: kind(v.element, i) };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, p = ALL[v.element][1], n = at(v), q = p[n];
      var hex = m.say === "hill" ? HILL : m.say === "valley" ? VALLEY : PULL;
      for (i = -2; i <= 10; i += 2) {
        out.push('<line class="grid" x1="56" y1="' + Y(i).toFixed(1) + '" x2="' + (W - 12) + '" y2="' + Y(i).toFixed(1) + '"/>');
        out.push(word(50, Y(i) + 4, (i < 0 ? "−" : "") + Math.abs(i), "end", "num"));
      }
      for (i = -3; i <= 7; i++) out.push(word(X(i), H - 14, (i < 0 ? "−" : i ? "+" : "") + Math.abs(i), "middle", "num"));
      out.push(word(12, 14, "h (V)", "start", "num"));
      ALL.forEach(function (r, k) { if (k !== v.element) out.push(trace(r[1], "stroke-width:1.2;stroke-opacity:0.28;stroke:var(--ink, #1a1a1a)")); });
      if (m.say === "hill" || m.say === "valley") out.push(trace([p[n - 1], p[n + 1]], "stroke-width:2;stroke-dasharray:6 4;" + ink("stroke", hex)));
      out.push(trace(p, "stroke-width:2.8;" + ink("stroke", PULL)));
      p.forEach(function (r) { out.push('<circle cx="' + X(r[0]).toFixed(1) + '" cy="' + Y(r[2]).toFixed(1) + '" r="4.2" style="stroke:none;' + ink("fill", PULL) + '"/>'); });
      out.push('<circle cx="' + X(q[0]).toFixed(1) + '" cy="' + Y(q[2]).toFixed(1) + '" r="7" style="stroke-width:3;' + ink("stroke", hex) + ";" + (m.say === "valley" ? "fill:var(--paper, #ffffff)" : ink("fill", hex)) + '"/>');
      out.push(word(X(q[0]) + (n ? -8 : 10), Y(q[2]) + (m.say === "valley" ? 22 : -13), q[1], n ? "end" : "start"));
      out.push(word(W - 14, 16, ALL[v.element][0], "end"));
      return out.join("");
    }
  };
})());
