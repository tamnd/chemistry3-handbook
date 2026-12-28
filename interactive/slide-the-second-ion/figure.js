/* M2, chapter 5: an odd and an even line of a rock salt cell when the positive ion changes its electrons. See figure.yaml. */
chbFigure("slide-the-second-ion", (function () {
  var W = 440, H = 250, CL = 18, X0 = 48, X1 = 250, TOP = 34, FOOT = 206, HIGH = 14, ODD = "#BE123C", EVEN = "#0F6868";
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, at, cls) { return '<text class="' + (cls || "lab") + '" text-anchor="' + (at || "start") + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '">' + s + "</text>"; }
  function share(n) { return 100 * Math.pow((CL - n) / (CL + n), 2); }
  function X(n) { return X0 + (X1 - X0) * (n - 9) / 28; }
  function Y(s) { return FOOT - (FOOT - TOP) * s / HIGH; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { odd: 4 * Math.abs(CL - v.n), even: 4 * (CL + v.n), share: share(v.n), say: v.n === CL ? "gone" : "there" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", p = [], n, s;
      for (s = 0; s <= HIGH; s += 2) out.push('<line class="grid" x1="' + X0 + '" y1="' + Y(s).toFixed(1) + '" x2="' + X1 + '" y2="' + Y(s).toFixed(1) + '"/>', word(X0 - 5, Y(s) + 4, String(s), "end", "num"));
      for (n = 10; n <= 36; n += 0.5) p.push(X(n).toFixed(1) + "," + Y(share(n)).toFixed(1));
      out.push('<polyline points="' + p.join(" ") + '" style="fill:none;stroke-width:1.6;' + ink("stroke", ODD) + '"/>');
      [[10, "Na⁺"], [18, "K⁺"], [36, "Rb⁺"]].forEach(function (q) { out.push(word(X(q[0]), FOOT + 32, q[1], "middle"), word(X(q[0]), FOOT + 15, String(q[0]), "middle", "num"), '<circle cx="' + X(q[0]).toFixed(1) + '" cy="' + Y(share(q[0])).toFixed(1) + '" r="4" style="fill:var(--paper, #fff);stroke-width:1.4;' + ink("stroke", ODD) + '"/>'); });
      out.push('<circle cx="' + X(v.n).toFixed(1) + '" cy="' + Y(m.share).toFixed(1) + '" r="5" style="stroke:none;' + ink("fill", ODD) + '"/>');
      out.push(word(20, 18, vi ? "mặt phẳng lẻ, % của mặt phẳng chẵn" : "odd plane, % of an even one", "start"));
      out.push('<line x1="290" y1="' + FOOT + '" x2="424" y2="' + FOOT + '" style="stroke:var(--ink, #1a1a1a);stroke-width:1"/>');
      [[316, m.odd, ODD, "111"], [390, m.even, EVEN, "200"]].forEach(function (q) {
        var h = 172 * q[1] / 216;
        out.push('<rect x="' + (q[0] - 13) + '" y="' + (FOOT - h).toFixed(1) + '" width="26" height="' + h.toFixed(1) + '" style="stroke:none;' + ink("fill", q[2]) + '"/>');
        out.push(word(q[0], FOOT + 15, q[3], "middle", "num"), word(q[0], FOOT - h - 5, String(q[1]), "middle", "num"));
      });
      out.push(word(357, 238, vi ? "tổng trong ô mạng" : "sum in the cell", "middle"));
      return out.join("");
    }
  };
})());
