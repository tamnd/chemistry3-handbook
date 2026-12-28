/* Q2, chapter 3: two bell curves with free exponents copy the function of the hydrogen atom; see figure.yaml. */
chbFigure("choose-the-bells", (function () {
  var W = 460, H = 270, X0 = 46, X1 = 440, Y0 = 226, Y1 = 26, PM = 52.917721, PI = Math.PI, RED = "#BE123C", GREY = "#6B7280", BLUE = "#1D4ED8", ORANGE = "#B45309";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) {
    return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function px(r) { return X0 + (X1 - X0) * r / 205; }
  function py(h) { return Y0 - (Y0 - Y1) * h / 1.05; }
  function erfc(x) {
    var term = x, sum = x, n;
    for (n = 1; n < 200; n += 1) { term *= 2 * x * x / (2 * n + 1); sum += term; }
    return 1 - 2 / Math.sqrt(PI) * Math.exp(-x * x) * sum;
  }
  function withAtom(g) {                  /* overlap of a normalized bell with the function of hydrogen */
    var a = 1 / (2 * Math.sqrt(g)), i0 = Math.exp(a * a) * erfc(a) * Math.sqrt(PI) / (2 * Math.sqrt(g)), i1 = (1 - i0) / (2 * g);
    return 4 * Math.sqrt(PI) * Math.pow(2 * g / PI, 0.75) * (i0 - i1) / (2 * g);
  }
  function bell(g, r) { return Math.sqrt(PI) * Math.pow(2 * g / PI, 0.75) * Math.exp(-g * r * r); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var g = v.wide, h = v.narrow, s = Math.pow(2 * Math.sqrt(g * h) / (g + h), 1.5), a = withAtom(g), b = withAtom(h);
      var x = (a - s * b) / (1 - s * s), y = (b - s * a) / (1 - s * s), q = x * a + y * b, miss = 100 * (1 - q);
      return { first: x / Math.sqrt(q), second: y / Math.sqrt(q), missed: miss, say: miss < 0.4 ? "close" : miss < 1.5 ? "near" : miss < 4.27248450567 ? "poor" : "worse" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, k, kinds;
      function path(f) {                  /* only the part inside the plot */
        var d = "", r, h, on = false;
        for (r = 0; r <= 205; r += 0.5) {
          h = f(r / PM);
          if (h > 1.05 || h < -0.004) { on = false; continue; }
          d += (on ? "L" : "M") + px(r).toFixed(1) + " " + py(h).toFixed(1);
          on = true;
        }
        return d;
      }
      out += line("axis", X0, Y0, X1, Y0) + line("axis", X0, Y0, X0, Y1 - 6);
      for (i = 0; i <= 4; i += 1) out += line("tick", px(50 * i), Y0, px(50 * i), Y0 + 5) + text("num", px(50 * i), Y0 + 19, String(50 * i));
      for (i = 0; i <= 2; i += 1) out += line("tick", X0 - 5, py(i / 2), X0, py(i / 2)) + text("num", X0 - 9, py(i / 2) + 4, t.num(i / 2, i === 1 ? 1 : 0), "end");
      out += text("num", (X0 + X1) / 2, 263, vi ? "khoảng cách tới hạt nhân, pm" : "distance from the nucleus, pm") + text("num", 6, 13, vi ? "độ cao, 1 = hàm của hydro tại hạt nhân" : "height, 1 = the function of hydrogen at the nucleus", "start");
      kinds = [[function (r) { return m.first * bell(v.wide, r); }, BLUE, 1.3, ""], [function (r) { return m.second * bell(v.narrow, r); }, ORANGE, 1.3, ""],
        [function (r) { return m.first * bell(v.wide, r) + m.second * bell(v.narrow, r); }, RED, 2.6, ""], [function (r) { return Math.exp(-r); }, GREY, 1.8, ' stroke-dasharray="5 4"']];
      for (k = 0; k < 4; k += 1) out += '<path fill="none" d="' + path(kinds[k][0]) + '" stroke-width="' + kinds[k][2] + '"' + kinds[k][3] + " " + ink("stroke", kinds[k][1]) + "/>";
      kinds = vi ? [["hàm của hydro", GREY], ["tổng của hai chuông", RED], ["chuông rộng", BLUE], ["chuông hẹp", ORANGE]] : [["the function of hydrogen", GREY], ["the sum of the two bells", RED], ["the wide bell", BLUE], ["the narrow bell", ORANGE]];
      for (k = 0; k < 4; k += 1) out += line("", 248, 44 + 20 * k, 270, 44 + 20 * k, ' stroke-width="2.4" ' + ink("stroke", kinds[k][1])) + text("num", 278, 48 + 20 * k, kinds[k][0], "start");
      if (m.first < 0 || m.second < 0) {
        out += text("num", 248, 136, vi ? "Một trọng số âm: đường của" : "One weight is negative: the curve", "start");
        out += text("num", 248, 152, vi ? "chuông đó nằm dưới trục." : "of that bell lies under the axis.", "start");
      }
      return out;
    },
  };
})());
