/* P10, Chapter 13: in each step one glucose and one marked double come into a cell. Glucose goes on after two steps, the double stays; see figure.yaml. */
chbFigure("goes-in-cannot-go-on", (function () {
  function hex(t, x, y, r, fill, line) {
    var k, a, d = "";
    for (k = 0; k < 6; k++) { a = Math.PI / 6 + k * Math.PI / 3; d += (k ? "L" : "M") + t.f2(x + r * Math.cos(a)) + " " + t.f2(y + r * Math.sin(a)); }
    return '<path d="' + d + 'Z" fill="' + fill + '" stroke="' + line + '" stroke-width="1.6"/>';
  }
  function sugar(t, x, y, mark, tail) {
    var out = "";
    if (tail) out += '<line x1="' + t.f2(x) + '" y1="' + t.f2(y - 9) + '" x2="' + t.f2(x + 9) + '" y2="' + t.f2(y - 15) + '" stroke="#6D28D9" stroke-width="1.6"/><circle cx="' + t.f2(x + 11) + '" cy="' + t.f2(y - 16) + '" r="4.4" fill="#6D28D9"/>';
    out += hex(t, x, y, 10, mark ? "#FDE68A" : "#CCE5E3", mark ? "#B45309" : "#0F6868");
    if (mark) out += '<circle cx="' + t.f2(x) + '" cy="' + t.f2(y + 9) + '" r="3.6" fill="#B45309"/>';
    return out;
  }
  return {
    view: "0 0 440 320",
    model: function (v) {
      var k = Math.round(v.k), g = Math.min(k, 2);
      return { glucose: g, used: k - g, double: k, say: k === 0 ? "none" : k < 3 ? "same" : k < 8 ? "apart" : "bright" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = "", k = Math.round(v.k), j, row, y, x, glow = k / 10;
      for (row = 0; row < 2; row++) {
        y = 86 + 132 * row;
        out += '<rect x="96" y="' + (y - 42) + '" width="246" height="92" rx="12" fill="' + (row ? "#FFFBEB" : "#F0FDFA") + '" stroke="#B45309" stroke-width="2.4"/>';
        if (row) out += '<rect x="96" y="' + (y - 42) + '" width="246" height="92" rx="12" fill="#F59E0B" fill-opacity="' + t.f2(0.5 * glow) + '"/>';
        out += '<rect x="91" y="' + (y - 16) + '" width="10" height="40" fill="#FEF7ED" stroke="#B45309" stroke-width="1.4"/>';
        out += sugar(t, 34, y + 4, row === 1, false) + '<path d="M50 ' + (y + 4) + 'H84M78 ' + y + "l6 4l-6 4" + '" fill="none" stroke="#6B7280" stroke-width="1.8"/>';
        out += '<path d="M344 ' + (y + 4) + 'H376M370 ' + y + "l6 4l-6 4" + '" fill="none" stroke="' + (row ? "#D1D5DB" : "#6B7280") + '" stroke-width="1.8"/>';
      }
      for (j = 0; j < m.glucose; j++) out += sugar(t, 140 + 44 * j, 90, false, true);
      for (j = 0; j < k; j++) out += sugar(t, 126 + 42 * (j % 5), 212 + 40 * Math.floor(j / 5), true, true);
      out += '<path d="M352 214l16 16M368 214l-16 16" stroke="#BE123C" stroke-width="3" fill="none"/>';
      out += '<text class="lab" x="400" y="94" text-anchor="middle">' + (vi ? "đi tiếp" : "goes on") + '</text><text class="lab" x="400" y="226" text-anchor="middle">' + (vi ? "ở lại" : "stays") + "</text>";
      out += '<text class="lab" x="219" y="30" text-anchor="middle">' + (vi ? "glucozơ trong tế bào" : "glucose in the cell") + '</text><text class="lab" x="219" y="162" text-anchor="middle">' + (vi ? "phân tử thay thế có đánh dấu" : "the marked double in the cell") + "</text>";
      out += '<text class="lab" x="219" y="302" text-anchor="middle">' + (vi ? "chấm tím: nhóm photphat" : "violet dot: the phosphate group") + "</text>";
      return '<rect class="bg" x="0" y="0" width="440" height="320"/>' + out;
    },
  };
})());
