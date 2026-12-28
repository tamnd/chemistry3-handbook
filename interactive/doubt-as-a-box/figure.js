/* E4, chapter 6: the pressure of one garnet rock (share of calcium 0.10, activity of anorthite 0.30) with its doubt, on the map of kyanite
   and sillimanite. Energies in kJ at 700 to 1100 K from data/E4/mineral-energies. The still twin is in figs/E4/e4-06-depth.py. */
chbFigure("doubt-as-a-box", (function () {
  var W = 430, H = 290, X0 = 44, X1 = 296, Y0 = 242, Y1 = 30, R = 8.314462618;
  var GASP = [55.7, 68.8, 81.5, 94.3, 107], KS = [-1.1, -2.3, -3.5, -4.6, -5.7], KA = [-2.1, -3, -3.9, -4.7, -5.5];
  var LNK = 3 * Math.log(0.1 / 0.3), REST = 0.125, RED = "#B4442B";
  var BG = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
  function f1(q) { return q.toFixed(1); }
  function ink(kind, hex) { return 'style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, at, hex) {
    return '<text class="' + c + '" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (at || "middle") + '"' + (hex ? " " + ink("fill", hex) : "") + ">" + s + "</text>";
  }
  function line(x1, y1, x2, y2, hex, width, dash) {
    return '<line x1="' + f1(x1) + '" y1="' + f1(y1) + '" x2="' + f1(x2) + '" y2="' + f1(y2) + '" stroke-width="' + width + '" ' + (dash ? 'stroke-dasharray="' + dash + '" ' : "") + ink("stroke", hex) + "/>";
  }
  function at(row, T) {
    var i = Math.max(0, Math.min(3, Math.floor(T / 100) - 7));
    return row[i] + (row[i + 1] - row[i]) * (T - 700 - 100 * i) / 100;
  }
  function gauge(c) { var T = c + 273.15; return (at(GASP, T) + R * T * LNK / 1000) / 66.1; }
  function ks(c) { return -at(KS, c + 273.15) / 5.71; }
  function ka(c) { return -at(KA, c + 273.15) / 7.37; }
  function as(c) { var T = c + 273.15; return (at(KS, T) - at(KA, T)) / 1.66; }
  function px(c) { return X0 + (X1 - X0) * (c - 450) / 350; }
  function py(p) { return Y0 + (Y1 - Y0) * p / 1.3; }
  function curve(f, a, b, hex, width, dash) {
    var d = [], c;
    for (c = a; c < b + 5; c += 5) if (f(Math.min(c, b)) >= 0) d.push((d.length ? "L" : "M") + f1(px(Math.min(c, b))) + "," + f1(py(f(Math.min(c, b)))));
    return '<path fill="none" stroke-width="' + width + '" ' + (dash ? 'stroke-dasharray="' + dash + '" ' : "") + 'd="' + d.join(" ") + '" ' + ink("stroke", hex) + "/>";
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = gauge(v.T), b = (gauge(v.T + v.d) - gauge(v.T - v.d)) / 2, q = Math.sqrt(b * b + REST * REST), k = 1000 / (2.9 * 9.81);
      return { P: p, q: q, h: k * p, e: k * q, say: p - q < ks(v.T + v.d) ? "corner" : "inside" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [BG], a = px(v.T - v.d), b = px(v.T + v.d), top = py(m.P + m.q), low = py(m.P - m.q);
      [0, 0.4, 0.8, 1.2].forEach(function (k) { out.push(line(X0, py(k), X1, py(k), "#9CA3AF", 0.5), text("num", X0 - 5, py(k) + 4, t.num(k, 1), "end")); });
      out.push(line(X0, Y0, X1, Y0, "#1a1a1a", 1), line(X0, Y0, X0, Y1 - 4, "#1a1a1a", 1));
      [500, 600, 700, 800].forEach(function (k) { out.push(line(px(k), Y0, px(k), Y0 + 4, "#1a1a1a", 1), text("num", px(k), Y0 + 17, t.num(k, 0))); });
      out.push(text("lab", X0, 14, vi ? "áp suất, GPa" : "pressure, GPa", "start"), text("lab", (X0 + X1) / 2, Y0 + 36, vi ? "nhiệt độ, °C" : "temperature, °C"));
      out.push('<rect x="' + f1(a) + '" y="' + f1(top) + '" width="' + f1(b - a) + '" height="' + f1(low - top) + '" stroke-width="1.4" style="fill:#9CA3AF;fill-opacity:0.28;stroke:#6B7280"/>');
      out.push(curve(ka, 450, 531.7, "#1a1a1a", 1.6), curve(ks, 531.7, 800, "#1a1a1a", 1.6), curve(as, 531.7, 760, "#1a1a1a", 1.6));
      out.push(curve(gauge, v.T - v.d, v.T + v.d, RED, 1.6, "5 3"));
      out.push('<circle cx="' + f1(px(v.T)) + '" cy="' + f1(py(m.P)) + '" r="4.5" stroke-width="2" style="fill:var(--paper, #ffffff);stroke:var(--ink, #1a1a1a)"/>');
      out.push(text("lab", px(500), py(1.08), "kyanite", "middle", "#1D4ED8"), text("lab", px(705), py(0.33), "sillimanite", "middle", "#6B7A1F"), text("lab", px(516), py(0.12), "andalusite", "middle", "#BE5A83"));
      out.push(text("num", 306, 60, t.num(m.P, 2) + " ± " + t.num(m.q, 2) + " GPa", "start"), text("num", 306, 84, t.num(m.h, 0) + " ± " + t.num(m.e, 0) + " km", "start"));
      return out.join("");
    },
  };
})());
