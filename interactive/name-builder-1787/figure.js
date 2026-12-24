/* F4, chapter 1: four first words and four second words of 1787 make sixteen names. Every pair stands in the list of 1787, and
   the old name beside it too. The still twin is figs/F4/f4-01-two-word-names.py. */
chbFigure("name-builder-1787", (function () {
  var W = 400, H = 214, PLUS = "#1D4ED8", MINUS = "#BE123C";
  var ACID = [["sulfate", "SO₄", 2, "sulfate", "sulfate"], ["muriate", "Cl", 1, "chloride", "chloride"], ["nitrate", "NO₃", 1, "nitrate", "nitrate"], ["carbonate", "CO₃", 2, "carbonate", "carbonate"]];
  var BASE = [["de soude", "Na", 1, "sodium", "sodium"], ["de potasse", "K", 1, "potassium", "potassium"], ["de chaux", "Ca", 2, "calcium", "calcium"], ["de zinc", "Zn", 2, "zinc", "zinc"]];
  var OLD = [["sel de Glauber", "tartre vitriolé", "sélénite", "vitriol blanc"], ["sel marin", "sel fébrifuge de Sylvius", "huile de chaux", "beurre de zinc"],
    ["nitre cubique", "salpêtre", "nitre calcaire", "nitre de zinc"], ["cristaux de soude", "sel fixe de tartre", "craie", "craie de zinc"]];
  var SUB = ["", "", "₂"];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s) { return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="middle">' + s + "</text>"; }
  function box(x, w, hex, words) {
    return '<rect x="' + x + '" y="62" width="' + w + '" height="38" fill="' + hex + '" fill-opacity="0.16" stroke-width="1.4" ' + ink("stroke", hex) + "/>" + text("lab", x + w / 2, 86, words);
  }
  function units(a, b) {
    var plus = 1, minus = 1;
    if (a[2] > b[2]) plus = 2;
    if (b[2] > a[2]) minus = 2;
    return [plus, minus];
  }
  function formula(a, b, n) {
    var group = a[1].length > 2 && n[1] > 1 ? "(" + a[1] + ")" : a[1];
    return b[1] + SUB[n[0]] + group + SUB[n[1]];
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = units(ACID[v.first - 1], BASE[v.second - 1]);
      return { plus: n[0], minus: n[1], say: n[0] === n[1] ? "equal" : n[0] > n[1] ? "moreplus" : "moreminus" };
    },
    draw: function (v, m, t) {
      var a = ACID[v.first - 1], b = BASE[v.second - 1], vi = t.lang === "vi";
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' +
        text("lab", 200, 26, (vi ? "tên cũ: " : "once: ") + OLD[v.first - 1][v.second - 1]) +
        text("lab", 200, 50, "1787") + box(70, 130, MINUS, a[0]) + box(200, 130, PLUS, b[0]) +
        text("lab", 200, 132, (vi ? "ngày nay: " : "today: ") + (vi ? b[4] + " " + a[4] : b[3] + " " + a[3])) +
        text("lab", 200, 172, formula(a, b, [m.plus, m.minus]));
    },
  };
})());
