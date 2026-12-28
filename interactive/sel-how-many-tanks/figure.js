/* T6, chapter 3: the inverse rate of a first-order reaction, N equal tanks as rectangles under it, and the tube as the area below the curve. See figure.yaml. */
chbFigure("sel-how-many-tanks", (function () {
  var W = 460, H = 280, X0 = 50, X1 = 440, Y0 = 232, Y1 = 40, TOP = 10, BLUE = "#1864AB", ORANGE = "#C2500A";
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function needs(n, x) { return n * (Math.pow(1 - x, -1 / n) - 1); }
  function sx(x) { return X0 + (X1 - X0) * x; }
  function sy(p) { return Y0 - (Y0 - Y1) * p / TOP; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = v.part / 100, row = needs(v.n, x), tube = -Math.log(1 - x), more = 100 * (row / tube - 1);
      return { row: row, tube: tube, more: more, say: v.n === 1 ? "one" : more > 25 ? "few" : "many" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", x = v.part / 100, k, a = 0, b, u, d, step = m.row / v.n;
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      for (k = 0; k <= TOP; k += 2) {
        out += '<line class="grid" x1="' + X0 + '" y1="' + t.f2(sy(k)) + '" x2="' + X1 + '" y2="' + t.f2(sy(k)) + '"/>';
        out += '<text class="num" x="' + (X0 - 7) + '" y="' + t.f2(sy(k) + 4) + '" text-anchor="end">' + k + "</text>";
      }
      for (k = 0; k <= 100; k += 20) out += '<text class="num" x="' + t.f2(sx(k / 100)) + '" y="' + (Y0 + 17) + '" text-anchor="middle">' + k + "</text>";
      for (k = 0; k < v.n; k++) {
        b = 1 - (1 - a) / (1 + step);
        out += '<rect x="' + t.f2(sx(a)) + '" y="' + t.f2(sy(1 / (1 - b))) + '" width="' + t.f2(sx(b) - sx(a)) + '" height="' + t.f2(Y0 - sy(1 / (1 - b))) + '" style="fill:' + BLUE + ";fill-opacity:.28;stroke:" + ink(BLUE) + '"/>';
        a = b;
      }
      d = "M" + X0 + " " + Y0;
      for (k = 0; k <= 60; k++) { u = x * k / 60; d += "L" + t.f2(sx(u)) + " " + t.f2(sy(1 / (1 - u))); }
      out += '<path d="' + d + "L" + t.f2(sx(x)) + " " + Y0 + 'Z" style="fill:' + ORANGE + ';fill-opacity:.38;stroke:none"/>';
      d = "";
      for (k = 0; k <= 90; k++) { u = k / 100; d += (k ? "L" : "M") + t.f2(sx(u)) + " " + t.f2(sy(1 / (1 - u))); }
      out += '<path class="path" d="' + d + '" fill="none"/>';
      out += '<path class="axis" d="M' + X0 + " " + Y1 + "V" + Y0 + "H" + X1 + '" fill="none"/>';
      out += '<text class="lab" x="' + X0 + '" y="20" text-anchor="start">' + (vi ? "c\u2080/r, tính theo 1/k" : "c\u2080/r, in units of 1/k") + "</text>";
      out += '<text class="lab" x="' + X1 + '" y="' + (Y0 + 37) + '" text-anchor="end">' + (vi ? "độ chuyển hoá, phần trăm" : "conversion, percent") + "</text>";
      return out;
    }
  };
})());
