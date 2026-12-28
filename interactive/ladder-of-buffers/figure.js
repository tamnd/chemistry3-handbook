/* E4, chapter 10: four pairs of minerals and the oxygen fugacity that each holds at a temperature that the reader chooses. Gibbs energies of
   formation in kJ/mol from data/E4/mineral-energies (Robie and Hemingway 1995). The still twin is in figs/E4/e4-10-ladder.py. */
chbFigure("ladder-of-buffers", (function () {
  var W = 430, H = 290, X0 = 40, X1 = 232, Y0 = 246, Y1 = 26;
  var G = {
    hem: [-587.4, -562.8, -538, -513.2, -488.4, -463.8, -439.2], mag: [-819.5, -790, -760.3, -730.4, -700.4, -670.6, -641],
    nio: [-157.8, -149.3, -140.8, -132.4, -124, -115.7, -107.4], fay: [-1184.4, -1152.6, -1120.7, -1088.7, -1056.8, -1025.2, -994.4],
    qtz: [-747.7, -730.2, -712.8, -695.4, -678.1, -660.9, -643.7], wus: [-205.4, -199, -192.5, -185.9, -179.3, -172.8, -166.3],
  };
  var HEX = { HM: "#B4442B", NNO: "#15803D", QFM: "#3F3F46", IW: "#57606B" };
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
  /* the energy of a mineral at T kelvins: a straight piece between two columns, 900 to 1500 K */
  function g(k, T) {
    var i = Math.max(0, Math.min(5, Math.floor(T / 100) - 9));
    return G[k][i] + (G[k][i + 1] - G[k][i]) * (T - 900 - 100 * i) / 100;
  }
  /* kJ for one mole of O2 */
  function cost(pair, c) {
    var T = c + 273.15;
    return pair === "HM" ? 6 * g("hem", T) - 4 * g("mag", T) : pair === "NNO" ? 2 * g("nio", T) :
      pair === "QFM" ? 2 * g("mag", T) + 3 * g("qtz", T) - 3 * g("fay", T) : 2 * g("wus", T);
  }
  function lg(pair, c) { return 1000 * cost(pair, c) / (Math.LN10 * 8.314462618 * (c + 273.15)); }
  function px(c) { return X0 + (X1 - X0) * (c - 700) / 500; }
  function py(q) { return Y0 + (Y1 - Y0) * (q + 22) / 22; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var q = lg("QFM", v.C);
      return { qfm: q, hm: lg("HM", v.C) - q, nno: lg("NNO", v.C) - q, iw: lg("IW", v.C) - q, say: v.C < 850 ? "cool" : v.C > 1050 ? "hot" : "middle" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [BG], x = px(v.C), y = 44;
      var name = vi ? { HM: "hematite, magnetite", NNO: "nickel oxide, nickel", QFM: "thạch anh, fayalite, magnetite", IW: "wüstite, sắt" } :
        { HM: "hematite, magnetite", NNO: "nickel oxide, nickel", QFM: "quartz, fayalite, magnetite", IW: "wüstite, iron" };
      [0, -5, -10, -15, -20].forEach(function (k) { out.push(line(X0, py(k), X1, py(k), "#9CA3AF", 0.5), text("num", X0 - 5, py(k) + 4, t.num(k, 0), "end")); });
      out.push(line(X0, Y0, X1, Y0, "#1a1a1a", 1), line(X0, Y0, X0, Y1 - 6, "#1a1a1a", 1));
      [700, 900, 1100].forEach(function (k) { out.push(line(px(k), Y0, px(k), Y0 + 4, "#1a1a1a", 1), text("num", px(k), Y0 + 17, t.num(k, 0))); });
      out.push(text("lab", X0 + 4, 13, vi ? "log fugacity oxygen, bar" : "log of the oxygen fugacity, bar", "start"), text("lab", (X0 + X1) / 2, Y0 + 34, vi ? "nhiệt độ, °C" : "temperature, °C"));
      out.push(line(x, Y0, x, Y1, "#1a1a1a", 0.9, "2 3"));
      Object.keys(HEX).forEach(function (k) {
        var d = [], c;
        for (c = 700; c <= 1200; c += 10) d.push((d.length ? "L" : "M") + f1(px(c)) + "," + f1(py(lg(k, c))));
        out.push('<path fill="none" stroke-width="1.8" ' + (k === "NNO" || k === "IW" ? 'stroke-dasharray="5 3" ' : "") + 'd="' + d.join(" ") + '" ' + ink("stroke", HEX[k]) + "/>");
        out.push(dot(x, py(lg(k, v.C)), 3.6, HEX[k]));
        out.push(dot(250, y - 4, 4, HEX[k]), text("lab", 260, y, name[k], "start", HEX[k]));
        out.push(text("num", 260, y + 17, t.num(lg(k, v.C), 1) + (vi ? "; tốn " : "; costs ") + t.num(-cost(k, v.C), 0) + " kJ", "start"));
        y += 54;
      });
      return out.join("");
    },
  };
})());
