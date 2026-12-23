/* I1, chapter 1: choose a square and read the five things that its place tells; see figure.yaml.
   The still picture is figs/I1/i1-01-five-things-a-place-tells.py. */
chbFigure("place-reader", (function () {
  var W = 440, H = 258, METAL = "#3F6FA0", HALF = "#D9A514", OTHER = "#D97B3A";
  var ROWS = ["Li Be B C N O F Ne", "Na Mg Al Si P S Cl Ar", "K Ca Ga Ge As Se Br Kr", "Rb Sr In Sn Sb Te I Xe", "Cs Ba Tl Pb Bi Po At Rn"]
    .map(function (r) { return r.split(" "); });
  function has(list, s) { return (" " + list + " ").indexOf(" " + s + " ") >= 0; }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 74%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  // the map of rows 2 to 6; paint gives the colour of a square, and the chosen square has a thick border
  function map(x0, y0, w, h, v, paint) {
    var out = [], chosen = "";
    ROWS.forEach(function (r, j) { r.forEach(function (s, i) {
      var x = x0 + w * i + (i > 1 ? 8 : 0), y = y0 + h * j, here = i + 1 === v.col && j + 2 === v.row, hex = paint(s);
      out.push('<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" fill="' + (hex || "none") + '" fill-opacity="' + (here ? 0.75 : 0.28) + '" ' + ink("stroke", "#6B7280") + ' stroke-width="0.7"/>');
      if (here) chosen = '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" fill="none" stroke-width="2.6" ' + ink("stroke", "#0F6868") + "/>";
      out.push(text("num", x + w / 2, y + h / 2 + 4, s));
    }); });
    return out.join("") + chosen;
  }
  var METALS = "Li Be Na Mg Al K Ca Ga Rb Sr In Sn Cs Ba Tl Pb Bi Po", HALVES = "B Si Ge As Sb Te";
  var BASE = "Li Na K Rb Cs Mg Ca Sr Ba", BOTH = "Be Al Ga In Tl Ge Sn Pb Sb Bi Te", ACID = "B C N Si P S Cl As Se";
  var PRICE = [[520.2214120854445, 899.5037092697919, 800.6371191530702, 1086.4526274468503, 1402.3303601252555, 1313.9425595034265, 1681.0465741669784, 2080.6619004003564],
    [495.8455472758399, 737.7496199279003, 577.5389099586002, 786.5175521359616, 1011.8113815481544, 999.5896520682463, 1251.1863768152718, 1520.5713882538041],
    [418.810381610288, 589.8297828536973, 578.8446459581802, 762.1796095353523, 944.451497723226, 940.9604654364601, 1139.859381452577, 1350.7565862164786],
    [403.03159203628456, 549.4711772926275, 558.2984611274883, 708.5803672920462, 830.5832716831547, 869.3143172174329, 1008.3909765245003, 1170.3519979581897],
    [375.7047873550537, 502.8491898290469, 589.3601288248781, 715.6008233792284, 702.9454309255739, 812.2202797594084, 899.0030468814211, 1037.07259229182]];
  var WORDS = {
    en: { and: " and ", atom: "Atom, by the rule: ", large: "larger than ", small: "smaller than ", first: "First electron, by the rule: ", dear: "dearer than ", cheap: "cheaper than ",
      metal: "Element: a metal.", half: "Element: a half-metal.", other: "Element: a non-metal.", unknown: "Element: nobody knows.",
      base: " Highest oxide: a base.", both: " Highest oxide: base and acid.", acid: " Highest oxide: gives an acid.", none: " Highest oxide: not on our map." },
    vi: { and: " và ", atom: "Nguyên tử, theo quy tắc: ", large: "lớn hơn ", small: "nhỏ hơn ", first: "Electron thứ nhất, theo quy tắc: ", dear: "đắt hơn ", cheap: "rẻ hơn ",
      metal: "Nguyên tố: kim loại.", half: "Nguyên tố: á kim.", other: "Nguyên tố: phi kim.", unknown: "Nguyên tố: chưa ai biết.",
      base: " Oxide cao nhất: base.", both: " Oxide cao nhất: vừa base vừa acid.", acid: " Oxide cao nhất: cho acid.", none: " Oxide cao nhất: không có trên bản đồ." },
  };
  function sort(s) { return s === "At" ? "unknown" : has(METALS, s) ? "metal" : has(HALVES, s) ? "half" : "other"; }
  function hue(s) { return { metal: METAL, half: HALF, other: OTHER, unknown: "" }[sort(s)]; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = ROWS[v.row - 2][v.col - 1], n = v.col, k = s === "O" || s === "F" ? "hole" : v.col === 8 ? "noble" : sort(s);
      return { n: n, high: n, low: v.col > 3 && v.col < 8 && !has(METALS, s) ? n - 8 : 0, price: PRICE[v.row - 2][v.col - 1], say: k };
    },
    draw: function (v, m, t) {
      var w = WORDS[t.lang === "vi" ? "vi" : "en"], s = ROWS[v.row - 2][v.col - 1], out = [], i, a, cx = 346, cy = 96;
      // the neighbours that are smaller by the rule stand above and to the right, the larger ones below and to the left
      var up = [v.row > 2 && ROWS[v.row - 3][v.col - 1], v.col < 8 && ROWS[v.row - 2][v.col]].filter(Boolean).join(w.and);
      var down = [v.col > 1 && ROWS[v.row - 2][v.col - 2], v.row < 6 && ROWS[v.row - 1][v.col - 1]].filter(Boolean).join(w.and);
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', map(14, 14, 29, 33, v, hue));
      out.push('<circle cx="' + cx + '" cy="' + cy + '" r="52" fill="none" stroke-width="1" ' + ink("stroke", "#6B7280") + "/>");
      out.push('<circle cx="' + cx + '" cy="' + cy + '" r="27" fill="' + (hue(s) || "#9CA3AF") + '" fill-opacity="0.45"/>', text("lab", cx, cy + 5, s));
      for (i = 0; i < m.n; i++) {
        a = Math.PI * (2 * i / m.n - 0.5);
        out.push('<circle cx="' + t.f2(cx + 52 * Math.cos(a)) + '" cy="' + t.f2(cy + 52 * Math.sin(a)) + '" r="5" ' + ink("fill", "#1D4ED8") + "/>");
      }
      out.push(text("num", 14, 202, w.atom + (up ? w.large + up : "") + (up && down ? ", " : "") + (down ? w.small + down : ""), "start"));
      out.push(text("num", 14, 222, w.first + (down ? w.dear + down : "") + (up && down ? ", " : "") + (up ? w.cheap + up : ""), "start"));
      out.push(text("num", 14, 242, w[sort(s)] + w[has(BASE, s) ? "base" : has(BOTH, s) ? "both" : has(ACID, s) ? "acid" : "none"], "start"));
      return out.join("");
    },
  };
})());
