/* M3, Chapter 7: electrons, ions and a molecule lean in a field; see figure.yaml. */
chbFigure("lean-but-stay", (function () {
  var EPS = 8.854, RED = "#B91C1C", BLUE = "#1D4ED8";                                                        // EPS in uC/m2 for each MV/m
  return {
    view: "0 0 440 270",
    model: function (v) {
      return { air: EPS * v.field, lean: 1.25 * EPS * v.field, all: 2.25 * EPS * v.field, say: v.field === 0 ? "none" : v.field > 0 ? "right" : "left" };
    },
    draw: function (v, m, t) {
      var s = v.field / 10, Y = 150, vi = t.lang === "vi", out = "", a, e, i, x, y;
      function ball(x, y, r, col, fill, sign) {
        var q = '<circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="' + r + '" fill="' + fill + '" stroke="' + col + '" stroke-width="1.6"/>', h = 0.5 * r;
        if (sign) q += '<line x1="' + t.f2(x - h) + '" x2="' + t.f2(x + h) + '" y1="' + t.f2(y) + '" y2="' + t.f2(y) + '" stroke="' + col + '" stroke-width="2"/>';
        if (sign > 0) q += '<line x1="' + t.f2(x) + '" x2="' + t.f2(x) + '" y1="' + t.f2(y - h) + '" y2="' + t.f2(y + h) + '" stroke="' + col + '" stroke-width="2"/>';
        return q;
      }
      function rest(x, r) { return '<circle cx="' + x + '" cy="' + Y + '" r="' + r + '" fill="none" stroke="#94A3B8" stroke-width="1.3" stroke-dasharray="4 3"/>'; }
      function lab(x, y, w) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="middle">' + w + "</text>"; }
      out += lab(75, 62, vi ? "electron" : "electrons") + lab(222, 62, vi ? "ion" : "ions") + lab(366, 62, vi ? "phân tử nước" : "a water molecule");
      out += ball(75 - 14 * s, Y, 48, BLUE, "#D2DCF6", 0) + rest(75, 48) + ball(75, Y, 10, RED, "#F0C4C4", 1);
      out += rest(188, 23) + rest(262, 31) + ball(188 + 8 * s, Y, 23, RED, "#F0C4C4", 1) + ball(262 - 8 * s, Y, 31, BLUE, "#C3CFF3", -1);
      a = (90 - 90 * s) * Math.PI / 180;                                                                     // where the hydrogen side points
      for (i = -1; i < 2; i += 2) {
        e = a + i * 52.25 * Math.PI / 180; x = 366 + 34 * Math.cos(e); y = Y - 34 * Math.sin(e);
        out += ball(x, y, 14, "#374151", "#F3D3D3", 0) + '<text class="lab" x="' + t.f2(x) + '" y="' + t.f2(y + 5) + '" text-anchor="middle">H</text>';
      }
      out += ball(366, Y, 24, "#374151", "#C0CDF2", 0) + lab(366, Y + 5, "O");
      if (s !== 0) {
        x = 220 + 90 * s; e = s > 0 ? 1 : -1;
        out += '<line x1="' + t.f2(220 - 90 * s) + '" x2="' + t.f2(x) + '" y1="28" y2="28" stroke="#374151" stroke-width="3"/><polygon points="' + t.f2(x) + ",21 " + t.f2(x) + ",35 " + t.f2(x + 13 * e) + ',28" fill="#374151"/>';
      } else out += lab(220, 33, vi ? "không có điện trường" : "no field");
      out += '<text class="lab" x="430" y="258" text-anchor="end">' + (vi ? "độ dịch vẽ quá lớn" : "shifts drawn far too large") + "</text>";
      return '<rect class="bg" x="0" y="0" width="440" height="270"/>' + out;
    },
  };
})());
