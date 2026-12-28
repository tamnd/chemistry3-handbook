/* E4, chapter 6: three anorthite against one grossular, two kyanite and one quartz. Gibbs energies of the reaction in kJ at 700 to 1100 K
   from data/E4/mineral-energies (Robie and Hemingway 1995). The still twin is in figs/E4/e4-06-gauge.py. */
chbFigure("the-line-slides-down", (function () {
  var W = 430, H = 280, X0 = 44, X1 = 280, Y0 = 232, Y1 = 30, R = 8.314462618, DV = 66.1;
  var G = [55.7, 68.8, 81.5, 94.3, 107], RED = "#B4442B", GREY = "#6B7280";
  var BG = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
  function f1(q) { return q.toFixed(1); }
  function ink(kind, hex) { return 'style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, at, hex) {
    return '<text class="' + c + '" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (at || "middle") + '"' + (hex ? " " + ink("fill", hex) : "") + ">" + s + "</text>";
  }
  function line(x1, y1, x2, y2, hex, width, dash) {
    return '<line x1="' + f1(x1) + '" y1="' + f1(y1) + '" x2="' + f1(x2) + '" y2="' + f1(y2) + '" stroke-width="' + width + '" ' + (dash ? 'stroke-dasharray="' + dash + '" ' : "") + ink("stroke", hex) + "/>";
  }
  function g(T) {
    var i = Math.max(0, Math.min(3, Math.floor(T / 100) - 7));
    return G[i] + (G[i + 1] - G[i]) * (T - 700 - 100 * i) / 100;
  }
  function press(c, lnK) { var T = c + 273.15; return (g(T) + R * T * lnK / 1000) / DV; }
  function px(c) { return X0 + (X1 - X0) * (c - 500) / 300; }
  function py(p) { return Y0 + (Y1 - Y0) * p / 2; }
  function curve(lnK, hex, width, dash) {
    var d = [], c;
    for (c = 500; c <= 800; c += 10) if (press(c, lnK) >= 0 && press(c, lnK) <= 2) d.push((d.length ? "L" : "M") + f1(px(c)) + "," + f1(py(press(c, lnK))));
    return '<path fill="none" stroke-width="' + width + '" ' + (dash ? 'stroke-dasharray="' + dash + '" ' : "") + 'd="' + d.join(" ") + '" ' + ink("stroke", hex) + "/>";
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = 3 * Math.log(v.X / v.a), p = press(650, k);
      return { lnK: k, P: p, h: 1000 * p / (2.9 * 9.81), say: p < 0.6 ? "low" : p > 1.1 ? "high" : "middle" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [BG];
      [0, 0.5, 1, 1.5, 2].forEach(function (k) { out.push(line(X0, py(k), X1, py(k), "#9CA3AF", 0.5), text("num", X0 - 5, py(k) + 4, t.num(k, 1), "end")); });
      out.push(line(X0, Y0, X1, Y0, "#1a1a1a", 1), line(X0, Y0, X0, Y1 - 4, "#1a1a1a", 1));
      [500, 600, 700, 800].forEach(function (k) { out.push(line(px(k), Y0, px(k), Y0 + 4, "#1a1a1a", 1), text("num", px(k), Y0 + 17, t.num(k, 0))); });
      out.push(text("lab", X0, 14, vi ? "áp suất, GPa" : "pressure, GPa", "start"), text("lab", (X0 + X1) / 2, Y0 + 36, vi ? "nhiệt độ, °C" : "temperature, °C"));
      out.push(line(px(650), Y0, px(650), Y1, "#1a1a1a", 0.9, "2 3"));
      out.push(curve(0, GREY, 1.4, "5 3"), curve(m.lnK, RED, 2.6));
      out.push('<circle cx="' + f1(px(650)) + '" cy="' + f1(py(m.P)) + '" r="4.5" stroke-width="2" style="fill:var(--paper, #ffffff);stroke:var(--ink, #1a1a1a)"/>');
      out.push(line(292, 46, 314, 46, GREY, 1.4, "5 3"), text("lab", 320, 50, vi ? "chất nguyên" : "pure minerals", "start", GREY));
      out.push(line(292, 74, 314, 74, RED, 2.6), text("lab", 320, 78, vi ? "đá này" : "this rock", "start", RED));
      out.push(text("num", 292, 112, t.num(m.P, 2) + " GPa", "start"), text("num", 292, 134, t.num(m.h, 0) + " km", "start"));
      return out.join("");
    },
  };
})());
