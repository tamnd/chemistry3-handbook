/* P8, chapter 3: three pulls at the rim of a drop, and the angle at which they balance along the floor. See figure.yaml. */
chbFigure("wtn-three-arrows", (function () {
  var WATER = "#7DB8E8", EDGE = "#174F86", PULL = "#C2410C", GREY = "#6B7280", S = 1.5, X = 160, Y = 180, R = Math.PI / 180;
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, words, more) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" ' + (more || "") + ">" + words + "</text>"; }
  function arrow(x0, y0, x1, y1, hex) {
    var a = Math.atan2(y1 - y0, x1 - x0), n = Math.min(9, 0.6 * Math.hypot(x1 - x0, y1 - y0)), p, k = [];
    if (n < 0.6) return "";
    for (p = -1; p < 2; p += 2) k.push(f1(x1 - n * Math.cos(a + p * 0.4)) + "," + f1(y1 - n * Math.sin(a + p * 0.4)));
    return '<line x1="' + f1(x0) + '" y1="' + f1(y0) + '" x2="' + f1(x1 - 0.7 * n * Math.cos(a)) + '" y2="' + f1(y1 - 0.7 * n * Math.sin(a)) + '" stroke-width="2.6" style="' + ink("stroke", hex) + '"/>' +
      '<polygon points="' + f1(x1) + "," + f1(y1) + " " + k.join(" ") + '" style="' + ink("fill", hex) + '"/>';
  }
  /* the outline of a piece of a ball with a fixed volume, left rim at X */
  function cap(deg) {
    var th = Math.max(5, Math.min(179, deg)) * R, c = Math.cos(th), r = 48.5 * Math.pow(4 / ((2 + c) * (1 - c) * (1 - c)), 1 / 3), m = X + r * Math.sin(th), k, a, out = [];
    for (k = 0; k <= 90; k++) { a = -th + 2 * th * k / 90; out.push(f1(m + r * Math.sin(a)) + "," + f1(Y + r * c - r * Math.cos(a))); }
    return out.join(" ");
  }
  return {
    view: "0 0 476 250",
    model: function (v) {
      var c = (v.s - v.l) / v.g, th = c >= 1 ? 0 : c <= -1 ? 180 : Math.acos(c) / R;
      return { gain: v.s - v.l, th: th, say: c >= 1 ? "film" : c <= -1 ? "ball" : c >= 0 ? "wets" : "not" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="476" height="250"/>', a = m.th * R, tx = X + v.g * S * Math.cos(a), ty = Y - v.g * S * Math.sin(a), k, arc = [];
      out += '<rect x="20" y="' + Y + '" width="436" height="12" fill="' + GREY + '" fill-opacity="0.35"/>';
      if (m.th === 0) out += '<rect x="20" y="' + (Y - 7) + '" width="436" height="7" fill="' + WATER + '" fill-opacity="0.8"/>';
      else out += '<polygon points="' + cap(m.th) + '" fill="' + WATER + '" fill-opacity="0.65" stroke-width="1.6" style="' + ink("stroke", EDGE) + '"/>';
      out += '<line x1="20" y1="' + Y + '" x2="456" y2="' + Y + '" stroke-width="1.2" style="' + ink("stroke", GREY) + '"/>';
      if (m.th > 0) {
        for (k = 0; k <= 24; k++) arc.push(f1(X + 26 * Math.cos(a * k / 24)) + "," + f1(Y - 26 * Math.sin(a * k / 24)));
        out += '<polyline points="' + arc.join(" ") + '" fill="none" stroke-width="1.1" style="' + ink("stroke", GREY) + '"/>';
      }
      out += arrow(X, Y, X - v.s * S, Y, PULL) + arrow(X, Y, X + v.l * S, Y, PULL) + arrow(X, Y, tx, ty, EDGE);
      out += text(X - 6, 210, (vi ? "rắn khô " : "dry solid ") + t.num(v.s, 1), 'text-anchor="end"') + text(X + 6, 210, (vi ? "rắn dưới nước " : "solid under water ") + t.num(v.l, 1)) +
        text(Math.max(40, Math.min(tx, 400)), Math.min(ty - 9, Y - 34), (vi ? "mặt nước " : "water ") + t.num(v.g, 1), m.th > 90 ? 'text-anchor="' + (tx < 90 ? "start" : "middle") + '"' : 'text-anchor="' + (tx > 60 ? "start" : "middle") + '"');
      out += text(20, 236, (vi ? "phần chất rắn được lợi: " : "gain of the solid: ") + t.num(v.s, 1) + " \u2212 " + t.num(v.l, 1) + " = " + (m.gain < 0 ? "\u2212" : "") + t.num(Math.abs(m.gain), 1) + " mN/m");
      return out + text(20, 20, vi ? "ba lực kéo ở mép giọt nước, mN/m" : "three pulls at the rim of a drop, mN/m");
    }
  };
})());
