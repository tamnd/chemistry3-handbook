/* P8, chapter 9: a walk on the map of sodium dodecyl sulfate and water; see figure.yaml. */
chbFigure("pck-map-of-soap-and-water", (function () {
  var W = 470, H = 300, X0 = 40, X1 = 326, Y0 = 254, Y1 = 34, HEAD = "#BE123C", OIL = "#F2C94C";
  /* One row for each 2 °C from 0 to 100: the last percent of a land and its letter. */
  var ROWS = ["89m100c", "89m100c", "89m100c", "0l89m100c",
    "0l89m100c", "0l89m100c", "1l89m100c", "2l89m100c",
    "3l89m100c", "9l89m100c", "26l89m100c", "31l89m100c",
    "36l89m100c", "39l41b42r89m100c", "39l41b42r89m100c", "39l41b50r89m100c",
    "39l41b51r89m100c", "39l41b53r89m100c", "39l41b55r89m100c", "39l41b57r89m100c",
    "39l41b60r61b62r89m100c", "39l41b60r61b62r66b89m100c", "39l41b60r61b62r66b89m100c", "39l41b60r61b62r66b89m100c",
    "39l41b60r61b62r68b89m100c", "39l41b60r61b62r72b89m100c", "39l41b62r72b89m100c", "39l41b62r71b74s89m100c",
    "39l41b62r71b79s92m100c", "39l41b62r71b81s92m100c", "39l41b62r71b82s92m100c", "39l41b62r71b83s92m100c",
    "39l41b62r71b84s92m100c", "39l41b62r71b85s92m100c", "39l41b63r71b86s92m100c", "39l41b63r71b87s92m100c",
    "39l41b63r71b88s92m100c", "39l41b63r71b89s94m100c", "39l41b63r71b89s94m100c", "39l41b63r71b90s94m100c",
    "39l41b63r71b91s94m100c", "39l41b63r71b92s94m100c", "39l41b63r71b93s94m100c", "39l41b63r71b94s100c",
    "39l41b63r71b94s99m100c", "39l41b63r71b95s99m100c", "39l41b63r71b96s99m100c", "39l41b63r71b97s99m100c",
    "39l41b63r71b97s99m100c", "39l41b63r71b98s99m100c", "39l41b63r71b99s100c"];
  var NAME = { l: "liquid", b: "between", r: "rods", s: "sheets", m: "mixed", c: "crystals" };
  var INK = { l: "#93C5FD", b: "#F0A58F", r: "#86CFA2", s: "#F2C94C", m: "#ADB5BD", c: "#5C6670" };
  function text(x, y, s, side, colour) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '" style="font-size:12px' + (colour ? ";fill:" + colour : "") + '">' + s + "</text>"; }
  function line(x1, y1, x2, y2, look) { return '<line class="axis" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" style="' + (look || "") + '"/>'; }
  function X(w) { return X0 + (X1 - X0) * w / 100; }
  function Y(q) { return Y0 - (Y0 - Y1) * q / 100; }
  function parts(row) {
    var out = [], from = 0;
    row.replace(/(\d+)([a-z])/g, function (all, to, k) { out.push([from, +to, k]); from = +to + 1; return all; });
    return out;
  }
  var MAP = ROWS.map(parts);
  function state(v) { return NAME[MAP[Math.round(v.warm / 2)].filter(function (p) { return v.share >= p[0] && v.share <= p[1]; })[0][2]]; }
  function bead(x, y, r) { return '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r + '" fill="' + OIL + '" fill-opacity="0.7" stroke="' + HEAD + '" stroke-width="3"/>'; }
  function block(x, y) { return '<rect x="' + x + '" y="' + y + '" width="15" height="15" fill="#5C6670" fill-opacity="0.55" stroke="currentColor"/>'; }
  /* A picture of the state in the square from x, y with the side 116. */
  function icon(what, x, y) {
    var out = '<rect x="' + x + '" y="' + y + '" width="116" height="116" fill="#93C5FD" fill-opacity="' + (what === "crystals" ? 0 : 0.25) + '" stroke="currentColor" stroke-width="0.8"/>', i, j;
    if (what === "liquid") [[24, 28], [88, 22], [60, 60], [22, 90], [92, 88]].forEach(function (p) { out += bead(x + p[0], y + p[1], 10); });
    if (what === "rods" || what === "between") {
      for (j = 0; j < (what === "rods" ? 4 : 2); j++) for (i = 0; i < 4 - j % 2; i++) out += bead(x + 19 + 26 * (i + 0.5 * (j % 2)), y + 24 + 22.5 * j, 9);
    }
    if (what === "sheets" || what === "between") {
      for (j = what === "sheets" ? 0 : 2; j < 4; j++) {
        out += '<rect x="' + x + '" y="' + (y + 12 + 26 * j) + '" width="116" height="14" fill="' + OIL + '" fill-opacity="0.7"/>';
        for (i = 0; i < 2; i++) out += '<rect x="' + x + '" y="' + (y + 10 + 26 * j + 14 * i) + '" width="116" height="4" fill="' + HEAD + '"/>';
      }
    }
    if (what === "crystals") for (j = 0; j < 5; j++) for (i = 0; i < 5; i++) out += block(x + 8 + 21 * i, y + 8 + 21 * j);
    if (what === "mixed") {
      for (j = 0; j < 3; j++) for (i = 0; i < 2; i++) out += block(x + 66 + 21 * i, y + 48 + 21 * j);
      [[24, 28], [84, 24], [30, 82]].forEach(function (p) { out += bead(x + p[0], y + p[1], 10); });
    }
    return out;
  }
  var ground = "";
  MAP.forEach(function (row, i) {
    var top = Y(Math.min(100, 2 * i + 1)), low = Y(Math.max(0, 2 * i - 1));
    row.forEach(function (p) {
      var a = X(Math.max(0, p[0] - 0.5)), b = X(Math.min(100, p[1] + 0.5));
      ground += '<rect x="' + a.toFixed(1) + '" y="' + top.toFixed(1) + '" width="' + (b - a).toFixed(1) + '" height="' + (low - top + 0.3).toFixed(1) + '" fill="' + INK[p[2]] + '" fill-opacity="0.55"/>';
      if (p[0]) ground += line(a, top, a, low, "stroke-width:1");
    });
  });
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { water: (100 - v.share) / v.share * 288.38 / 18.015, say: state(v) }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + ground, x = X(v.share), y = Y(v.warm);
      out += text(8, 18, vi ? "nhiệt độ, °C" : "temperature, °C", "start") + text(W - 6, 18, vi ? "trạng thái ở đó" : "the state there", "end");
      [0, 20, 40, 60, 80, 100].forEach(function (q) { out += line(X0 - 4, Y(q), X0, Y(q)) + text(X0 - 7, Y(q) + 4, String(q), "end") + line(X(q), Y0, X(q), Y0 + 4) + text(X(q), Y0 + 17, String(q)); });
      out += line(X0, Y0, X1, Y0) + line(X0, Y1, X0, Y0);
      out += text(X(18), Y(60), vi ? "chất lỏng" : "liquid") + text(X(52), Y(64), vi ? "que" : "rods") + text(X(80), Y(88), vi ? "tấm" : "sheets") + text(X(60), Y(14), vi ? "có tinh thể rắn" : "with solid crystals");
      out += line(X0, y, X1, y, "stroke-dasharray:3 3;stroke-opacity:0.6") + line(x, Y0, x, Y1, "stroke-dasharray:3 3;stroke-opacity:0.6");
      out += '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="6" fill="#FFFFFF" stroke="' + HEAD + '" stroke-width="3"/>';
      out += icon(m.say, 346, 34) + text(404, 172, t.num(v.share, 0) + " %, " + t.num(v.warm, 0) + " °C");
      out += text(404, 200, vi ? "vẽ, không theo" : "a drawing, not") + text(404, 216, vi ? "tỉ lệ" : "to scale");
      return out + text((X0 + X1) / 2, Y0 + 36, vi ? "xà phòng, % khối lượng" : "soap, % by mass");
    },
  };
})());
