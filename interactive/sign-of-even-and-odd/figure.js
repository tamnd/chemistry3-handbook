/* P6, chapter 6: a function of a molecule that turns, for J = 0 to 3, and what a turn of the molecule does to its sign at the top;
   see figure.yaml. The distance from the middle is the size of the function. The colours are those of figs/P6/_p6.py. */
chbFigure("sign-of-even-and-odd", (function () {
  var W = 420, H = 250, CX = 105, CY = 128, R = 82, L = 252, WIDE = 150, MID = 128, UP = 62;
  var EVEN = "#1D4ED8", ODD = "#BE123C", MANY = "#B45309", GREY = "#6B7280";
  function p(j, c) { return j === 0 ? 1 : j === 1 ? c : j === 2 ? (3 * c * c - 1) / 2 : (5 * c * c * c - 3 * c) / 2; }
  function text(c, x, y, s, anchor, more) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (more || "") + ">" + s + "</text>";
  }
  /* the lobes of J, turned by a degrees; each lobe is a closed line of its own */
  function lobes(j, a, line) {
    var out = [], d = "", sign = 0, i, b, v, s, r = j === 0 ? 0.62 * R : R,
      from = (j === 2 ? Math.acos(Math.sqrt(1 / 3)) : Math.PI / 2) + 1e-6;      /* start where the function is nothing */
    function close() {
      if (d) out.push('<path d="' + d + 'Z" ' + line(sign > 0) + "/>");
    }
    for (i = 0; i < 720; i++) {
      b = i / 2 * Math.PI / 180 + from;
      v = p(j, Math.cos(b));
      s = v > 0 ? 1 : -1;
      if (s !== sign) { close(); d = j === 0 ? "" : "M" + CX + " " + CY; sign = s; }
      d += (d ? "L" : "M") + (CX + r * Math.abs(v) * Math.sin(b + a * Math.PI / 180)).toFixed(1) + " " + (CY - r * Math.abs(v) * Math.cos(b + a * Math.PI / 180)).toFixed(1);
    }
    close();
    return out.join("");
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var top = p(v.j, Math.cos(v.turn * Math.PI / 180));
      return { top: top, say: v.turn === 0 ? "start" : v.turn < 180 ? "way" : v.j % 2 ? "other" : "same" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], d = "", a, x, y, color = m.top >= 0 ? EVEN : ODD, turn = v.turn * Math.PI / 180;
      function X(a) { return L + WIDE * a / 180; }
      function Y(w) { return MID - UP * w; }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(lobes(v.j, v.turn, function (plus) {
        return 'fill="' + (plus ? EVEN : ODD) + '" fill-opacity="0.16" stroke="' + (plus ? EVEN : ODD) + '" stroke-width="2"' + (plus ? "" : ' stroke-dasharray="5 3"');
      }));
      out.push(lobes(v.j, 0, function () { return 'fill="none" stroke="' + GREY + '" stroke-width="1" stroke-dasharray="1 3"'; }));
      x = CX + (R + 12) * Math.sin(turn);
      y = CY - (R + 12) * Math.cos(turn);
      out.push('<circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="4.5" fill="none" stroke="' + MANY + '" stroke-width="2"/>');
      out.push('<path d="M' + CX + " " + (CY - R - 27) + "v8M" + (CX - 3) + " " + (CY - R - 23) + 'l3 5l3 -5" fill="none" stroke="' + color + '" stroke-width="1.6"/>');
      out.push(text("lab", CX + 10, CY - R - 21, vi ? "đỉnh" : "top", "start"));
      for (a = 0; a <= 180; a += 3) d += (d ? "L" : "M") + X(a).toFixed(1) + " " + Y(p(v.j, Math.cos(a * Math.PI / 180))).toFixed(1);
      out.push('<line class="axis" x1="' + L + '" y1="' + MID + '" x2="' + (L + WIDE) + '" y2="' + MID + '"/>');
      out.push('<line class="axis" x1="' + L + '" y1="' + (MID - UP - 10) + '" x2="' + L + '" y2="' + (MID + UP + 10) + '"/>');
      [[1, "+1"], [0, "0"], [-1, "−1"]].forEach(function (e) {
        out.push('<line class="axis" x1="' + (L - 4) + '" y1="' + Y(e[0]) + '" x2="' + L + '" y2="' + Y(e[0]) + '"/>');
        out.push(text("num", L - 7, Y(e[0]) + 4, e[1], "end"));
      });
      [0, 90, 180].forEach(function (a) { out.push(text("num", X(a), MID + UP + 26, a + "°")); });
      out.push('<path d="' + d + '" fill="none" stroke="' + GREY + '" stroke-width="1.8"/>');
      out.push('<circle cx="' + t.f2(X(v.turn)) + '" cy="' + t.f2(Y(m.top)) + '" r="5" fill="' + color + '"/>');
      out.push(text("lab", L + WIDE / 2, 32, vi ? "hàm số ở đỉnh" : "the function at the top"));
      out.push(text("lab", L + WIDE / 2, MID + UP + 44, vi ? "phép quay" : "the turn"));
      return out.join("");
    }
  };
})());
