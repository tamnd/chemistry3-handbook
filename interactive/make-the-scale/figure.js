/* A3, chapter 11: two readings in two buffers make one line, and the line gives the pH of a cup. See figure.yaml. */
chbFigure("make-the-scale", (function () {

  var W = 460, H = 320, X0 = 62, X1 = 440, TOP = 34, FLOOR = 262, INK = "#334155";
  var PURE = 1000 * 8.314462618 * 298.15 * Math.LN10 / 96485.33212, CUP = -88;       // mV for one unit of pH at 25 degrees; mV in the cup

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function X(p) { return X0 + (X1 - X0) * (p - 2) / 10; }
  function Y(e) { return FLOOR - (FLOOR - TOP) * (e + 240) / 570; }
  function minus(v) { return String(v).replace("-", "\u2212"); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var slope = (v.four - v.seven) / 3, share = 100 * slope / PURE;
      return { slope: slope, share: share, cup: 7 + (v.seven - CUP) / slope, say: share > 102 ? "steep" : share < 85 ? "flat" : share < 95 ? "tired" : "good" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      function line(p) { return v.seven - m.slope * (p - 7); }
      var low = Math.max(2, 7 - (330 - v.seven) / m.slope), high = Math.min(12, 7 + (v.seven + 240) / m.slope);
      out.push('<path fill="none" stroke-width="1" ' + ink("stroke", INK) + ' d="M' + X0 + " " + TOP + "V" + FLOOR + "H" + X1 + '"/>');
      for (k = 2; k <= 12; k += 2) out.push(text("num", X(k), FLOOR + 16, String(k)));
      for (k = -200; k <= 300; k += 100) out.push(text("num", X0 - 8, Y(k) + 4, minus(k), "end"));
      out.push(text("lab", (X0 + X1) / 2, FLOOR + 36, "pH"), text("lab", X0 - 40, 20, vi ? "điện áp, mV" : "voltage, mV", "start"), text("lab", X1, FLOOR + 36, vi ? "mô hình" : "model", "end"));
      out.push('<path stroke-width="2.4" ' + ink("stroke", "#1D4ED8") + ' d="M' + X(low).toFixed(1) + " " + Y(line(low)).toFixed(1) + "L" + X(high).toFixed(1) + " " + Y(line(high)).toFixed(1) + '"/>');
      [[4, v.four], [7, v.seven]].forEach(function (b) {
        out.push('<circle ' + ink("fill", "#1D4ED8") + ' cx="' + X(b[0]).toFixed(1) + '" cy="' + Y(b[1]).toFixed(1) + '" r="6"/>');
        out.push(text("lab", X(b[0]) + 12, Y(b[1]) - 8, (vi ? "đệm " : "buffer ") + b[0], "start"));
      });
      out.push('<path fill="none" stroke-width="1.8" stroke-dasharray="6 4" ' + ink("stroke", "#C2410C") + ' d="M' + X0 + " " + Y(CUP).toFixed(1) + "H" + X(m.cup).toFixed(1) + "V" + FLOOR + '"/>');
      out.push('<circle fill="none" stroke-width="2" ' + ink("stroke", "#C2410C") + ' cx="' + X(m.cup).toFixed(1) + '" cy="' + Y(CUP).toFixed(1) + '" r="6"/>');
      out.push(text("lab", X0 + 8, Y(CUP) + 18, vi ? "cái cốc" : "the cup", "start"));
      return out.join("");
    },
  };
})());
