/* P9, chapter 5: one flask and three fractions; see figure.yaml. */
chbFigure("three-fractions", (function () {
  var W = 460, H = 250, LIGHT = "#6D28D9", REACT = "#15803D", GRAY = "#6B7280", SENT = 2, PHI = 0.29, K = 44, Y = 112;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor, extra) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>"; }
  function stream(x0, y0, x1, y1, w, hex, o) {
    var h = w / 2, m = (x0 + x1) / 2;
    function f(v) { return v.toFixed(1); }
    return '<path d="M' + f(x0) + " " + f(y0 - h) + " C" + f(m) + " " + f(y0 - h) + " " + f(m) + " " + f(y1 - h) + " " + f(x1) + " " + f(y1 - h) + " L" + f(x1) + " " + f(y1 + h) +
      " C" + f(m) + " " + f(y1 + h) + " " + f(m) + " " + f(y0 + h) + " " + f(x0) + " " + f(y0 + h) + ' Z" fill-opacity="' + o + '" ' + ink("fill", hex) + "/>";
  }
  function flows(v) {
    var taken = SENT * (1 - Math.pow(10, -v.a)), good = PHI * taken;
    return { taken: taken, passes: SENT - taken, good: good, heat: taken - good };
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var f = flows(v), share = f.taken / SENT;
      return { product: f.good, taken: f.good / f.taken, sent: f.good / SENT, say: share < 0.45 ? "thin" : share < 0.95 ? "middle" : "thick" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", f = flows(v), top = Y - K * SENT / 2, low = Y + K * SENT / 2, cut = top + K * f.passes;
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      function num(x, d) { return vi ? x.toFixed(d).replace(".", ",") : x.toFixed(d); }
      out += stream(6, Y, 110, Y, K * SENT, LIGHT, 0.35);
      out += stream(110, top + K * f.passes / 2, 320, 24 + K * f.passes / 2, K * f.passes, LIGHT, 0.35);
      out += stream(110, cut + K * f.taken / 2, 200, cut + K * f.taken / 2, K * f.taken, LIGHT, 0.6);
      out += stream(200, cut + K * f.good / 2, 320, 140, K * f.good, REACT, 0.75);
      out += stream(200, low - K * f.heat / 2, 320, 200, K * f.heat, GRAY, 0.4);
      out += '<rect x="110" y="' + (top - 14) + '" width="90" height="' + (K * SENT + 28) + '" rx="6" fill="none" stroke-width="2" ' + ink("stroke", "#5B8DB8") + "/>";
      out += text(58, Y - 4, vi ? "chiếu tới" : "sent") + text(58, Y + 14, num(SENT, 1) + " mmol");
      out += text(155, low + 32, (vi ? "hấp thụ " : "taken ") + num(f.taken, 2));
      out += text(328, 24 + K * f.passes / 2 + 5, (vi ? "đi qua " : "pass ") + num(f.passes, 2), "start");
      out += text(328, 145, (vi ? "sản phẩm " : "product ") + num(f.good, 2), "start", ' font-weight="bold"');
      out += text(328, 205, (vi ? "nhiệt " : "heat ") + num(f.heat, 2), "start");
      return out;
    },
  };
})());
