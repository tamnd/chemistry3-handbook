/* P7, chapter 12: one iron line, one ceiling of oxygen, and the point where they cross. The reader moves the ceiling and the iron line. All
   lines are invented. The still twin is figs/P7/p7-12-find-the-crossing.py. */
chbFigure("find-the-crossing", (function () {
  var A1 = -0.61, B1 = 0.118, BASE = 21.6, LOSS = 11.6, W = 400, H = 262, X0 = 46, X1 = 374, Y0 = 220, Y1 = 28, E0 = -0.8, E1 = 0, L0 = -1, L1 = 4;
  var IRON = "#B45309", TAKER = "#86198F", TEAL = "#0F766E", GREY = "#6B7280";
  function f1(q) { return q.toFixed(1); }
  function lg(x) { return Math.log(x) / Math.LN10; }
  function ink(kind, hex) { return 'style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, at, hex) {
    return '<text class="' + c + '" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (at || "middle") + '"' + (hex ? " " + ink("fill", hex) : "") + ">" + s + "</text>";
  }
  function line(p, q, hex, width, dash) {
    return '<line stroke-width="' + width + '"' + (dash ? ' stroke-dasharray="' + dash + '"' : "") + ' x1="' + f1(p[0]) + '" y1="' + f1(p[1]) + '" x2="' + f1(q[0]) +
      '" y2="' + f1(q[1]) + '" ' + ink("stroke", hex) + "/>";
  }
  function iron(e, shift) { return Math.pow(10, (e - A1) / B1 + shift); }
  function px(e) { return X0 + (X1 - X0) * (e - E0) / (E1 - E0); }
  function py(j) { return Y0 - (Y0 - Y1) * (lg(j) - L0) / (L1 - L0); }
  function slope(shift, width) {
    var lo = Math.max(E0, A1 + B1 * (L0 - shift)), hi = Math.min(E1, A1 + B1 * (L1 - shift));
    return line([px(lo), py(iron(lo, shift))], [px(hi), py(iron(hi, shift))], IRON, width);
  }
  function paper(vi) {
    var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
    out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + (X1 + 8) + '" y2="' + Y0 + '"/>');
    out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 6) + '"/>');
    out.push(text("lab", X0 - 4, 14, vi ? "mật độ dòng, µA/cm²" : "current density, µA/cm²", "start"));
    out.push(text("lab", (X0 + X1) / 2, Y0 + 32, vi ? "thế so với SHE, V" : "potential against SHE, V"));
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = A1 + B1 * (lg(v.ceiling) - v.eager), more = v.ceiling !== BASE, eager = v.eager !== 0;
      return { e: e, j: v.ceiling, loss: LOSS * v.ceiling, say: more && eager ? "both" : more ? "oxygen" : eager ? "iron" : "start" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = paper(vi), p = [px(m.e), py(m.j)], old = [px(A1 + B1 * lg(BASE)), py(BASE)];
      [0.1, 1, 10, 100, 1000, 10000].forEach(function (j) { out.push(text("num", X0 - 6, py(j) + 4, t.num(j, j < 1 ? 1 : 0), "end")); });
      [-0.8, -0.6, -0.4, -0.2, 0].forEach(function (e) { out.push(text("num", px(e), Y0 + 16, t.num(e, e ? 1 : 0))); });
      out.push(slope(0, 1), line([px(E0), py(BASE)], [px(E1), py(BASE)], TAKER, 1, "5 4"));
      out.push(slope(v.eager, 2.6), line([px(E0), p[1]], [px(E1), p[1]], TAKER, 2.6, "6 4"));
      out.push(text("lab", X1, p[1] + (v.ceiling < BASE ? 14 : -7), "oxygen", "end", TAKER));
      out.push(text("lab", px(A1 + B1 * (3.7 - v.eager)) + (v.eager < 0 ? 18 : -10), py(5000), vi ? "sắt" : "iron", v.eager < 0 ? "start" : "end", IRON));
      out.push('<circle fill="none" stroke-width="1.5" cx="' + f1(old[0]) + '" cy="' + f1(old[1]) + '" r="5" ' + ink("stroke", GREY) + "/>");
      out.push(line(p, [p[0], Y0], TEAL, 1, "3 3"));
      out.push('<circle cx="' + f1(p[0]) + '" cy="' + f1(p[1]) + '" r="5.5" ' + ink("fill", TEAL) + "/>");
      out.push(text("lab", p[0] + 9, Math.min(p[1] + 34, Y0 - 6), t.num(m.e, 3) + " V", "start", TEAL));
      return out.join("");
    },
  };
})());
