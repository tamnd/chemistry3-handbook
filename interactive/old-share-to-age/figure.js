/* P10, chapter 7: the radiocarbon age of a share that the reader chooses, with a doubt of 0.3 percent points in the share. See figure.yaml. */
chbFigure("old-share-to-age", (function () {
  var W = 460, H = 310, L = 48, R = 440, FOOT = 254, TOP = 34, MEAN = 8033, DOUBT = 0.3, HIGH = 50000;
  function ink(c) { return "color-mix(in srgb, " + c + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, anchor, colour) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (colour ? ' style="fill:' + ink(colour) + '"' : "") + ">" + s + "</text>";
  }
  function age(p) { return -MEAN * Math.log(p / 100); }
  function sx(p) { return R - (R - L) * p / 100; }
  function sy(a) { return FOOT - (FOOT - TOP) * a / HIGH; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = age(v.f + DOUBT), b = age(v.f - DOUBT), wide = b - a;
      return { age: age(v.f), young: a, old: b, say: v.f >= 100 ? "fresh" : wide < 120 ? "near" : wide < 1000 ? "wide" : "end" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], i, d = "", p, a, b;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [0, 10, 20, 30, 40, 50].forEach(function (q) {
        out.push('<line class="grid" x1="' + L + '" y1="' + t.f2(sy(1000 * q)) + '" x2="' + R + '" y2="' + t.f2(sy(1000 * q)) + '"/>');
        out.push(text("num", L - 6, sy(1000 * q) + 4, q, "end"));
      });
      [100, 80, 60, 40, 20, 0].forEach(function (q) {
        out.push('<line class="grid" x1="' + t.f2(sx(q)) + '" y1="' + TOP + '" x2="' + t.f2(sx(q)) + '" y2="' + FOOT + '"/>');
        out.push(text("num", sx(q), FOOT + 16, q));
      });
      a = Math.max(sx(v.f + DOUBT), L);
      b = sx(v.f - DOUBT);
      out.push('<rect x="' + t.f2(a) + '" y="' + t.f2(sy(Math.min(m.old, HIGH))) + '" width="' + t.f2(b - a) + '" height="' + t.f2(FOOT - sy(Math.min(m.old, HIGH))) + '" fill="#1D4ED8" fill-opacity="0.35"/>');
      p = Math.max(m.young, 0);
      out.push('<rect x="' + L + '" y="' + t.f2(sy(m.old)) + '" width="' + t.f2(b - L) + '" height="' + t.f2(Math.max(sy(p) - sy(m.old), 1)) + '" fill="#1D4ED8" fill-opacity="0.35"/>');
      for (i = 0; i <= 200; i++) { p = 100 * Math.pow(0.002, i / 200); d += (i ? "L" : "M") + t.f2(sx(p)) + " " + t.f2(sy(age(p))); }
      out.push('<path d="' + d + '" fill="none" stroke-width="2.6" style="stroke:' + ink("#0F6868") + '"/>');
      out.push('<path class="axis" d="M' + L + " " + (TOP - 8) + "V" + FOOT + "H" + (R + 8) + '" fill="none"/>');
      out.push('<circle r="5" cx="' + t.f2(sx(v.f)) + '" cy="' + t.f2(sy(m.age)) + '" stroke-width="2" style="stroke:' + ink("#1D4ED8") + ';fill:var(--paper, #ffffff)"/>');
      out.push(text("lab", 6, 18, vi ? "tuổi cacbon phóng xạ BP, nghìn năm" : "radiocarbon age BP, in thousands", "start"));
      out.push(text("lab", (L + R) / 2, FOOT + 40, vi ? "tỉ phần cacbon-14 còn lại, %" : "share of carbon-14 that is left, %"));
      return out.join("");
    }
  };
})());
