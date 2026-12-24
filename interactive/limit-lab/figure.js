/* P1, chapter 3: two bars of amount divided by coefficient, and the gas against the acid for one mass of soda. The
   colours are those of figs/P1/_p1_03.py, mixed with the ink of the page so that they are light on a dark page. */
chbFigure("limit-lab", (function () {
  var W = 420, H = 300, X0 = 52, UNIT = 16;                                              // px for 1 mmol
  var GX = 52, GY = 268, GW = 340, GH = 150, XM = 4, YM = 2.4;                             // the graph, in g
  var SODA = 84.006, ACID = 192.123, GAS = 44.009;                                        // g/mol
  var C = { soda: "#B45309", acid: "#3F7D20", gas: "#1D4ED8" };
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 74%, var(--ink, #1a1a1a))"'; }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "acid" },
    model: function (v) {
      var a = 1000 * v.soda / SODA / 3, b = 1000 * v.acid / ACID, runs = Math.min(a, b);   // mmol
      var left = a > b ? v.soda - 3 * runs * SODA / 1000 : v.acid - runs * ACID / 1000;
      return { a: a, b: b, runs: runs, gas: 3 * runs * GAS / 1000, left: left, say: b === 0 ? "none" : a > b ? "acid" : "soda" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i;
      function px(g) { return GX + GW * g / XM; }
      function py(g) { return GY - GH * g / YM; }
      [["soda", m.a, 12], ["acid", m.b, 42]].forEach(function (r) {
        var short = r[1] === m.runs;
        out.push('<text class="lab" x="' + (X0 - 6) + '" y="' + (r[2] + 15) + '" text-anchor="end">' + r[0] + "</text>");
        out.push('<rect x="' + X0 + '" y="' + r[2] + '" width="' + t.f2(UNIT * r[1]) + '" height="22" fill="' + C[r[0]] + '" fill-opacity="' + (short ? 0.5 : 0) +
          '" stroke-width="1.3" ' + (short ? "" : 'stroke-dasharray="4 3" ') + ink("stroke", C[r[0]]) + "/>");
        out.push('<text x="' + t.f2(X0 + UNIT * r[1] + 5) + '" y="' + (r[2] + 15) + '" font-size="12" ' + ink("fill", C[r[0]]) + ">" + t.num(r[1], 1) + "</text>");
      });
      out.push('<line class="axis" stroke-dasharray="2 3" x1="' + t.f2(X0 + UNIT * m.runs) + '" y1="6" x2="' + t.f2(X0 + UNIT * m.runs) + '" y2="72"/>');
      out.push('<text class="num" x="' + X0 + '" y="82">' + (t.lang === "vi" ? "lượng chất chia hệ số, mmol" : "amount divided by coefficient, mmol") + "</text>");
      for (i = 0; i <= 4; i += 1) {
        out.push('<line class="' + (i ? "grid" : "axis") + '" x1="' + px(i) + '" y1="' + (GY - GH) + '" x2="' + px(i) + '" y2="' + GY + '"/>');
        out.push('<text class="num" x="' + px(i) + '" y="' + (GY + 14) + '" text-anchor="middle">' + i + "</text>");
      }
      for (i = 0; i <= 2; i += 1) {
        out.push('<line class="' + (i ? "grid" : "axis") + '" x1="' + GX + '" y1="' + t.f2(py(i)) + '" x2="' + (GX + GW) + '" y2="' + t.f2(py(i)) + '"/>');
        out.push('<text class="num" x="' + (GX - 6) + '" y="' + t.f2(py(i) + 4) + '" text-anchor="end">' + i + "</text>");
      }
      var bend = m.a * ACID / 1000, top = 3 * m.a * GAS / 1000, end = Math.min(bend, XM);
      out.push('<polyline fill="none" stroke-width="2.2" points="' + [[0, 0], [end, top * end / bend], [XM, top * end / bend]].map(function (p) {
        return t.f2(px(p[0])) + "," + t.f2(py(p[1])); }).join(" ") + '" ' + ink("stroke", C.gas) + "/>");
      out.push('<circle cx="' + t.f2(px(v.acid)) + '" cy="' + t.f2(py(m.gas)) + '" r="5.5" ' + ink("fill", C.gas) + "/>");
      out.push('<text class="lab" x="' + (GX + 4) + '" y="' + (GY - GH - 6) + '">CO₂, g</text>');
      out.push('<text class="lab" x="' + (GX + GW) + '" y="' + (H - 4) + '" text-anchor="end">' + "citric acid, g" + "</text>");
      return out.join("");
    },
  };
})());
