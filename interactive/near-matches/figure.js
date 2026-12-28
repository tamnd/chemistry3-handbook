/* B3, chapter 14: how many places with GG beside them fit to a guide of k letters by chance, when at most w letters may be wrong. Expected number: 2N/16 times the sum of C(k, i) 3^i for
   i from 0 to w, over 4^k; see figure.yaml. The still twin is figs/B3/b3-14-near-matches.py. */
chbFigure("near-matches", (function () {
  var W = 440, H = 332, PLACES = [48502, 4.64e6, 3.055e9], INKS = ["#1E3A8A", "#0E7490", "#4D7C0F", "#B45309", "#BE123C"], GREY = "#6B7280";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, s, anchor) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function axis(x1, y1, x2, y2) { return '<line class="axis" x1="' + f1(x1) + '" y1="' + f1(y1) + '" x2="' + f1(x2) + '" y2="' + f1(y2) + '"/>'; }
  function line(x1, y1, x2, y2, hex, w, dash) {
    return '<line x1="' + f1(x1) + '" y1="' + f1(y1) + '" x2="' + f1(x2) + '" y2="' + f1(y2) + '" stroke-width="' + w + '"' + (dash ? ' stroke-dasharray="' + dash + '"' : "") + " " + ink("stroke", hex) + "/>";
  }
  function box(x, y, w, h, hex, o) {
    return '<rect x="' + f1(x) + '" y="' + f1(y) + '" width="' + f1(w) + '" height="' + f1(Math.max(h, 0)) + '" fill="' + hex + '" fill-opacity="' + o + '" stroke-width="1.3" ' + ink("stroke", hex) + "/>";
  }
  function texts(k, w) { for (var i = 0, s = 0, c = 1; i <= w; i++) { s += c; c = c * 3 * (k - i) / (i + 1); } return Math.round(s); }
  function count(k, w, g) { return 2 * PLACES[g] / 16 * texts(k, w) / Math.pow(4, k); }
  function power(x) { return Math.log(x) / Math.LN10; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { var x = count(v.k, v.w, v.g); return { texts: texts(v.k, v.w), power: power(x), say: x < 0.1 ? "rare" : x <= 10 ? "some" : "many" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, w, p, x = count(v.k, v.w, v.g), e = Math.floor(power(x) + 1e-9), s;
      function X(k) { return 62 + 30 * (k - 10); }
      function Y(p) { return 168 - 13.6 * p; }
      out += axis(X(10), Y(-8.6), X(20) + 6, Y(-8.6)) + axis(X(10), Y(-8.6), X(10), Y(8.4));
      for (p = -8; p <= 8; p += 2) out += axis(X(10) - 4, Y(p), X(10), Y(p)) + text(X(10) - 8, Y(p) + 4, p === 0 ? "1" : "10" + '<tspan dy="-5" font-size="75%">' + (p < 0 ? "\u2212" : "") + Math.abs(p) + "</tspan>", "end");
      for (k = 10; k <= 20; k += 2) out += axis(X(k), Y(-8.6), X(k), Y(-8.6) + 4) + text(X(k), Y(-8.6) + 17, k);
      out += line(X(10), Y(0), X(20) + 6, Y(0), GREY, 1.3, "4 3") + text(X(20) + 12, Y(0) + 4, vi ? "một chỗ" : "one place", "start");
      for (w = 0; w < 5; w++) {
        for (k = 10; k < 20; k++) out += line(X(k), Y(power(count(k, w, v.g))), X(k + 1), Y(power(count(k + 1, w, v.g))), INKS[w], w === v.w ? 3 : 1);
        out += line(372, 24 + 17 * w, 388, 24 + 17 * w, INKS[w], w === v.w ? 3 : 1) + text(394, 28 + 17 * w, w === 0 ? (vi ? "0 sai" : "0 wrong") : "\u2264 " + w);
      }
      out = out.replace(/text-anchor="middle">(0 sai|0 wrong|\u2264 \d)/g, 'text-anchor="start">$1');
      out += '<circle cx="' + f1(X(v.k)) + '" cy="' + f1(Y(m.power)) + '" r="6" ' + ink("fill", INKS[v.w]) + "/>";
      s = (x / Math.pow(10, e)).toFixed(1);
      if (s === "10.0") { s = "1.0"; e += 1; }
      if (vi) s = s.replace(".", ",");
      s += " \u00d7 10" + '<tspan dy="-5" font-size="75%">' + (e < 0 ? "\u2212" : "") + Math.abs(e) + "</tspan>";
      out += text(76, Y(-8.6) - 28, (vi ? "số chỗ dự kiến:" : "expected places:"), "start") + text(76, Y(-8.6) - 10, s, "start");
      out += text(X(10) + 6, 16, vi ? "số chỗ khớp do ngẫu nhiên" : "places that fit by chance", "start");
      return out + text(X(15), Y(-8.6) + 34, (vi ? "số chữ của RNA dẫn đường, " : "letters of the guide, ") + ["phage lambda", "E. coli", vi ? "bộ gen người" : "our genome"][v.g]);
    },
  };
})());
