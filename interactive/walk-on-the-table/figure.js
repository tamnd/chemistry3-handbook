/* S13, chapter 8: a walk on the periodic table; see figure.yaml. The still picture is figs/S13/s13-08-walk-on-the-table.py. */
chbFigure("walk-on-the-table", (function () {
  var W = 400, H = 236;
  // symbol, English name, Vietnamese name (- when it is the same), mean mass in u (empty when nature has no fixed one), class
  var ALL = (
    "H hydrogen - 1.0080 h;He helium - 4.0026 n;Li lithium - 6.94 m;Be beryllium - 9.0122 m;B boron - 10.81 b;C carbon - 12.011 n;N nitrogen nitơ 14.007 n;" +
    "O oxygen - 15.999 n;F fluorine - 18.998 n;Ne neon - 20.180 n;Na sodium natri 22.990 m;Mg magnesium - 24.305 m;Al aluminium nhôm 26.982 m;" +
    "Si silicon - 28.085 b;P phosphorus - 30.974 n;S sulfur lưu_huỳnh 32.06 n;Cl chlorine - 35.45 n;Ar argon - 39.95 n;K potassium kali 39.098 m;" +
    "Ca calcium - 40.078 m;Sc scandium - 44.956 m;Ti titanium - 47.867 m;V vanadium - 50.942 m;Cr chromium - 51.996 m;Mn manganese - 54.938 m;" +
    "Fe iron sắt 55.845 m;Co cobalt - 58.933 m;Ni nickel - 58.693 m;Cu copper đồng 63.546 m;Zn zinc kẽm 65.38 m;Ga gallium - 69.723 m;" +
    "Ge germanium - 72.630 b;As arsenic - 74.922 b;Se selenium - 78.971 n;Br bromine - 79.904 n;Kr krypton - 83.798 n;Rb rubidium - 85.468 m;" +
    "Sr strontium - 87.62 m;Y yttrium - 88.906 m;Zr zirconium - 91.222 m;Nb niobium - 92.906 m;Mo molybdenum - 95.95 m;Tc technetium -  m;" +
    "Ru ruthenium - 101.07 m;Rh rhodium - 102.91 m;Pd palladium - 106.42 m;Ag silver bạc 107.87 m;Cd cadmium - 112.41 m;In indium - 114.82 m;" +
    "Sn tin thiếc 118.71 m;Sb antimony - 121.76 b;Te tellurium - 127.60 b;I iodine - 126.90 n;Xe xenon - 131.29 n;Cs caesium - 132.91 m;" +
    "Ba barium - 137.33 m;La lanthanum - 138.91 m;Ce cerium - 140.12 m;Pr praseodymium - 140.91 m;Nd neodymium - 144.24 m;Pm promethium -  m;" +
    "Sm samarium - 150.36 m;Eu europium - 151.96 m;Gd gadolinium - 157.25 m;Tb terbium - 158.93 m;Dy dysprosium - 162.50 m;Ho holmium - 164.93 m;" +
    "Er erbium - 167.26 m;Tm thulium - 168.93 m;Yb ytterbium - 173.05 m;Lu lutetium - 174.97 m;Hf hafnium - 178.49 m;Ta tantalum - 180.95 m;" +
    "W tungsten - 183.84 m;Re rhenium - 186.21 m;Os osmium - 190.23 m;Ir iridium - 192.22 m;Pt platinum - 195.08 m;Au gold vàng 196.97 m;" +
    "Hg mercury thuỷ_ngân 200.59 m;Tl thallium - 204.38 m;Pb lead chì 207.2 m;Bi bismuth - 208.98 m;Po polonium -  m;At astatine -  u;Rn radon -  n;" +
    "Fr francium -  u;Ra radium -  m;Ac actinium -  m;Th thorium - 232.04 m;Pa protactinium - 231.04 m;U uranium - 238.03 m;Np neptunium -  m;" +
    "Pu plutonium -  m;Am americium -  m;Cm curium -  m;Bk berkelium -  m;Cf californium -  m;Es einsteinium -  m;Fm fermium -  u;Md mendelevium -  u;" +
    "No nobelium -  u;Lr lawrencium -  u;Rf rutherfordium -  u;Db dubnium -  u;Sg seaborgium -  u;Bh bohrium -  u;Hs hassium -  u;Mt meitnerium -  u;" +
    "Ds darmstadtium -  u;Rg roentgenium -  u;Cn copernicium -  u;Nh nihonium -  u;Fl flerovium -  u;Mc moscovium -  u;Lv livermorium -  u;" +
    "Ts tennessine -  u;Og oganesson -  u"
  ).split(";").map(function (r) { return r.split(" "); });
  var HEX = { m: "#0F6868", n: "#B45309", b: "#86198F", h: "#1D4ED8", u: "#6B7280" };
  var KIND = { m: ["metal", "kim loại"], n: ["non-metal", "phi kim"], b: ["between", "ở giữa"], h: ["non-metal", "phi kim"], u: ["never seen as a piece", "chưa ai thấy thành mẩu"] };
  var NOBLE = [2, 10, 18, 36, 54, 86, 118];
  // the proton number at a place: 0 for no cell, -1 for the places of the elements 57 to 71 and 89 to 103
  function at(p, g) {
    var first = p === 1 ? 1 : NOBLE[p - 2] + 1, last = NOBLE[p - 1];
    if (g <= (p === 1 ? 1 : 2)) return first + g - 1;
    if (p >= 6 && g === 3) return -1;
    var z = last - 18 + g;
    return p === 1 ? (g === 18 ? 2 : 0) : p <= 3 ? (g >= 13 ? z : 0) : z;
  }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 74%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var z = at(v.p, v.g), k = z > 0 ? ALL[z - 1][4] : "";
      return { z: z, say: z === 0 ? "empty" : z < 0 ? "row" : k === "u" ? "unseen" : k === "h" ? "hydrogen" : k === "b" ? "between" : k === "m" ? "metal" : "nonmetal" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, U = 21, X = 14, Y = 78, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], p, g, z, k, e, hex;
      function box(x, y, w, h, hex, o, s) { out.push('<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" fill="' + hex + '" fill-opacity="' + o + '" stroke-width="' + s + '" ' + ink("stroke", hex) + "/>"); }
      for (p = 1; p <= 7; p++) for (g = 1; g <= 18; g++) {
        z = at(p, g);
        if (!z) continue;
        k = z < 0 ? "u" : ALL[z - 1][4];
        box(X + U * (g - 1), Y + U * (p - 1), U, U, HEX[k], (p === v.p || g === v.g ? 0.42 : 0.14) * (k === "u" ? 0.3 : 1), 0.5);
        out.push(text("num", X + U * (g - 0.5), Y + U * (p - 0.5) + 4, z < 0 ? "*" : ALL[z - 1][0]));
      }
      out.push('<rect x="' + (X + U * (v.g - 1)) + '" y="' + (Y + U * (v.p - 1)) + '" width="' + U + '" height="' + U + '" rx="2" fill="none" stroke-width="3" ' + ink("stroke", "#BE123C") + "/>");
      if (m.z > 0) {
        e = ALL[m.z - 1]; hex = HEX[e[4]];
        box(74, 4, 62, 66, hex, 0.14, 1.6);
        out.push(text("num", 105, 18, m.z), text("lab", 105, 38, e[0]), text("num", 105, 60, e[3] ? t.num(+e[3], (e[3].split(".")[1] || "").length) : "?"));
        out.push(text("lab", 146, 24, vi && e[2] !== "-" ? e[2].replace("_", " ") : e[1], "start"), text("num", 146, 44, KIND[e[4]][vi], "start"));
      } else if (m.z < 0) out.push(text("lab", 105, 30, v.p === 6 ? (vi ? "57 đến 71" : "57 to 71") : (vi ? "89 đến 103" : "89 to 103"), "start"));
      return out.join("");
    },
  };
})());
