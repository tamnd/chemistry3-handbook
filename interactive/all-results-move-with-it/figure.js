/* P9, chapter 5: ten results that hang on one reference; see figure.yaml. */
chbFigure("all-results-move-with-it", (function () {
  var W = 460, H = 260, REF = "#A16207", GRAY = "#6B7280", WRONG = "#BE123C", X0 = 40, STEP = 41, Y0 = 222, K = 180;
  var OLD = [0.05, 0.12, 0.2, 0.28, 0.36, 0.45, 0.56, 0.66, 0.78, 0.9];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor, extra) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>"; }
  function line(x0, y0, x1, y1, hex, wide, dash) { return '<line x1="' + x0.toFixed(1) + '" y1="' + y0.toFixed(1) + '" x2="' + x1.toFixed(1) + '" y2="' + y1.toFixed(1) + '" stroke-width="' + wide + '" ' + ink("stroke", hex) + (dash ? ' stroke-dasharray="6 5"' : "") + "/>"; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var f = v.r / 1.25;
      return { factor: f, last: 0.9 * f, ratio: (0.45 * f) / (0.2 * f), say: f < 1.0001 ? "old" : 0.9 * f < 1 ? "moved" : "above" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, x, h;
      [0, 0.25, 0.5, 0.75, 1].forEach(function (y) {
        out += line(X0, Y0 - K * y, W - 6, Y0 - K * y, y === 1 ? WRONG : GRAY, y === 1 ? 1.6 : 0.4, y === 1) + text(X0 - 5, Y0 - K * y + 4, vi ? String(y).replace(".", ",") : String(y), "end");
      });
      for (k = 0; k < 10; k++) {
        x = X0 + 8 + STEP * k; h = K * OLD[k] * m.factor;
        out += '<rect x="' + x.toFixed(1) + '" y="' + (Y0 - h).toFixed(1) + '" width="24" height="' + h.toFixed(1) + '" fill-opacity="0.45" ' + ink("fill", REF) + "/>";
        out += '<circle cx="' + (x + 12).toFixed(1) + '" cy="' + (Y0 - K * OLD[k]).toFixed(1) + '" r="4.5" fill="var(--paper, #fff)" stroke-width="1.8" ' + ink("stroke", GRAY) + "/>";
        out += text(x + 12, Y0 + 17, "ABCDEFGHIJ".charAt(k));
      }
      out += text(X0 + 4, 16, vi ? "vòng tròn: kết quả đã in, chất chuẩn 1,25" : "rings: as printed, reference 1.25", "start");
      out += text(W / 2, H - 5, vi ? "mười phản ứng tự đặt" : "ten invented reactions");
      return out;
    },
  };
})());
