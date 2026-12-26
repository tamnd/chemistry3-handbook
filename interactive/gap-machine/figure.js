/* A3, chapter 9: one pair of peaks, with the plates and the time of the second peak to choose. See figure.yaml. */
chbFigure("gap-machine", (function () {
  var W = 460, H = 250, X0 = 24, X1 = 440, Y0 = 200, TOP = 48, FROM = 2.2, TO = 3.3, FIRST = 2.5, BLUE = "#1D4ED8", OCHRE = "#A16207";

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function px(u) { return X0 + (X1 - X0) * (u - FROM) / (TO - FROM); }
  function hill(u, at, s) { return 0.0125 / s * Math.exp(-(u - at) * (u - at) / (2 * s * s)); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = FIRST / Math.sqrt(v.plates), b = v.second / Math.sqrt(v.plates), gap = 2 * (v.second - FIRST) / (4 * a + 4 * b);
      return { gap: gap, width: 4 * a, need: v.plates * Math.pow(1.5 / gap, 2), say: gap < 0.6 ? "one" : gap < 1.5 ? "half" : "two" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", a = FIRST / Math.sqrt(v.plates), b = v.second / Math.sqrt(v.plates), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], sum = "", k, u;
      function py(h) { return Y0 - (Y0 - TOP) * h / 1.08; }
      function area(at, s, colour, dash) {
        var d = "", j, x;
        for (j = 0; j <= 80; j++) { x = at + s * (j - 40) / 10; d += (j ? "L" : "M") + t.f2(px(x)) + " " + t.f2(py(hill(x, at, s))); }
        out.push('<path d="' + d + 'Z" fill="' + colour + '" fill-opacity="0.35" stroke-width="1.2"' + dash + " " + ink("stroke", colour) + "/>");
      }
      area(FIRST, a, BLUE, "");
      area(v.second, b, OCHRE, ' stroke-dasharray="4 3"');
      for (k = 0; k <= 440; k++) { u = FROM + (TO - FROM) * k / 440; sum += (k ? "L" : "M") + t.f2(px(u)) + " " + t.f2(py(hill(u, FIRST, a) + hill(u, v.second, b))); }
      out.push('<path d="' + sum + '" fill="none" stroke-width="2" ' + ink("stroke", "#111827") + "/>");
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/>');
      for (k = 0; k <= 5; k++) { u = 2.2 + 0.2 * k; out.push('<line class="axis" x1="' + t.f2(px(u)) + '" x2="' + t.f2(px(u)) + '" y1="' + Y0 + '" y2="' + (Y0 + 4) + '"/>', text("num", px(u), Y0 + 17, t.num(u, 1))); }
      out.push(text("lab", X1, Y0 + 36, vi ? "phút" : "minutes", "end"), text("lab", 12, 18, vi ? "đường đậm là tất cả những gì đầu dò thấy" : "the thick line is all that the detector sees", "start"));
      out.push(text("num", X1, 18, vi ? "mô hình" : "model", "end"));
      return out.join("");
    },
  };
})());
