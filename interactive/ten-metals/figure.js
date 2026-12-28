/* I2, chapter 9: ten metal ions with their first constants for the four halides. One is drawn strongly, a second one can stand beside it,
   and the rest stays grey. See figure.yaml. */
chbFigure("ten-metals", (function () {
  var W = 460, H = 300, X0 = 48, X1 = 330, TOP = 30, LOW = 262, MIN = -6, MAX = 14.5;
  var HUE = { H: "#0F6868", M: "#64748B", S: "#7C3AED" };
  var HAL = ["F", "Cl", "Br", "I"];
  // element, charge, class, the values for F, Cl, Br, I (null: the table has none), the places of the uncertain ones, name in English and Vietnamese, poisonous
  var LIST = [["Cr", "³⁺", "H", [5.2, 0.11, -2.02, -4.74], [2, 3], "chromium(III)", "chromium(III)", 0],
    ["Fe", "³⁺", "H", [6.04, 1.48, null, null], [], "iron(III)", "sắt(III)", 0],
    ["Cu", "²⁺", "M", [1.8, 0.2, null, null], [], "copper(II)", "đồng(II)", 0],
    ["Mn", "²⁺", "H", [1.6, 0.1, null, null], [], "manganese(II)", "manganese(II)", 0],
    ["Ni", "²⁺", "M", [1.4, 0.41, 0.5, null], [2], "nickel(II)", "nickel(II)", 0],
    ["Zn", "²⁺", "M", [1.3, 0.4, -0.07, -2.04], [3], "zinc(II)", "kẽm(II)", 0],
    ["Pb", "²⁺", "M", [1.85, 1.55, 1.7, 2.0], [], "lead(II)", "chì(II)", 1],
    ["Cd", "²⁺", "S", [1.2, 1.98, 2.15, 2.28], [], "cadmium(II)", "cadmium(II)", 1],
    ["Ag", "⁺", "S", [0.4, 3.31, 4.6, 6.6], [], "silver(I)", "bạc(I)", 0],
    ["Hg", "²⁺", "S", [1.57, 7.3, 9.61, 13.41], [], "mercury(II)", "thuỷ ngân(II)", 1]];

  function px(k) { return X0 + (X1 - X0) * (k + 0.5) / 4; }
  function py(v) { return LOW - (LOW - TOP) * (v - MIN) / (MAX - MIN); }
  function lit(c) { return "fill:color-mix(in srgb, " + c + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, side, style) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + side + '" style="' + (style || "") + '">' + s + "</text>"; }
  function line(a, b, c, d, style) { return '<line x1="' + a.toFixed(1) + '" y1="' + b.toFixed(1) + '" x2="' + c.toFixed(1) + '" y2="' + d.toFixed(1) + '" style="' + style + '"/>'; }
  function draw(r, hue, width, size, dash) {
    var pts = [], out = "";
    r[3].forEach(function (v, k) { if (v !== null) pts.push([px(k), py(v), r[4].indexOf(k) >= 0]); });
    out += '<polyline points="' + pts.map(function (p) { return p[0].toFixed(1) + "," + p[1].toFixed(1); }).join(" ") + '" fill="none" stroke="' + hue + '" stroke-width="' + width + '"' + (dash ? ' stroke-dasharray="6 4"' : "") + "/>";
    pts.forEach(function (p) { out += '<circle cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) + '" r="' + size + '" style="fill:' + (p[2] ? "var(--paper, #ffffff)" : hue) + ";stroke:" + hue + ';stroke-width:1.6"/>'; });
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = LIST[v.metal - 1], s = Math.round(100 * (r[3][1] - r[3][0])) / 100;
      return { f: r[3][0], cl: r[3][1], s: s, say: s < -2 ? "falls" : s < -0.5 ? "little" : s < 0 ? "flat" : s < 2 ? "bit" : "rises" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", ink = "stroke:var(--ink, #1a1a1a);stroke-width:1.3", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      out.push(line(X0, TOP, X0, LOW, ink), line(X0, LOW, X1, LOW, ink), line(X0, py(0), X1, py(0), "stroke:#94A3B8;stroke-width:1"));
      for (k = -5; k <= 10; k += 5) out.push(line(X0 - 5, py(k), X0, py(k), ink), word(X0 - 9, py(k) + 5, String(k).replace("-", "−"), "end"));
      out.push(word(X0 - 4, TOP - 11, 'log <tspan font-style="italic">K</tspan>₁', "start"));
      HAL.forEach(function (h, i) { out.push(word(px(i), LOW + 20, h + "⁻", "middle")); });
      LIST.forEach(function (r, i) { if (i + 1 !== v.metal && i + 1 !== v.other) out.push(draw(r, "#CBD5E1", 1.2, 2.6)); });
      var show = [[v.metal, 0]];
      if (v.other && v.other !== v.metal) { show.push([v.other, 1]); out.push(draw(LIST[v.other - 1], HUE[LIST[v.other - 1][2]], 1.8, 4, true)); }
      out.push(draw(LIST[v.metal - 1], HUE[LIST[v.metal - 1][2]], 3, 5));
      show.forEach(function (q) {
        var r = LIST[q[0] - 1], y = 58 + 104 * q[1], hue = HUE[r[2]], x = 346;
        out.push(line(x, y - 18, x + 40, y - 18, "stroke:" + hue + ";stroke-width:" + (q[1] ? "1.8;stroke-dasharray:6 4" : 3)));
        out.push(word(x, y + 4, r[0] + r[1], "start", "font-weight:bold;" + lit(hue)), word(x, y + 24, vi ? r[6] : r[5], "start"));
        out.push(word(x, y + 44, vi ? { H: "cứng", M: "giữa", S: "mềm" }[r[2]] : { H: "hard", M: "middle", S: "soft" }[r[2]], "start", lit(hue)));
        if (r[7]) out.push(word(x, y + 64, vi ? "độc" : "poisonous", "start", lit("#BE123C")));
      });
      return out.join("");
    },
  };
})());
