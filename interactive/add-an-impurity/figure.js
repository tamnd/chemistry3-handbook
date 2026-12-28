/* A3, chapter 14: the hill of melting of benzoic acid with a share of strangers. See figure.yaml. */
chbFigure("add-an-impurity", (function () {

  var W = 460, H = 320, X0 = 48, X1 = 440, TOP = 52, FLOOR = 262, A = 386, B = 396.5;
  var PURE = 395.52, K = 8.314462618 * 395.52 * 395.52 / 18000;       // K, the melting point, and K for a share of 1

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function X(t) { return X0 + (X1 - X0) * (t - A) / (B - A); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var d = K * v.share / 100;
      return { end: PURE - d, half: PURE - 2 * d, before: Math.min(100, 100 * d / (PURE - 390)), say: v.share < 0.45 ? "sharp" : v.share < 1.55 ? "leans" : "early" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], d = PURE - m.end, top = 1 / d, path = "", k, u, h;
      function Y(s) { return FLOOR - (FLOOR - TOP) * s / top; }
      for (k = 0; k <= 160; k++) {
        u = PURE - (PURE - A) * Math.pow(d / (PURE - A), k / 160); h = d / (PURE - u) / (PURE - u);
        path += (k ? "L" : "M") + X(u).toFixed(1) + " " + Y(h).toFixed(1);
      }
      path += "L" + X(m.end).toFixed(1) + " " + FLOOR;
      out.push('<path stroke="none" fill="#1D4ED8" fill-opacity="0.15" d="' + path + "L" + X0 + " " + FLOOR + 'Z"/>');
      out.push('<path fill="none" stroke-width="1" ' + ink("stroke", "#334155") + ' d="M' + X0 + " " + (TOP - 6) + "V" + FLOOR + "H" + X1 + '"/>');
      for (k = 386; k <= 396; k += 2) out.push(text("num", X(k), FLOOR + 16, String(k)));
      out.push(text("num", X0 - 6, FLOOR + 4, "0", "end"), text("num", X0 - 6, Y(top) + 4, t.num(top, 1), "end"));
      out.push('<path fill="none" stroke-width="2.4" stroke-linejoin="round" ' + ink("stroke", "#1D4ED8") + ' d="' + path + '"/>');
      out.push('<path fill="none" stroke-width="1.4" stroke-dasharray="2 4" ' + ink("stroke", "#334155") + ' d="M' + X(PURE).toFixed(1) + " " + (TOP - 6) + "V" + FLOOR + '"/>');
      out.push(text("lab", X1, TOP - 12, vi ? "nguyên chất" : "pure", "end"));
      out.push('<circle fill="none" stroke-width="2" ' + ink("stroke", "#C2410C") + ' cx="' + X(m.half).toFixed(1) + '" cy="' + Y(top / 4).toFixed(1) + '" r="6"/>');
      out.push(text("lab", X(m.half) - 12, Y(top / 4) - 8, vi ? "chảy một nửa" : "half melted", "end"));
      out.push(text("lab", 8, 18, vi ? "phần chảy ra khi tăng thêm 1 K" : "share that melts for one kelvin more", "start"));
      out.push(text("lab", (X0 + X1) / 2, FLOOR + 38, vi ? "nhiệt độ, K" : "temperature, K"), text("lab", X1, FLOOR + 38, vi ? "mô hình" : "model", "end"));
      return out.join("");
    },
  };
})());
