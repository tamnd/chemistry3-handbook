/* S13, chapter 10: the oxides of row 3 with water, one step at a time; see figure.yaml.
   The still picture is figs/S13/s13-10-slide-along-the-oxides.py. */
chbFigure("slide-along-the-oxides", (function () {
  var W = 400, H = 210, METAL = "#0D9488", BETWEEN = "#86198F", NONMETAL = "#B45309";
  var ROW = [["Na", METAL, "Na₂O + H₂O → 2 NaOH", "#DDB11E", "base"], ["Mg", METAL, "MgO + H₂O → Mg(OH)₂", "#2B6B62", "weak"],
    ["Al", METAL, "Al₂O₃", "#3F6FA0", "both"], ["Si", BETWEEN, "SiO₂", "#3F6FA0", "none"], ["P", NONMETAL, "P₂O₅ + 3 H₂O → 2 H₃PO₄", "#C4202A", "acid"],
    ["S", NONMETAL, "SO₃ + H₂O → H₂SO₄", "#C4202A", "acid"], ["Cl", NONMETAL, "Cl₂O₇ + H₂O → 2 HClO₄", "#C4202A", "acid"]];
  var OXYGEN = [[2, 1], [1, 1], [2, 3], [1, 2], [2, 5], [1, 3], [2, 7]];
  var WORDS = {
    en: { base: "strong base: yellow", weak: "weak base: blue-green", both: "does not dissolve: blue", none: "does not dissolve: blue", acid: "acid: red" },
    vi: { base: "base mạnh: vàng", weak: "base yếu: xanh lam lục", both: "không tan: xanh lam", none: "không tan: xanh lam", acid: "acid: đỏ" },
  };
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 74%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { outer: v.k, ratio: OXYGEN[v.k - 1][1] / OXYGEN[v.k - 1][0], say: ROW[v.k - 1][4] };
    },
    draw: function (v, m, t) {
      var out = [], here = ROW[v.k - 1], i, n, x, vi = t.lang === "vi" ? "vi" : "en";
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (i = 0; i < 7; i++) {
        x = 30 + 50 * i;
        out.push('<rect x="' + x + '" y="14" width="40" height="40" rx="3" fill-opacity="' + (i + 1 === v.k ? 0.45 : 0.12) + '" ' + ink("fill", ROW[i][1]) + "/>");
        out.push(text("lab", x + 20, 40, ROW[i][0]));
      }
      x = 50 * v.k;
      out.push('<path d="M' + (x - 7) + " 72 L" + x + " 60 L" + (x + 7) + ' 72 Z" ' + ink("fill", here[1]) + "/>");
      out.push('<path d="M41 122 L99 122 L93 190 L47 190 Z" fill="' + here[3] + '"/>');
      n = v.k === 2 ? 3 : v.k === 3 || v.k === 4 ? 6 : 0;
      for (i = 0; i < n; i++) out.push('<circle cx="' + (70 + 7 * (i - (n - 1) / 2)) + '" cy="186" r="3.4" fill="#ffffff" stroke="#6B7280"/>');
      out.push('<path d="M37 92 L47 190 L93 190 L103 92" fill="none" stroke-width="2" ' + ink("stroke", "#374151") + "/>");
      out.push(text("lab", 132, 128, here[2], "start"));
      out.push(text("num", 132, 158, WORDS[vi][here[4]], "start"));
      return out.join("");
    },
  };
})());
