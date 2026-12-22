/* F4, chapter 3: ions as tiles, laid one by one into the shorter of two rows until both end at the same place. The
   numbers are in figure.yaml. The still twin is figs/F4/f4-03-cross-rule-tiles.py. */
chbFigure("ion-tiles", (function () {
  var W = 400, H = 170, X0 = 66, U = 52, TH = 36, UP = 26, LOW = 68;           // U is the length of one charge
  var PLUS = "#1D4ED8", MINUS = "#BE123C", MARK = "#0F6868";
  var METAL = ["Na", "Mg", "Al"], OTHER = ["Cl", "O", "N"];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function ion(sym, n, sign) { return sym + '<tspan dy="-5" font-size="9">' + (n > 1 ? n : "") + sign + "</tspan>"; }
  function part(sym, n) { return n > 1 ? sym + '<tspan dy="4" font-size="10">' + n + '</tspan><tspan dy="-4">\u200b</tspan>' : sym; }
  function row(n, length, y, name, hex) {
    var out = [], i, k, x;
    for (i = 0; i < n; i++) {
      x = X0 + i * length * U;
      out.push('<rect fill="' + hex + '" fill-opacity="0.16" stroke-width="1.4" ' + ink("stroke", hex) + ' x="' + (x + 1) + '" y="' + y + '" width="' + (length * U - 2) + '" height="' + TH + '" rx="4"/>');
      for (k = 1; k < length; k++) out.push('<line class="tick" x1="' + (x + k * U) + '" y1="' + (y + TH - 5) + '" x2="' + (x + k * U) + '" y2="' + (y + TH) + '"/>');
      out.push(text("lab", x + length * U / 2, y + 22, name));
    }
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = 1, q = 0, i;
      for (i = 1; i < v.tiles && p * v.metal !== q * v.other; i++) {
        if (p * v.metal > q * v.other) q += 1; else p += 1;
      }
      var a = p * v.metal, b = q * v.other;
      return { plus: a, minus: b, p: p, q: q, say: a > b ? "below" : a < b ? "above" : p === 1 && q === 1 ? "same" : "done" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", end = X0 + m.plus * U, even = m.plus === m.minus;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(text("lab", X0 - 10, UP + 22, vi ? "dương" : "plus", "end") + text("lab", X0 - 10, LOW + 22, vi ? "âm" : "minus", "end"));
      out.push(row(m.p, v.metal, UP, ion(METAL[v.metal - 1], v.metal, "+"), PLUS));
      out.push(row(m.q, v.other, LOW, ion(OTHER[v.other - 1], v.other, "\u2212"), MINUS));
      if (even) {
        out.push('<line stroke-width="1.8" stroke-dasharray="5 3" ' + ink("stroke", MARK) + ' x1="' + end + '" y1="14" x2="' + end + '" y2="116"/>');
        out.push(text("lab", X0, 146, (vi ? "Công thức: " : "The formula: ") + part(METAL[v.metal - 1], m.p) + part(OTHER[v.other - 1], m.q), "start"));
      } else {
        out.push(text("lab", X0, 146, vi ? "Hai hàng chưa bằng nhau." : "The rows are not equal yet.", "start"));
      }
      return out.join("");
    },
  };
})());
