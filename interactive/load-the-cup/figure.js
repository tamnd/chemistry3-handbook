/* A3, chapter 5: a cup of 1 cm seen from above, with light of 347.5 nm from the left, and the glow of its middle fifth; see figure.yaml.
   The absorbance is 5,405 L/(mol cm) times the concentration, for 324.42 g/mol. */
chbFigure("load-the-cup", (function () {
  var W = 460, H = 290, IN = "#7C3AED", GLOW = "#1D4ED8", SEE = "#0F6868", LAMP = "#A16207", GLASS = "#64748B", PER = 5405 / 324420, BEST = Math.log(1.5) / Math.LN10 / 0.2;
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function part(a, p, q) { return Math.pow(10, -a * p) - Math.pow(10, -a * q); }
  function glow(c) { return 100 * part(PER * c, 0.4, 0.6) / part(BEST, 0.4, 0.6); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { a: PER * v.c, left: 100 * Math.pow(10, -PER * v.c / 2), glow: glow(v.c), say: v.c <= 20 ? "little" : v.c < 35 ? "rise" : v.c <= 75 ? "top" : "less" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', a = PER * v.c, i, d = "", x0 = 60, s = 150, y0 = 84, full = part(PER * 130, 0, 0.025);
      for (i = 0; i < 40; i++) out += '<rect x="' + t.f2(x0 + s * i / 40) + '" y="' + y0 + '" width="' + t.f2(s / 40) + '" height="150" style="fill:' + GLOW + ";fill-opacity:" + (0.95 * Math.sqrt(part(a, i / 40, (i + 1) / 40) / full)).toFixed(3) + '"/>';
      out += '<rect x="' + x0 + '" y="' + y0 + '" width="' + s + '" height="150" style="fill:none;stroke:' + ink(GLASS) + ';stroke-width:2"/>';
      [114, 159, 204].forEach(function (y) { out += '<path d="M12 ' + y + "H46" + '" style="stroke:' + ink(IN) + ';stroke-width:1.8"/><path d="M56 ' + y + "l-10 4v-8Z" + '" style="fill:' + ink(IN) + '"/>'; });
      [0.4, 0.6].forEach(function (p) { out += '<path d="M' + (x0 + s * p) + " 62V" + (y0 + 150) + '" style="stroke:' + ink(SEE) + ';stroke-width:1.5;stroke-dasharray:5 3"/>'; });
      out += '<rect x="85" y="34" width="100" height="26" style="fill:' + SEE + ";fill-opacity:0.15;stroke:" + ink(SEE) + ';stroke-width:1.5"/>' + text("lab", 135, 52, vi ? "đầu dò" : "detector");
      out += text("num", 135, 252, vi ? "cốc nhìn từ trên xuống" : "the cup from above");
      function X(c) { return 266 + 180 * c / 135; }
      function Y(g) { return 234 - 1.7 * g; }
      for (i = 0; i <= 67; i++) d += (i ? "L" : "M") + t.f2(X(2 * i)) + " " + t.f2(Y(glow(2 * i)));
      out += '<path class="axis" d="M266 56V234H446" style="fill:none"/><path d="' + d + '" style="fill:none;stroke:' + ink(GLOW) + ';stroke-width:2.4"/>';
      [0, 50, 100].forEach(function (c) { out += '<line class="axis" x1="' + t.f2(X(c)) + '" x2="' + t.f2(X(c)) + '" y1="234" y2="238"/>' + text("num", X(c), 251, c); });
      out += '<path d="M' + t.f2(X(v.c)) + " 234V" + t.f2(Y(m.glow)) + '" style="stroke:var(--ink, #1a1a1a);stroke-width:1;stroke-dasharray:3 3"/><circle cx="' + t.f2(X(v.c)) + '" cy="' + t.f2(Y(m.glow)) + '" r="6" style="fill:' + ink(GLOW) + '"/>';
      return out + text("lab", 250, 36, vi ? "ánh huỳnh quang ở giữa" : "glow of the middle", "start") + text("lab", 356, 274, vi ? "quinine, mg/L" : "quinine, mg/L");
    }
  };
})());
