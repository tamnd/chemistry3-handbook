/* P6, chapter 5: the terms (2J + 1) e^(-J(J+1)/t) of a line that turns, for a temperature t in units of theta_r that the reader
   chooses, and the smooth curve whose area is the short formula t; see figure.yaml. The colours are those of figs/P6/_p6.py. */
chbFigure("heat-the-rotor", (function () {
  var W = 420, H = 260, L = 44, FOOT = 206, TOP = 34, WIDE = 352, LAST = 18, WAY = "#1D4ED8", MANY = "#B45309";
  function term(j, t) { return (2 * j + 1) * Math.exp(-j * (j + 1) / t); }
  function text(c, x, y, s, anchor, more) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (more || "") + ">" + s + "</text>";
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var j, w, e, q = 0, m = 0, s = 0, top = 0;
      for (j = 0; j < 60; j++) {
        w = term(j, v.t);
        e = j * (j + 1) / v.t;
        q += w;
        m += w * e;
        s += w * e * e;
        if (w > term(top, v.t)) top = j;
      }
      m /= q;
      return { sum: q, short: v.t, low: 100 * (1 - v.t / q), heat: s / q - m * m, top: top, say: v.t < 0.4 ? "asleep" : v.t < 10 ? "waking" : "good" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], j, x, high = 1.12 * Math.max(term(m.top, v.t), 1), step = high > 6 ? 2 : high > 2.2 ? 1 : 0.5, y, d = "", cut = false;
      function X(j) { return L + WIDE * (j + 0.6) / (LAST + 1.2); }
      function Y(y) { return FOOT - (FOOT - TOP) * y / high; }
      function n(s) { return vi ? String(s).replace(".", ",") : String(s); }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (j = 0; j <= LAST; j++) {
        y = Y(term(j, v.t));
        out.push('<rect x="' + t.f2(X(j - 0.4)) + '" y="' + t.f2(y) + '" width="' + t.f2(X(0.8) - X(0)) + '" height="' + t.f2(FOOT - y) + '" fill="' + WAY + '" fill-opacity="0.4" stroke="' + WAY + '" stroke-width="1"/>');
        if (j % 2 === 0) out.push(text("num", X(j), FOOT + 15, j));
      }
      for (x = -0.5; x <= LAST + 0.5; x += 0.1) { y = Math.max(0, term(x, v.t)); if (y > high) { cut = true; continue; } d += (d && !cut ? "L" : "M") + X(x).toFixed(1) + " " + Y(y).toFixed(1); cut = false; }
      out.push('<path d="' + d + '" fill="none" stroke="' + MANY + '" stroke-width="2" stroke-dasharray="5 3"/>');
      for (y = 0; y < high; y += step) {
        out.push('<line class="axis" x1="' + (L - 4) + '" y1="' + t.f2(Y(y)) + '" x2="' + L + '" y2="' + t.f2(Y(y)) + '"/>');
        out.push(text("num", L - 7, Y(y) + 4, n(y), "end"));
      }
      out.push('<line class="axis" x1="' + L + '" y1="' + FOOT + '" x2="' + (L + WIDE) + '" y2="' + FOOT + '"/>');
      out.push('<line class="axis" x1="' + L + '" y1="' + TOP + '" x2="' + L + '" y2="' + FOOT + '"/>');
      out.push(text("lab", 10, 20, vi ? "số hạng của mức" : "term of the level", "start"));
      out.push(text("lab", L + WIDE / 2, FOOT + 36, vi ? "mức J" : "level J"));
      out.push(text("lab", L + WIDE, TOP + 8, (vi ? "các cột: " : "bars: ") + n(m.sum.toFixed(2)), "end", ' style="fill:' + WAY + '"'));
      out.push(text("lab", L + WIDE, TOP + 25, (vi ? "diện tích: " : "area: ") + n(v.t.toFixed(2)), "end", ' style="fill:' + MANY + '"'));
      return out.join("");
    }
  };
})());
