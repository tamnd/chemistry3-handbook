/* I1, chapter 1: choose an oxide and see whether it reacts with an acid, with a base or with both; see figure.yaml.
   The still picture is figs/I1/i1-01-same-column-other-character.py. */
chbFigure("oxide-chooser", (function () {
  var W = 440, H = 194, HUE = { base: "#3F6FA0", both: "#8E5BB5", acid: "#D9562B", none: "" };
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
  var KIND = { base: "Li Na K Rb Cs Mg Ca Sr Ba In", both: "Be Al Ga Tl Ge Sn Pb Sb Bi Te", acid: "B C N Si P S Cl As Se" };
  var WORDS = {
    en: { acid: "an acid", base: "a strong base", yes: "reacts", no: "does not react", none: "not on our map", of: "oxide of " },
    vi: { acid: "acid", base: "base mạnh", yes: "phản ứng", no: "không phản ứng", none: "không có trên bản đồ", of: "oxide của " },
  };
  function sort(s) { return has(KIND.base, s) ? "base" : has(KIND.both, s) ? "both" : has(KIND.acid, s) ? "acid" : "none"; }
  function glass(x, y, liquid, reacts) {
    var out = '<path d="M' + (x - 27) + " " + (y + 18) + " V" + (y + 56) + " H" + (x + 27) + " V" + (y + 18) + ' Z" fill="' + liquid + '" fill-opacity="0.45"/>', i;
    if (reacts) for (i = 0; i < 9; i++) out += '<circle cx="' + (x - 18 + 9 * (i % 5)) + '" cy="' + (y + 24 + (i * 13) % 26) + '" r="2.1" fill="none" ' + ink("stroke", "#374151") + "/>";
    else for (i = 0; i < 6; i++) out += '<circle cx="' + (x - 17 + 7 * i) + '" cy="' + (y + 52) + '" r="3.6" fill="#ffffff" stroke="#6B7280"/>';
    return out + '<path d="M' + (x - 28) + " " + y + " V" + (y + 57) + " H" + (x + 28) + " V" + y + '" fill="none" stroke-width="2" ' + ink("stroke", "#374151") + "/>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = sort(ROWS[v.row - 2][v.col - 1]);
      return { partners: (k === "both" || k === "base" ? 1 : 0) + (k === "both" || k === "acid" ? 1 : 0), say: k };
    },
    draw: function (v, m, t) {
      var w = WORDS[t.lang === "vi" ? "vi" : "en"], s = ROWS[v.row - 2][v.col - 1], k = m.say, out = [];
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', map(14, 14, 29, 33, v, function (x) { return HUE[sort(x)]; }));
      if (k === "none") return out.join("") + text("lab", 347, 100, s + ": " + w.none);
      [["acid", "#C4202A", k !== "acid"], ["base", "#DDB11E", k !== "base"]].forEach(function (b, i) {
        var x = 300 + 94 * i;
        out.push(text("lab", x, 50, w[b[0]]), glass(x, 62, b[1], b[2]), text("num", x, 140, b[2] ? w.yes : w.no));
      });
      out.push(text("lab", 347, 24, w.of + s));
      return out.join("");
    },
  };
})());
