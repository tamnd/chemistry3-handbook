/* S13, chapter 12: a find on the curve of carbon-14. A little new carbon lifts the share, and the clock shows a smaller age. */
chbFigure("clock-of-a-bone", (function () {
  var W = 430, H = 226, X0 = 44, X1 = 410, Y0 = 178, Y1 = 28, END = 50000, HALF = 5700, FIND = "#B3471B";

  function mix(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function X(t) { return X0 + (X1 - X0) * t / END; }
  function Y(q) { return Y0 - (Y0 - Y1) * q; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var f = v.fresh / 100, share = (1 - f) * Math.pow(0.5, v.age / HALF) + f, seen = share >= 1 ? 0 : HALF * Math.log2(1 / share), gap = v.age - seen;
      return { share: 100 * share, seen: seen, gap: Math.round(gap), say: v.age === 0 ? "alive" : v.fresh === 0 ? "clean" : gap < 1000 ? "small" : "large" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], pts = [], i, q = m.share / 100;
      var paint = ' stroke="' + FIND + '" style="stroke:' + mix(FIND) + '"';
      [0, 0.25, 0.5, 0.75, 1].forEach(function (y) {
        if (y) out.push('<line class="grid" x1="' + X0 + '" y1="' + Y(y) + '" x2="' + X1 + '" y2="' + Y(y) + '"/>');
        out.push(text("num", X0 - 6, Y(y) + 3.5, 100 * y, "end"));
      });
      [0, 10, 20, 30, 40, 50].forEach(function (x) {
        if (x) out.push('<line class="grid" x1="' + X(1000 * x) + '" y1="' + Y0 + '" x2="' + X(1000 * x) + '" y2="' + Y1 + '"/>');
        out.push(text("num", X(1000 * x), Y0 + 13, x));
      });
      out.push('<path class="axis" d="M' + X0 + " " + (Y1 - 6) + "V" + Y0 + "H" + (X1 + 6) + '"/>');
      out.push(text("lab", X0 - 4, 14, vi ? "carbon-14 còn lại (%)" : "carbon-14 left (%)", "start"));
      out.push(text("lab", X1 + 6, Y0 + 30, vi ? "thời gian từ khi chết (nghìn năm)" : "time since death (thousands of years)", "end"));
      for (i = 0; i <= 200; i++) pts.push(t.f2(X(250 * i)) + "," + t.f2(Y(Math.pow(0.5, 250 * i / HALF))));
      out.push('<polyline class="path" points="' + pts.join(" ") + '"/>');
      // the find: its true age as a dot on the axis, its share, and the age that the curve gives for it
      out.push('<line class="ref" x1="' + t.f2(X(v.age)) + '" y1="' + Y0 + '" x2="' + t.f2(X(v.age)) + '" y2="' + Y1 + '"/>');
      out.push('<line stroke-width="1.5" stroke-dasharray="4 3"' + paint + ' x1="' + X0 + '" y1="' + t.f2(Y(q)) + '" x2="' + t.f2(X(m.seen)) + '" y2="' + t.f2(Y(q)) + '"/>');
      out.push('<line stroke-width="1.8"' + paint + ' x1="' + t.f2(X(m.seen)) + '" y1="' + t.f2(Y(q)) + '" x2="' + t.f2(X(m.seen)) + '" y2="' + Y0 + '"/>');
      out.push('<circle r="4" fill="' + FIND + '" style="fill:' + mix(FIND) + '" cx="' + t.f2(X(m.seen)) + '" cy="' + t.f2(Y(q)) + '"/>');
      out.push('<circle class="dot" r="3.4" cx="' + t.f2(X(v.age)) + '" cy="' + Y0 + '"/>');
      i = X(v.age) > 330 ? "end" : "start";
      out.push(text("lab", X(v.age) + (i === "end" ? -6 : 6), Y1 + 12, vi ? "tuổi thật" : "true age", i));
      return out.join("");
    },
  };
})());
