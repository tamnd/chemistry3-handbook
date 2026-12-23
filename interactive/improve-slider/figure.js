/* A1, chapter 1: sampling and method as the two short sides of a right triangle; see figure.yaml. */
chbFigure("improve-slider", (function () {
  var W = 400, H = 250, UNIT = 32, X0 = 60, Y0 = 212, SAMP = "#1D4ED8", METH = "#B45309", SUM = "#374151";

  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function line(a, b, c, d, colour, w) {
    return '<line x1="' + a.toFixed(1) + '" y1="' + b.toFixed(1) + '" x2="' + c.toFixed(1) + '" y2="' + d.toFixed(1) + '" stroke-width="' + w + '" stroke-linecap="round" style="' + ink("stroke", colour) + '"/>';
  }
  function word(x, y, s, colour, side) {
    return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '" style="' + ink("fill", colour) + '">' + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = v.sampling, b = v.method, say = a === 0 && b === 0 ? "zero" : a > 3 * b ? "sampling" : b > 3 * a ? "method" : "both";
      return { total: Math.sqrt(a * a + b * b), without: Math.max(a, b), say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], x = X0 + UNIT * v.sampling, y = Y0 - UNIT * v.method, vi = t.lang === "vi";
      out.push(line(X0, Y0, x, y, SUM, 2.4), line(X0, Y0, x, Y0, SAMP, 4), line(x, Y0, x, y, METH, 4));
      if (v.sampling > 0.6 && v.method > 0.6) out.push('<path class="axis" fill="none" d="M' + (x - 10).toFixed(1) + " " + Y0 + 'v-10h10"/>');
      out.push(word(Math.max((X0 + x) / 2, X0 + 50), Y0 + 22, (vi ? "lấy mẫu " : "sampling ") + t.num(v.sampling, 1) + " %", SAMP));
      out.push(word(x + 10, (Y0 + y) / 2 + 4, (vi ? "phương pháp " : "method ") + t.num(v.method, 1) + " %", METH, "start"));
      out.push(word(12, 20, (vi ? "cả hai " : "together ") + t.num(m.total, 2) + " %", SUM, "start"));
      return out.join("");
    },
  };
})());
