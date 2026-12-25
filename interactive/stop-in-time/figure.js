/* A3, chapter 2: the noise of a mean falls, the drift grows, and between them lies a best number; see figure.yaml. */
chbFigure("stop-in-time", (function () {
  var W = 460, H = 270, X0 = 46, X1 = 440, Y0 = 222, Y1 = 34, MOST = 100, BLUE = "#1D4ED8", ORANGE = "#C2410C", GREY = "#6B7280";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) {
    return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function error(v, n) { return Math.sqrt(v.noise * v.noise / n + Math.pow(n * v.drift / 2, 2)); }
  function best(v) { var n, b = 1; for (n = 2; n <= MOST; n += 1) if (error(v, n) < error(v, b)) b = n; return b; }
  function px(n) { return X0 + (X1 - X0) * n / MOST; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var b = best(v);
      return { best: b, lowest: error(v, b), yours: error(v, v.n), say: 2 * v.n < b ? "few" : v.n > 2 * b ? "many" : "near" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', most = Math.max(v.noise, error(v, MOST)), top = most <= 0.51 ? 0.5 : most <= 1.02 ? 1 : most <= 2.04 ? 2 : 3;
      var k, n, noise = "", drift = "", all = "";
      function py(e) { return Y0 - (Y0 - Y1) * e / top; }
      for (k = 0; k <= 4; k += 1) out += line(k ? "grid" : "axis", X0, py(top * k / 4), X1, py(top * k / 4)) + text("num", X0 - 6, py(top * k / 4) + 4, t.num(top * k / 4, top === 0.5 ? 3 : 2), "end");
      for (k = 0; k <= MOST; k += 20) out += line("tick", px(k), Y0, px(k), Y0 + 4) + text("num", px(k), Y0 + 17, t.num(k, 0));
      for (k = 0; k <= 198; k += 1) {
        n = 1 + k / 2;
        noise += (k ? "L" : "M") + t.f2(px(n)) + " " + t.f2(py(v.noise / Math.sqrt(n)));
        drift += (k ? "L" : "M") + t.f2(px(n)) + " " + t.f2(py(n * v.drift / 2));
        all += (k ? "L" : "M") + t.f2(px(n)) + " " + t.f2(py(error(v, n)));
      }
      out += '<path fill="none" stroke-width="1.6" ' + ink("stroke", BLUE) + ' d="' + noise + '"/><path fill="none" stroke-width="1.6" stroke-dasharray="6 4" ' + ink("stroke", ORANGE) + ' d="' + drift + '"/>';
      out += '<path class="ink" fill="none" stroke="currentColor" stroke-width="2.4" d="' + all + '"/>';
      out += line("", px(m.best), Y0, px(m.best), py(m.lowest), ' stroke-width="1.4" stroke-dasharray="3 3" ' + ink("stroke", GREY)) + '<circle r="4.5" fill="none" stroke-width="2" ' + ink("stroke", GREY) + ' cx="' + t.f2(px(m.best)) + '" cy="' + t.f2(py(m.lowest)) + '"/>';
      out += '<circle r="5" ' + ink("fill", ORANGE) + ' cx="' + t.f2(px(v.n)) + '" cy="' + t.f2(py(m.yours)) + '"/>';
      out += text("num", X0, 18, vi ? "sai số của trung bình" : "error of the mean", "start") + text("num", X1, 18, vi ? "xanh: nhiễu; cam, nét đứt: trôi" : "blue: noise; orange, broken: drift", "end");
      return out + text("num", X0, 262, vi ? "chấm cam: số lần đo của bạn; vòng xám: tốt nhất" : "orange dot: your number; grey ring: the best", "start") + text("num", X1, 262, vi ? "số lần đo" : "readings", "end");
    },
  };
})());
