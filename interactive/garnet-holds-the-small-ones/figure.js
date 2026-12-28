/* E4, chapter 5: the pattern of a melt from mantle rock with some garnet. See figure.yaml. */
chbFigure("garnet-holds-the-small-ones", (function () {
  var W = 440, H = 290, LEFT = 50, RIGHT = 425, TOP = 34, LOW = 240, START = 2.7;
  /* element, number, and the crystal over melt of olivine, orthopyroxene, diopside and garnet */
  var ROWS = [["Ce", 58, 0.0069, 0.024, 0.070, 0.028], ["Nd", 60, 0.0066, 0.033, 0.12, 0.068], ["Sm", 62, 0.0066, 0.054, 0.18, 0.29], ["Eu", 63, 0.0068, 0.054, 0.18, 0.49],
    ["Gd", 64, 0.0077, 0.091, 0.19, 0.97], ["Yb", 70, 0.014, 0.34, 0.16, 11.5], ["Lu", 71, 0.016, 0.42, 0.13, 11.9]];
  function melt(row, g, F) {
    var D = (1 - g) * (0.57 * row[2] + 0.28 * row[3] + 0.15 * row[4]) + g * row[5];
    return START / (D + F * (1 - D));
  }
  function X(z) { return LEFT + 14 + (z - 57) / 14 * (RIGHT - LEFT - 28); }
  function Y(c) { return LOW - Math.log(c) / Math.log(200) * (LOW - TOP); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var g = v.garnet / 100, F = v.share / 100, ce = melt(ROWS[0], g, F), yb = melt(ROWS[5], g, F), slope = ce / yb;
      return { ce: ce, yb: yb, slope: slope,
        say: v.garnet === 4 && v.share === 7 ? "start" : v.garnet === 0 ? "no-garnet" : slope > 6.9 ? "steeper" : slope < 6.7 ? "gentler" : "as-steep" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", F = v.share / 100, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], ink = 'style="stroke:var(--ink, #1a1a1a)"';
      function word(x, y, s, anchor) { return '<text class="lab" x="' + t.f2(x) + '" y="' + t.f2(y) + '" text-anchor="' + (anchor || "start") + '">' + s + "</text>"; }
      function trail(g, color, width, dash) {
        return '<polyline points="' + ROWS.map(function (r) { return t.f2(X(r[1])) + "," + t.f2(Y(melt(r, g, F))); }).join(" ") + '" fill="none" stroke="' + color + '" stroke-width="' + width + '"' +
          (dash ? ' stroke-dasharray="' + dash + '"' : "") + "/>";
      }
      [1, 2, 5, 10, 20, 50, 100, 200].forEach(function (c) {
        out.push('<line x1="' + LEFT + '" y1="' + t.f2(Y(c)) + '" x2="' + RIGHT + '" y2="' + t.f2(Y(c)) + '" stroke="#9CA3AF" stroke-width="0.5"/>', word(LEFT - 7, Y(c) + 4, c, "end"));
      });
      out.push('<line x1="' + LEFT + '" y1="' + LOW + '" x2="' + RIGHT + '" y2="' + LOW + '" ' + ink + ' stroke-width="1.1"/>');
      ROWS.forEach(function (r) { out.push(word(X(r[1]), LOW + 18, r[0], "middle")); });
      out.push(word(6, 15, vi ? "so với chondrite, mô hình" : "over the chondrite, model"));
      out.push('<line x1="' + LEFT + '" y1="' + t.f2(Y(START)) + '" x2="' + RIGHT + '" y2="' + t.f2(Y(START)) + '" stroke="#5B8C2A" stroke-width="1.4" stroke-dasharray="2 3"/>');
      out.push(trail(0, "#9CA3AF", 1.8, "5 4"), trail(v.garnet / 100, "#B3261E", 2.8));
      ROWS.forEach(function (r) { out.push('<rect x="' + t.f2(X(r[1]) - 3.5) + '" y="' + t.f2(Y(melt(r, v.garnet / 100, F)) - 3.5) + '" width="7" height="7" fill="#B3261E"/>'); });
      out.push(word(LEFT, LOW + 38, vi ? "nét đứt xám: không có garnet; chấm xanh: đá lúc đầu" : "grey dashes: no garnet; green dots: the rock before"));
      return out.join("");
    }
  };
})());
