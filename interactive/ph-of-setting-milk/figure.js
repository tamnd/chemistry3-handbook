/* E3, chapter 12: the pH of milk that sets, and how much of the acid is not split; see figure.yaml. */
chbFigure("ph-of-setting-milk", (function () {
  var W = 460, H = 268, X0 = 40, X1 = 320, Y0 = 222, Y1 = 34, ACID = "#7C3AED", WATER = "#0369A1", GREY = "#6B7280", RED = "#BE123C";
  function ph(x) { return 4.2 + 2.2 * (1 - Math.exp(-Math.exp(-(x - 2.72) / 1.37))); }
  function whole(x) { return 100 / (1 + Math.pow(10, ph(x) - 3.86)); }
  function u(x) { return X0 + x / 10 * (X1 - X0); }
  function w(y) { return Y0 - (y - 3.8) / 3.2 * (Y0 - Y1); }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function line(x1, y1, x2, y2) { return '<line class="axis" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = v.time, y = ph(x);
      return { ph: y, whole: whole(x), say: x < 1.5 ? "early" : y > 5.2 ? "falling" : y >= 4.6 ? "setting" : "set" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, d = "", a = m.whole / 100 * 2 * Math.PI, R = 46, CX = 392, CY = 118;
      out += '<rect x="' + X0 + '" y="' + w(5.2).toFixed(1) + '" width="' + (X1 - X0) + '" height="' + (w(4.6) - w(5.2)).toFixed(1) + '" fill-opacity="0.18" ' + ink("fill", GREY) + "/>";
      out += line(X0, Y0, X1, Y0) + line(X0, Y0, X0, Y1 - 6);
      for (k = 0; k <= 10; k += 2) out += line(u(k), Y0, u(k), Y0 + 5) + text(u(k), Y0 + 19, t.num(k, 0));
      for (k = 4; k <= 7; k += 1) out += line(X0 - 5, w(k), X0, w(k)) + text(X0 - 9, w(k) + 4, t.num(k, 0), "end");
      out += text(X0, 18, "pH") + text((X0 + X1) / 2, 260, vi ? "giờ" : "hours") + text(X1 - 5, w(4.9) + 4, vi ? "sữa đông" : "the milk sets", "end");
      for (k = 0; k <= 100; k++) d += (k ? "L" : "M") + u(k / 10).toFixed(1) + " " + w(ph(k / 10)).toFixed(1);
      out += '<path d="' + d + '" fill="none" stroke-width="3" ' + ink("stroke", ACID) + "/>";
      [[0, 6.38], [2.717, 5.6], [4.667, 4.67]].forEach(function (q) { out += '<circle cx="' + u(q[0]).toFixed(1) + '" cy="' + w(q[1]).toFixed(1) + '" r="4" ' + ink("fill", "#1F2328") + "/>"; });
      out += '<circle cx="' + u(v.time).toFixed(1) + '" cy="' + w(m.ph).toFixed(1) + '" r="8" fill="none" stroke-width="2.5" ' + ink("stroke", RED) + "/>";
      out += '<circle cx="' + CX + '" cy="' + CY + '" r="' + R + '" fill-opacity="0.2" stroke-width="1.2" fill="' + WATER + '" ' + ink("stroke", GREY) + "/>";
      out += '<path d="M' + CX + " " + CY + "L" + CX + " " + (CY - R) + "A" + R + " " + R + " 0 " + (a > Math.PI ? 1 : 0) + " 1 " + (CX + R * Math.sin(a)).toFixed(2) + " " + (CY - R * Math.cos(a)).toFixed(2) + 'Z" ' + ink("fill", ACID) + "/>";
      out += text(CX, CY - R - 12, vi ? "lactic acid" : "lactic acid") + text(CX, CY + R + 20, (vi ? "chưa phân li: " : "not split: ") + t.num(m.whole, 0) + " %") + text(CX, CY + R + 38, (vi ? "đã phân li: " : "split: ") + t.num(100 - Math.round(m.whole), 0) + " %");
      return out;
    },
  };
})());
