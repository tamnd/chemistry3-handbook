/* P7, chapter 12: a wire brings electrons to a pipe, the potential falls, and the iron pays a smaller part of the oxygen. The reader slides
   the current of the wire. The lines are invented. The still twin is figs/P7/p7-12-pull-it-down.py. */
chbFigure("pull-it-down", (function () {
  var A1 = -0.61, B1 = 0.118, CEILING = 21.6, LOSS = 11.6, W = 400, H = 262, X0 = 46, X1 = 272, Y0 = 220, Y1 = 28, E0 = -0.75, E1 = -0.35, L0 = -1, L1 = 2;
  var IRON = "#B45309", TAKER = "#86198F", TEAL = "#0F766E", GREY = "#6B7280", BX = 306, BW = 38;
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
  function by(j) { return Y0 - (Y0 - 52) * j / CEILING; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var j = CEILING - v.wire, e = A1 + B1 * lg(j);
      return { e: e, j: j, loss: LOSS * j, say: v.wire === 0 ? "free" : e > -0.536 ? "part" : j > 1.08 ? "rule" : "far" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = paper(vi), p = [px(m.e), py(m.j)];
      [0.1, 1, 10, 100].forEach(function (j) { out.push(text("num", X0 - 6, py(j) + 4, t.num(j, j < 1 ? 1 : 0), "end")); });
      [-0.7, -0.6, -0.5, -0.4].forEach(function (e) { out.push(text("num", px(e), Y0 + 16, t.num(e, 1))); });
      out.push(slope(0, 2.4), line([px(E0), py(CEILING)], [px(E1), py(CEILING)], TAKER, 2.4, "6 4"));
      out.push(text("lab", px(E0) + 6, py(CEILING) - 7, "oxygen", "start", TAKER));
      out.push(text("lab", px(-0.374) - 14, py(100) + 6, vi ? "sắt" : "iron", "end", IRON));
      if (v.wire > 0) out.push(line([p[0], p[1] - 7], [p[0], py(CEILING) + 2], GREY, 1.4, "3 3"));
      out.push('<circle cx="' + f1(p[0]) + '" cy="' + f1(p[1]) + '" r="5.5" ' + ink("fill", TEAL) + "/>");
      out.push(text("lab", p[0] + 9, Math.min(p[1] + 16, Y0 - 5), t.num(m.e, 3) + " V", "start", TEAL));
      out.push('<rect stroke-width="1.6" fill="none" x="' + BX + '" y="' + f1(by(CEILING)) + '" width="' + BW + '" height="' + f1(Y0 - by(CEILING)) + '" ' + ink("stroke", IRON) + "/>");
      out.push('<rect x="' + BX + '" y="' + f1(by(m.j)) + '" width="' + BW + '" height="' + f1(Y0 - by(m.j)) + '" ' + ink("fill", IRON) + "/>");
      if (v.wire > 1.5) out.push(text("lab", BX + BW + 6, by(m.j + v.wire / 2) + 4, vi ? "dây" : "wire", "start"));
      if (m.j > 1.5) out.push(text("lab", BX + BW + 6, by(m.j / 2) + 4, vi ? "sắt" : "iron", "start", IRON));
      out.push(text("lab", BX + BW / 2, Y0 + 16, vi ? "ai trả?" : "who pays?"));
      return out.join("");
    },
  };
})());
