/* S15, chapter 12: what a written number claims, and what the scale allows.
   The numbers are in figure.yaml. The still twin is figs/S15/s15-12-cut-the-tail.py. */
chbFigure("cut-the-tail", (function () {
  var W = 400, H = 200, SAID = "#B45309", SEEN = "#1D4ED8", A = 2.5, B = 2.7, X0 = 30, X1 = 360, LOW = 4.95 / 84.01 * 44.01, HIGH = 5.05 / 84.01 * 44.01;

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, side) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '">' + s + "</text>"; }
  function px(v) { return X0 + (v - A) * (X1 - X0) / (B - A); }
  function bar(lo, hi, y, hex) {                         // a bar that ends in an arrow where the picture is too narrow
    var a = px(lo), b = Math.min(px(hi), X1 + 14), w = Math.max(b - a, 1.5), off = px(hi) > X1 + 14;
    return '<rect x="' + a.toFixed(2) + '" y="' + y + '" width="' + w.toFixed(2) + '" height="20" ' + ink("fill", hex) + ' fill-opacity="0.6"/>'
      + (off ? '<path ' + ink("fill", hex) + ' d="M' + (b + 12) + "," + (y + 10) + " L" + b + "," + (y - 3) + " L" + b + "," + (y + 23) + ' Z"/>' : "");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = 5 / 84.01 * 44.01, p = Math.pow(10, v.d - 1), x = Math.round(n * p) / p, half = 0.5 / p;
      return { lo: x - half, hi: x + half, x: x, say: v.d > 3 ? "tail" : v.d === 3 ? "close" : v.d === 2 ? "right" : "waste" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", k, q;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<text class="lab" x="200" y="26" text-anchor="middle" style="font-size:20px">' + t.num(m.x, v.d - 1) + " g</text>");
      out.push(text("lab", X0, 50, vi ? "cái cân cho phép" : "the scale allows", "start") + bar(LOW, HIGH, 56, SAID));
      out.push(text("lab", X0, 100, vi ? "con số khẳng định" : "the number claims", "start") + bar(m.lo, m.hi, 106, SEEN));
      out.push('<line class="axis" x1="' + (X0 - 8) + '" y1="150" x2="' + (X1 + 14) + '" y2="150"/>');
      for (k = 0; k <= 4; k++) {
        q = A + 0.05 * k;
        out.push('<line class="axis" x1="' + px(q).toFixed(1) + '" y1="146" x2="' + px(q).toFixed(1) + '" y2="154"/>' + text("lab", px(q), 170, t.num(q, 2)));
      }
      out.push(text("lab", 200, 190, vi ? "gam carbon dioxide" : "grams of carbon dioxide"));
      return out.join("");
    },
  };
})());
