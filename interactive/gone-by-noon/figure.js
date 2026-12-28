/* P10, Chapter 13: what is left of four nuclides at the hour that you choose; see figure.yaml. */
chbFigure("gone-by-noon", (function () {
  var X0 = 50, X1 = 300, Y0 = 262, Y1 = 40;
  var N = [["c", 20.364, "#6B7280", "carbon-11", "cacbon-11"], ["g", 67.71, "#1D4ED8", "gallium-68", "gali-68"], ["f", 109.77, "#0F6868", "fluorine-18", "flo-18"], ["t", 360.432, "#6D28D9", "technetium-99m", "tecneti-99m"]];
  function px(h) { return X0 + (X1 - X0) * (h - 6) / 12; }
  function py(p) { return Y0 - (Y0 - Y1) * p / 100; }
  function left(h, k) { return 100 * Math.pow(2, -60 * (h - 6) / N[k][1]); }
  return {
    view: "0 0 440 320",
    model: function (v) {
      var f = left(v.hour, 2);
      return { c: left(v.hour, 0), g: left(v.hour, 1), f: f, t: left(v.hour, 3), parts: 100 / f, say: v.hour === 6 ? "start" : f > 50 ? "early" : f > 10 ? "morning" : "late" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = "", k, h, d, x = px(v.hour), y;
      for (k = 0; k <= 4; k++) {
        y = t.f2(py(25 * k));
        out += '<line x1="' + X0 + '" y1="' + y + '" x2="' + X1 + '" y2="' + y + '" stroke="#E5E7EB" stroke-width="1"/><text class="lab" x="' + (X0 - 6) + '" y="' + t.f2(py(25 * k) + 4) + '" text-anchor="end">' + 25 * k + "</text>";
      }
      for (h = 6; h <= 18; h += 3) out += '<line x1="' + t.f2(px(h)) + '" y1="' + Y0 + '" x2="' + t.f2(px(h)) + '" y2="' + (Y0 + 5) + '" stroke="#374151" stroke-width="1.2"/><text class="lab" x="' + t.f2(px(h)) + '" y="' + (Y0 + 20) + '" text-anchor="middle">' + h + "</text>";
      out += '<path d="M' + X0 + " " + Y1 + "V" + Y0 + "H" + X1 + '" fill="none" stroke="#374151" stroke-width="1.6"/>';
      for (k = 0; k < 4; k++) {
        d = "";
        for (h = 0; h <= 96; h++) d += (h ? "L" : "M") + t.f2(px(6 + h / 8)) + " " + t.f2(py(left(6 + h / 8, k)));
        out += '<path d="' + d + '" fill="none" stroke="' + N[k][2] + '" stroke-width="' + (k === 2 ? 3 : 1.6) + '"/>';
      }
      out += '<line x1="' + t.f2(x) + '" y1="' + Y1 + '" x2="' + t.f2(x) + '" y2="' + Y0 + '" stroke="#B45309" stroke-width="1.6" stroke-dasharray="4 3"/>';
      for (k = 0; k < 4; k++) {
        y = left(v.hour, k);
        out += '<circle cx="' + t.f2(x) + '" cy="' + t.f2(py(y)) + '" r="' + (k === 2 ? 5.5 : 4) + '" fill="' + N[k][2] + '" stroke="#ffffff" stroke-width="1.2"/>';
        out += '<circle cx="322" cy="' + (76 + 34 * (3 - k)) + '" r="5" fill="' + N[k][2] + '"/><text class="lab" x="334" y="' + (80 + 34 * (3 - k)) + '" text-anchor="start">' + N[k][vi ? 4 : 3] + "</text>";
      }
      out += '<text class="lab" x="' + X0 + '" y="22" text-anchor="start">' + (vi ? "còn lại của phần lúc sáu giờ, %" : "left of the portion of six o'clock, %") + '</text><text class="lab" x="' + (X0 + X1) / 2 + '" y="306" text-anchor="middle">' + (vi ? "giờ trong ngày" : "hour of the day") + "</text>";
      return '<rect class="bg" x="0" y="0" width="440" height="320"/>' + out;
    },
  };
})());
