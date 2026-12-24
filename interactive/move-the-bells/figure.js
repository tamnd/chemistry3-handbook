/* Q1, chapter 13: two bells on a line and their product, exp(-g (x-A)^2) exp(-g' (x-B)^2) = exp(-mu R^2) exp(-p (x-P)^2). See figure.yaml. */
chbFigure("move-the-bells", (function () {

  var W = 460, H = 236, BASE = 196, HIGH = 160, UNIT = 42, X0 = 125, ONE = "#1D4ED8", TWO = "#B45309", BOTH = "#6D28D9";

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function curve(high, g, place, t) {
    var x, p = [], d;
    for (x = 0; x <= W; x += 2) { d = (x - X0) / UNIT - place; p.push(t.f2(x) + " " + t.f2(BASE - HIGH * high * Math.exp(-g * d * d))); }
    return "M" + p.join("L");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = v.left + v.right, mu = v.left * v.right / p, high = Math.exp(-mu * v.apart * v.apart), s = Math.pow(2 * Math.sqrt(v.left * v.right) / p, 1.5) * high;
      return { sum: p, place: v.right * v.apart / p, high: high, overlap: s, say: v.apart < 0.01 ? "same" : s < 0.05 ? "far" : Math.abs(v.left - v.right) < 0.01 ? "middle" : "narrow" };
    },
    draw: function (v, m, t) {
      var out = [], a = X0, b = X0 + UNIT * v.apart, q = X0 + UNIT * m.place, close = v.apart < 0.6;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<path fill="' + BOTH + '" fill-opacity="0.3" stroke-width="2" ' + ink("stroke", BOTH) + ' d="' + curve(m.high, m.sum, m.place, t) + "L" + W + " " + BASE + "L0 " + BASE + 'Z"/>');
      out.push('<path fill="none" stroke-width="2.2" ' + ink("stroke", ONE) + ' d="' + curve(1, v.left, 0, t) + '"/>');
      out.push('<path fill="none" stroke-width="2.2" ' + ink("stroke", TWO) + ' d="' + curve(1, v.right, v.apart, t) + '"/>');
      out.push(line("axis", 0, BASE, W, BASE));
      out.push(line("", a, BASE, a, BASE - HIGH, ' stroke-width="1" stroke-dasharray="3 4" ' + ink("stroke", ONE)), line("", b, BASE, b, BASE - HIGH, ' stroke-width="1" stroke-dasharray="3 4" ' + ink("stroke", TWO)));
      out.push(line("", q, BASE, q, BASE - HIGH * m.high, ' stroke-width="1.6" ' + ink("stroke", BOTH)));
      out.push(text("lab", a - (close ? 12 : 0), 24, "A", "middle", " " + ink("fill", ONE)), text("lab", b + (close ? 12 : 0), 24, "B", "middle", " " + ink("fill", TWO)));
      if (m.high > 0.02) out.push(text("lab", q, 215, "P", "middle", " " + ink("fill", BOTH)));
      return out.join("");
    },
  };
})());
