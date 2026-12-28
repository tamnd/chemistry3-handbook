/* E4, chapter 1: eight elements in the crust and in a CI chondrite, by mass or by atoms; see figure.yaml. */
chbFigure("crust-in-eight-elements", (function () {
  var W = 460, H = 270, CRUST = "#7A5C3E", AIR = "#2F6FB3";
  // symbol, molar mass in g/mol, percent by mass in the crust and in the CI chondrite
  var E = [["O", 15.999, 46.4, 46.57], ["Si", 28.085, 28.15, 10.66], ["Al", 26.982, 8.23, 0.847], ["Fe", 55.845, 5.63, 18.5],
    ["Ca", 40.078, 4.15, 0.9148], ["Na", 22.990, 2.36, 0.496], ["Mg", 24.305, 2.33, 9.56], ["K", 39.098, 2.09, 0.0544]];
  // mol of atoms in 100 g: the crust with titanium (0.57 percent, 47.867 g/mol), the chondrite with all elements of the table
  var MOL = [0, 0.57 / 47.867, 6.462956931533024];
  E.forEach(function (e) { MOL[1] += e[2] / e[1]; });
  function part(e, v) {
    var w = e[1 + v.body];
    return v.count === 1 ? w : 100 * w / e[1] / MOL[v.body];
  }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function py(p) { return 226 - 2.8 * p; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { oxygen: part(E[0], v), iron: part(E[3], v), magnesium: part(E[6], v), say: (v.body === 1 ? "crust" : "stone") + (v.count === 1 ? "-mass" : "-atoms") };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', hex = v.count === 1 ? CRUST : AIR, k, name;
      for (k = 0; k <= 60; k += 20) {
        out += '<path d="M40 ' + py(k) + 'L450 ' + py(k) + '" style="fill:none;stroke:var(--rule, #9aa3af);stroke-width:1"/>' + text("num", 34, py(k) + 4, k, "end");
      }
      E.forEach(function (e, i) {
        var p = part(e, v), x = 48 + 50.5 * i, old = part(e, { body: v.body, count: 3 - v.count });
        out += '<rect x="' + x.toFixed(1) + '" y="' + py(p).toFixed(1) + '" width="36" height="' + (226 - py(p)).toFixed(1) + '" style="fill:' + hex + ";fill-opacity:0.5;stroke:" + ink(hex) + ';stroke-width:1.3"/>';
        out += '<path d="M' + (x - 3).toFixed(1) + " " + py(old).toFixed(1) + "h42" + '" style="fill:none;stroke:' + ink(v.count === 1 ? AIR : CRUST) + ';stroke-width:1.4;stroke-dasharray:4 3"/>';
        out += text("lab", x + 18, 243, e[0]) + text("num", x + 18, 260, p < 0.1 ? p.toFixed(2) : (Math.round(10 * p + 1e-6) / 10).toFixed(1));
      });
      name = v.body === 1 ? (vi ? "Vỏ Trái Đất" : "The crust") : (vi ? "Chondrite CI" : "The CI chondrite");
      out += text("lab", 450, 24, name + (v.count === 1 ? (vi ? ", % khối lượng" : ", percent by mass") : (vi ? ", % số nguyên tử" : ", percent of the atoms")), "end");
      return out + text("axis", 450, 42, v.count === 1 ? (vi ? "nét đứt: đếm theo nguyên tử" : "dashed: counted by atoms") : (vi ? "nét đứt: đếm theo khối lượng" : "dashed: counted by mass"), "end");
    }
  };
})());
