/* T6, chapter 2: the noise and the bend of one short step, and both together as the root of the sum of the squares. See figure.yaml. */
chbFigure("rfd-how-little", (function () {
  var W = 460, H = 260, X0 = 50, X1 = 440, Y0 = 212, Y1 = 40, TOP = 60, BLUE = "#1864AB", RED = "#BE123C";
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function noise(x, a) { return Math.SQRT2 * a / x; }
  function bend(x, n) {
    var t = n === 1 ? -Math.log(1 - x) : x / (1 - x);
    return -100 * (x / t / Math.pow(1 - x / 2, n) - 1);
  }
  function both(x, n, a) { return Math.sqrt(Math.pow(noise(x, a), 2) + Math.pow(bend(x, n), 2)); }
  function sy(p) { return Y0 - (Y0 - Y1) * p / TOP; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = v.part / 100, k, best = 5, b = both(x, v.order, v.error);
      for (k = 5; k <= 80; k++) if (both(k / 100, v.order, v.error) < both(best / 100, v.order, v.error)) best = k;
      return {
        noise: noise(x, v.error), bend: bend(x, v.order), both: b, best: best,
        say: b < 1.08 * both(best / 100, v.order, v.error) ? "good" : v.part < best ? "short" : "long"
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", k, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      function box(x, from, to, hex) {
        return '<rect x="' + x + '" y="' + t.f2(sy(to)) + '" width="70" height="' + t.f2(sy(from) - sy(to)) + '" style="fill:' + hex + ";fill-opacity:.45;stroke:" + ink(hex) + '"/>';
      }
      function text(x, y, s, hex) {
        return '<text class="lab" x="' + x + '" y="' + t.f2(y) + '" text-anchor="middle"' + (hex ? ' style="fill:' + ink(hex) + '"' : "") + ">" + s + "</text>";
      }
      for (k = 0; k <= TOP; k += 20) {
        out += '<line class="grid" x1="' + X0 + '" y1="' + t.f2(sy(k)) + '" x2="' + X1 + '" y2="' + t.f2(sy(k)) + '"/>';
        out += '<text class="num" x="' + (X0 - 7) + '" y="' + t.f2(sy(k) + 4) + '" text-anchor="end">' + k + "</text>";
      }
      out += '<path class="axis" d="M' + X0 + " " + Y1 + "V" + Y0 + "H" + X1 + '"/>';
      out += '<text class="lab" x="' + X0 + '" y="20" text-anchor="start">' + (vi ? "phần của tốc độ, tính bằng phần trăm" : "share of the rate, in percent") + "</text>";
      out += box(80, 0, m.noise, BLUE) + box(200, 0, m.bend, RED);
      out += box(345, 0, m.both, "#6B7280");
      out += text(115, sy(m.noise) - 7, t.num(m.noise, 1), BLUE) + text(235, sy(m.bend) - 7, t.num(m.bend, 1), RED) + text(380, sy(m.both) - 7, t.num(m.both, 1));
      out += text(115, Y0 + 20, vi ? "nhiễu" : "noise", BLUE) + text(235, Y0 + 20, vi ? "độ cong" : "bend", RED) + text(380, Y0 + 20, vi ? "cả hai" : "both");
      return out;
    }
  };
})());
