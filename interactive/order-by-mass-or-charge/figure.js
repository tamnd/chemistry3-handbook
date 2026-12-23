/* S13, chapter 9: the table up to neodymium, filled in the order of the mass or of the proton number. BY_MASS is the order of the
   masses in elements.yaml, with technetium left in its place. */
chbFigure("order-by-mass-or-charge", (function () {
  var W = 400, H = 186, S = 21.6, X0 = 5.6, Y0 = 8, HOT = "#BE123C";
  var TABLE = ("H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr " +
    "Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd").split(" ");
  var BY_MASS = ("H He Li Be B C N O F Ne Na Mg Al Si P S Cl K Ar Ca Sc Ti V Cr Mn Fe Ni Co Cu Zn Ga Ge As Se Br Kr " +
    "Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb I Te Xe Cs Ba La Ce Pr Nd").split(" ");

  /* column and row of place z, both from 0; the four after barium stand in a row of their own */
  function seat(z) {
    if (z === 1) { return [0, 0]; }
    if (z === 2) { return [17, 0]; }
    if (z <= 18) { var k = (z - 3) % 8; return [k < 2 ? k : k + 10, z <= 10 ? 1 : 2]; }
    if (z <= 54) { return [(z - 19) % 18, z <= 36 ? 3 : 4]; }
    return z <= 56 ? [z - 55, 5] : [z - 57 + 3, 6.4];
  }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var list = Math.round(v.order) === 1 ? BY_MASS : TABLE, wrong = 0, k;
      for (k = 0; k < v.filled; k += 1) { if (list[k] !== TABLE[k]) { wrong += 1; } }
      return { list: list, wrong: wrong, say: list === TABLE ? "charge" : wrong ? "mass" : "early" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", hot = [];
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      TABLE.forEach(function (own, k) {
        var at = seat(k + 1), x = X0 + S * at[0], y = Y0 + S * at[1], full = k < v.filled, bad = full && m.list[k] !== own;
        var cell = '<rect x="' + t.f2(x) + '" y="' + t.f2(y) + '" width="' + S + '" height="' + S + '" style="' +
          (bad ? "fill:color-mix(in srgb, " + HOT + " 26%, var(--paper, #ffffff));stroke:" + HOT + ";stroke-width:2"
            : "fill:none;stroke:var(--ink-3, #8a8a8a);stroke-width:0.8") + '"/>' +
          (full ? text("num", x + S / 2, y + S / 2 + 4, m.list[k]) : "");
        (bad ? hot : out).push(cell);
      });
      out = out.concat(hot);
      out.push(text("lab", X0 + 7 * S, Y0 + S, m.say === "charge" ? (vi ? "theo số proton" : "by the proton number") : (vi ? "theo khối lượng" : "by the mass")));
      return out.join("");
    },
  };
})());
