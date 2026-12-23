/* P3, chapter 14: an oxide splits, carbon burns to CO, and the sum of both, each for 1 mol of O2. The reader chooses the oxide and the
   temperature. The values are from data/P3/oxides (Robie and Hemingway 1995). The still twin is figs/P3/p3-14-add-two-lines.py. */
chbFigure("add-two-lines", (function () {
  var W = 430, H = 270, X0 = 46, X1 = 276, Y0 = 236, Y1 = 22, LOW = -600, TOP = 1200, UP = "#B45309", PAY = "#1D4ED8", SUM = "#0F6868";
  var G = {
    "Cu2O": [-295.6, -280, -264.8, -249.8, -234.8, -220, -205.4, -191, -176.6, -162.4, -148.2, -132.4],
    "SnO2": [-515.8, -494.7, -474.1, -452.3, -430.8, -409.4, -388.2, -367.3, -346.5, -325.9, -305.4, -285.1],
    "Fe0.947O": [-489.8, -475.6, -462.2, -449.2, -436.2, -423.6, -410.8, -398, -385, -371.8, -358.6, -345.6],
    "ZnO": [-640.8, -620.2, -600.2, -580.4, -560.4, -538.8, -517, -495.4, -473.8, -448.4, -407.4, -366.8],
    "Al2O3": [-1054.9, -1033.5, -1012.5, -991.5, -970.7, -949.9, -929.3, -907.7, -885.5, -863.5, -841.5, -819.7],
    "CO": [-274.2, -292.4, -310.4, -328.4, -346.4, -364.4, -382, -399.8, -417.2, -434.6, -452, -469.2],
  };
  var ORE = ["Cu2O", "SnO2", "Fe0.947O", "ZnO", "Al2O3"], NAME = ["Cu₂O", "SnO₂", "wüstite", "ZnO", "Al₂O₃"];
  var BG = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
  function f1(q) { return q.toFixed(1); }
  function ink(kind, hex) { return 'style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, at, hex) {
    return '<text class="' + c + '" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (at || "middle") + '"' + (hex ? " " + ink("fill", hex) : "") + ">" + s + "</text>";
  }
  function line(x1, y1, x2, y2, hex, width, dash) {
    return '<line x1="' + f1(x1) + '" y1="' + f1(y1) + '" x2="' + f1(x2) + '" y2="' + f1(y2) + '" stroke-width="' + width + '" ' + (dash ? 'stroke-dasharray="' + dash + '" ' : "") + ink("stroke", hex) + "/>";
  }
  function dot(x, y, r, hex) { return '<circle cx="' + f1(x) + '" cy="' + f1(y) + '" r="' + r + '" ' + ink("fill", hex) + "/>"; }
  /* the height of a line at t kelvins: a straight piece between two values, the first at 298.15 K and then one for each 100 K from 400 K */
  function at(k, t) {
    var a = G[k], i = t < 400 ? 0 : Math.min(Math.floor(t / 100) - 3, a.length - 2), lo = i ? 300 + 100 * i : 298.15;
    return a[i] + (a[i + 1] - a[i]) * (t - lo) / (400 + 100 * i - lo);
  }
  function kelvin(i) { return i ? 300 + 100 * i : 298.15; }
  function px(t) { return X0 + (X1 - X0) * (t - 200) / 1200; }
  function py(q) { return Y0 - (Y0 - Y1) * (q - LOW) / (TOP - LOW); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var split = -at(ORE[v.ore - 1], v.T), burn = at("CO", v.T), sum = split + burn;
      return { split: split, burn: burn, sum: sum, power: -sum / (0.008314463 * v.T * Math.LN10), say: Math.abs(sum) < 5 ? "near" : sum < 0 ? "down" : "up" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", k = ORE[v.ore - 1], ore = v.ore === 3 && vi ? "wüstit" : NAME[v.ore - 1], out = [BG];
      function curve(fn, hex, width) {
        var d = G[k].map(function (q, i) { return (i ? "L" : "M") + f1(px(kelvin(i))) + "," + f1(py(fn(i))); }).join(" ");
        out.push('<path fill="none" stroke-width="' + width + '" d="' + d + '" ' + ink("stroke", hex) + "/>");
      }
      function bar(x, from, to, hex) { out.push(line(x, py(from), x, py(to), hex, 9)); }
      out.push(line(X0, Y0, X1 + 6, Y0, "#1a1a1a", 1), line(X0, Y0, X0, Y1 - 4, "#1a1a1a", 1));
      [-400, 0, 400, 800, 1200].forEach(function (q) { out.push(text("num", X0 - 5, py(q) + 4, t.num(q, 0), "end")); });
      [200, 600, 1000, 1400].forEach(function (q) { out.push(text("num", px(q), Y0 + 15, t.num(q, 0))); });
      out.push(text("lab", X0 + 6, 13, vi ? "ΔG°, kJ/mol" : "ΔG°, kJ/mol", "start"), text("lab", px(800), Y0 + 30, vi ? "nhiệt độ, K" : "temperature, K"));
      out.push(line(X0, py(0), W - 14, py(0), "#6B7280", 0.9), line(px(v.T), Y0, px(v.T), Y1, "#1a1a1a", 0.9, "2 3"));
      curve(function (i) { return -G[k][i]; }, UP, 1.6);
      curve(function (i) { return G.CO[i]; }, PAY, 1.6);
      curve(function (i) { return G.CO[i] - G[k][i]; }, SUM, 2.6);
      out.push(dot(px(v.T), py(m.split), 3, UP), dot(px(v.T), py(m.burn), 3, PAY), dot(px(v.T), py(m.sum), 4, SUM));
      bar(306, 0, m.split, UP);
      bar(344, m.split, m.sum, PAY);
      bar(382, 0, m.sum, SUM);
      out.push(line(306, py(m.split), 344, py(m.split), "#6B7280", 0.8, "2 2"), line(344, py(m.sum), 382, py(m.sum), "#6B7280", 0.8, "2 2"));
      out.push(text("lab", 296, Y0 + 2, ore, "start", UP), text("lab", 344, Y0 + 2, "C", "middle", PAY), text("lab", 366, Y0 + 2, vi ? "tổng" : "sum", "start", SUM));
      return out.join("");
    },
  };
})());
