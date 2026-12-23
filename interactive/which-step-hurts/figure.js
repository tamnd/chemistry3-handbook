/* S15, chapter 12: which number makes the doubt of the grams of gas.
   The numbers are in figure.yaml. The still twin is figs/S15/s15-12-which-step-hurts.py. */
chbFigure("which-step-hurts", (function () {
  var W = 400, H = 200, SAID = "#B45309", SEEN = "#1D4ED8", GREY = "#6B7280", S = 84.01, C = 44.01, X0 = 130, LONG = 190;

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, side) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '">' + s + "</text>"; }
  function half(places) { return 0.5 * Math.pow(10, -places); }          // half of the last place

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var scale = 100 * half(v.s) / 5, molar = 100 * half(v.a) * (1 / S + 1 / C), digits = 100 * half(v.d - 1) / (5 / S * C);
      var top = Math.max(scale, molar, digits);
      return { all: scale + molar + digits, scale: scale, molar: molar, digits: digits, top: top, say: top === scale ? "scale" : top === molar ? "molar" : "digits" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", k, y, r, rows = [
        [vi ? "cái cân" : "scale", m.scale, SEEN], [vi ? "khối lượng mol" : "molar masses", m.molar, SAID],
        [vi ? "cái cốc đong" : "jug", 0, GREY], [vi ? "máy tính" : "calculator", m.digits, GREY]];
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (k = 0; k < rows.length; k++) {
        r = rows[k];
        y = 14 + 36 * k;
        out.push(text("lab", X0 - 8, y + 16, r[0], "end"));
        out.push('<rect x="' + X0 + '" y="' + y + '" width="' + (LONG * r[1] / m.top).toFixed(2) + '" height="22" ' + ink("fill", r[2]) + ' fill-opacity="' + (r[1] === m.top ? "0.75" : "0.45") + '"/>');
        out.push(text("lab", X0 + LONG * r[1] / m.top + 6, y + 16, r[1] === 0 ? "0" : r[1] < 0.0005 ? (vi ? "gần 0" : "nearly 0") : t.num(r[1], 3) + " %", "start"));
      }
      out.push('<line class="axis" x1="' + X0 + '" y1="8" x2="' + X0 + '" y2="150"/>');
      out.push(text("lab", 200, 180, (vi ? "tổng cộng " : "all together ") + t.num(m.all, 3) + " %"));
      return out.join("");
    },
  };
})());
