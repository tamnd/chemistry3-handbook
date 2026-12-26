/* B1, chapter 14: the level of a product with and without a brake on its own line; see figure.yaml. */
chbFigure("strong-and-weak-brake", (function () {
  var W = 460, H = 420, X0 = 52, X1 = 440, Y0 = 350, Y1 = 50, END = 14, TOP = 4, HOT = "#BE123C", BLUE = "#0E7490";
  var WORDS = {
    en: ["product P", "no brake", "brake", "time, in units of the model"],
    vi: ["sản phẩm P", "không phanh", "có phanh", "thời gian, theo đơn vị của mô hình"]
  };
  function rate(P, h, k) { return 2 / (1 + Math.pow(P, h)) - k * P; }
  function rest(h, k) {
    var a = 0, b = 10, c, i;
    for (i = 0; i < 80; i++) { c = (a + b) / 2; if (rate(c, h, k) > 0) a = c; else b = c; }
    return (a + b) / 2;
  }
  function curve(h, k) {
    var out = [[0, 1], [2, 1]], P = 1, d = 0.02, a, b, i;
    for (i = 1; i <= (END - 2) / d + 0.5; i++) {
      a = rate(P, h, k);
      b = rate(P + d * a, h, k);
      P += d * (a + b) / 2;
      if (i % 10 === 0) out.push([2 + i * d, P]);
    }
    return out;
  }
  function across(s) { return X0 + (X1 - X0) * s / END; }
  function up(P) { return Y0 - (Y0 - Y1) * P / TOP; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var P = rest(v.brake, v.use);
      return { level: P, flow: v.use * P, without: 1 / v.use, say: v.use === 1 ? "same" : v.brake === 0 ? "free" : v.use < 1 ? "less" : "more" };
    },
    draw: function (v, m, t) {
      var words = WORDS[t.lang] || WORDS.en, svg = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      function text(x, y, s, anchor, more) { svg += '<text class="lab" x="' + t.f2(x) + '" y="' + t.f2(y) + '" text-anchor="' + anchor + '" style="font-size:16px' + (more || "") + '">' + s + "</text>"; }
      function line(points, colour, wide) {
        svg += '<path d="' + points.map(function (p, i) { return (i ? "L" : "M") + t.f2(across(p[0])) + " " + t.f2(up(p[1])); }).join(" ") + '" fill="none" stroke="' + colour + '" stroke-width="' + wide + '"/>';
      }
      [0, 1, 2, 3, 4].forEach(function (P) {
        svg += '<line x1="' + X0 + '" y1="' + t.f2(up(P)) + '" x2="' + X1 + '" y2="' + t.f2(up(P)) + '" stroke="' + (P ? "#D1D5DB" : "#374151") + '" stroke-width="' + (P ? 1 : 1.6) + '"/>';
        text(X0 - 10, up(P) + 5, String(P), "end");
      });
      svg += '<line x1="' + X0 + '" y1="' + Y1 + '" x2="' + X0 + '" y2="' + Y0 + '" stroke="#374151" stroke-width="1.6"/>';
      svg += '<line x1="' + t.f2(across(2)) + '" y1="' + Y1 + '" x2="' + t.f2(across(2)) + '" y2="' + Y0 + '" stroke="#6B7280" stroke-width="1.4" stroke-dasharray="5 4"/>';
      [0, 2, 4, 6, 8, 10, 12, 14].forEach(function (s) { text(across(s), Y0 + 22, String(s), "middle"); });
      line(curve(0, v.use), BLUE, 6);
      line(curve(v.brake, v.use), HOT, 3);
      text(14, 28, words[0], "start");
      text((X0 + X1) / 2, Y0 + 50, words[3], "middle");
      svg += '<line x1="196" y1="23" x2="222" y2="23" stroke="' + BLUE + '" stroke-width="6"/><line x1="322" y1="23" x2="344" y2="23" stroke="' + HOT + '" stroke-width="3"/>';
      text(228, 28, words[1], "start", ";fill:" + BLUE);
      text(350, 28, words[2], "start", ";fill:" + HOT);
      return svg;
    }
  };
})());
