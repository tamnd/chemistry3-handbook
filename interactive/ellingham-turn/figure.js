/* P3, chapter 14: the map of oxides with a temperature that the reader chooses, and the order of the lines at it. All values are in kJ for
   1 mol of O2, from data/P3/oxides (Robie and Hemingway 1995). The still twin is figs/P3/p3-14-ellingham-turn.py. */
chbFigure("ellingham-turn", (function () {
  var W = 430, H = 290, X0 = 44, X1 = 262, Y0 = 256, Y1 = 22, LOW = -1200;
  var G = {
    "Cu2O": [-295.6, -280, -264.8, -249.8, -234.8, -220, -205.4, -191, -176.6, -162.4, -148.2, -132.4, -114.8],
    "PbO": [-377.8, -357.4, -337.8, -318.6, -298, -277.8, -257.8, -238],
    "Fe2O3": [-496.3, -477.7, -459.9, -442.4, -425.2, -408.3, -391.6, -375.2, -358.7, -342.1, -325.6, -309.2, -292.8],
    "Fe0.947O": [-489.8, -475.6, -462.2, -449.2, -436.2, -423.6, -410.8, -398, -385, -371.8, -358.6, -345.6, -332.6],
    "SnO2": [-515.8, -494.7, -474.1, -452.3, -430.8, -409.4, -388.2, -367.3, -346.5, -325.9, -305.4, -285.1, -265],
    "ZnO": [-640.8, -620.2, -600.2, -580.4, -560.4, -538.8, -517, -495.4, -473.8, -448.4, -407.4, -366.8, -326.2],
    "Al2O3": [-1054.9, -1033.5, -1012.5, -991.5, -970.7, -949.9, -929.3, -907.7, -885.5, -863.5, -841.5, -819.7, -797.9],
    "MgO": [-1138.6, -1116.6, -1094.8, -1073.4, -1052, -1030.6, -1009.4, -986.6, -963.6, -940.4, -917.2, -887.8, -846.2],
    "CO": [-274.2, -292.4, -310.4, -328.4, -346.4, -364.4, -382, -399.8, -417.2, -434.6, -452, -469.2, -486.2],
    "CO2": [-394.4, -394.7, -394.9, -395.2, -395.4, -395.6, -395.7, -395.9, -396, -396.1, -396.1, -396.2, -396.3],
  };
  var HEX = { "Cu2O": "#B45309", "PbO": "#6B7280", "Fe2O3": "#BE123C", "Fe0.947O": "#9F1239", "SnO2": "#0F6868", "ZnO": "#1D4ED8", "Al2O3": "#86198F", "MgO": "#3F6212", "CO": "#111827", "CO2": "#111827" };
  var NAME = { "Cu2O": "Cu₂O", "Fe2O3": "Fe₂O₃", "SnO2": "SnO₂", "Al2O3": "Al₂O₃", "CO2": "CO₂", "Fe0.947O": "wüstite" };
  var ORES = ["Cu2O", "PbO", "Fe2O3", "Fe0.947O", "SnO2", "ZnO", "Al2O3", "MgO"];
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
  function there(k, t) { return k !== "PbO" || t <= 1000; }
  function px(t) { return X0 + (X1 - X0) * (t - 200) / 1400; }
  function py(q) { return Y0 - (Y0 - Y1) * (q - LOW) / -LOW; }
  function coal(t) { return Math.min(at("CO", t), at("CO2", t)); }
  function name(k, vi) { return k === "Fe0.947O" && vi ? "wüstit" : NAME[k] || k; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = coal(v.T);
      function gives(k) { return at(k, v.T) > c; }
      return { coal: c, tin: at("SnO2", v.T) - c, iron: at("Fe0.947O", v.T) - c, zinc: at("ZnO", v.T) - c,
        say: gives("ZnO") ? "zinc" : gives("Fe0.947O") ? "iron" : gives("SnO2") ? "tin" : "copper" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [BG], y, rows;
      out.push(line(X0, Y0, X1 + 6, Y0, "#1a1a1a", 1), line(X0, Y0, X0, Y1 - 4, "#1a1a1a", 1));
      [0, -400, -800, -1200].forEach(function (q) { out.push(text("num", X0 - 5, py(q) + 4, t.num(q, 0), "end")); });
      [400, 800, 1200, 1600].forEach(function (k) { out.push(text("num", px(k), Y0 + 15, t.num(k, 0))); });
      out.push(text("lab", X0 + 6, 13, vi ? "ΔG°, kJ cho 1 mol O₂" : "ΔG°, kJ for 1 mol of O₂", "start"), text("lab", px(900), Y0 + 30, vi ? "nhiệt độ, K" : "temperature, K"));
      out.push(line(px(v.T), Y0, px(v.T), Y1, "#1a1a1a", 0.9, "2 3"));
      Object.keys(G).forEach(function (k) {
        var d = G[k].map(function (q, i) { return (i ? "L" : "M") + f1(px(kelvin(i))) + "," + f1(py(q)); }).join(" "), c = k === "CO" || k === "CO2";
        out.push('<path fill="none" stroke-width="' + (c ? 2.4 : 1.4) + '" ' + (k === "CO2" ? 'stroke-dasharray="5 3" ' : "") + 'd="' + d + '" ' + ink("stroke", HEX[k]) + "/>");
        if (there(k, v.T)) out.push(dot(px(v.T), py(at(k, v.T)), 2.6, HEX[k]));
      });
      out.push(text("lab", 284, 13, vi ? "thứ tự ở " + t.num(v.T, 0) + " K" : "the order at " + t.num(v.T, 0) + " K", "start"));
      rows = ORES.filter(function (k) { return there(k, v.T); }).concat(["C"]);
      function high(k) { return k === "C" ? m.coal : at(k, v.T); }
      rows.sort(function (a, b) { return high(b) - high(a); });
      rows.forEach(function (k, i) {
        y = 38 + 24 * i;
        if (k === "C") {
          out.push(line(284, y - 4, 312, y - 4, "#111827", 2.4), text("lab", 318, y, vi ? "cacbon" : "carbon", "start"));
        } else {
          out.push(dot(290, y - 4, 4, HEX[k]), text("lab", 300, y, name(k, vi), "start", HEX[k]));
          if (high(k) > m.coal) out.push(text("num", 352, y, vi ? "nhường O" : "gives its O", "start"));
        }
      });
      return out.join("");
    },
  };
})());
