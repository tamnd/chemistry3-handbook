/* S13, chapter 9: one metal of Moseley's plate of 1913 is put into a place, and its point lies on the straight line or not. The
   wavelengths (nm) are those of data/P1/moseley-1914, the line is 0.0498 (Z - 1.08) as in the law of the chapter. */
chbFigure("place-the-metal", (function () {
  var W = 400, H = 226, X0 = 46, X1 = 388, Y0 = 186, Y1 = 14, LOW = 0.88, HIGH = 1.5, GOOD = "#0F6868", BAD = "#BE123C";
  /* in the order of the mass */
  var METALS = [["Ca", 20, 0.3368], ["Ti", 22, 0.2758], ["V", 23, 0.2519], ["Cr", 24, 0.2301], ["Mn", 25, 0.2111], ["Fe", 26, 0.1946],
    ["Ni", 28, 0.1662], ["Co", 27, 0.1798], ["Cu", 29, 0.1549], ["Zn", 30, 0.1445]];

  function root(nm) { return Math.sqrt(0.299792458 / nm); }
  function line(z) { return 0.0498 * (z - 1.08); }
  function X(z) { return X0 + (X1 - X0) * (z - 19) / 12; }
  function Y(q) { return Y0 - (Y0 - Y1) * (q - LOW) / (HIGH - LOW); }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function round(v, k) { return Math.round(v * k) / k; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var metal = METALS[Math.round(v.metal) - 1], q = root(metal[2]), aim = line(v.place), off = (q - aim) / 0.0498;
      return { metal: metal, exact: q, root: round(q, 1000), line: round(aim, 1000), steps: Math.abs(round(off, 10)),
        say: Math.abs(off) < 0.5 ? "fits" : off > 0 ? "over" : "under" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", fits = m.say === "fits", colour = fits ? GOOD : BAD, x = X(v.place), up = m.exact >= line(v.place) - 0.01, k;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + Y1 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/>');
      for (k = 20; k <= 30; k += 1) {
        out.push('<line class="tick" x1="' + t.f2(X(k)) + '" y1="' + Y0 + '" x2="' + t.f2(X(k)) + '" y2="' + (Y0 + 5) + '"/>');
        out.push(text("num", X(k), Y0 + 18, String(k)));
      }
      [0.9, 1.1, 1.3, 1.5].forEach(function (q) {
        out.push('<line class="tick" x1="' + (X0 - 5) + '" y1="' + t.f2(Y(q)) + '" x2="' + X0 + '" y2="' + t.f2(Y(q)) + '"/>');
        out.push(text("num", X0 - 9, Y(q) + 4, t.num(q, 1), "end"));
      });
      out.push('<line class="ref" x1="' + t.f2(X(19)) + '" y1="' + t.f2(Y(line(19))) + '" x2="' + t.f2(X(31)) + '" y2="' + t.f2(Y(line(31))) + '"/>');
      METALS.forEach(function (one) {
        if (one !== m.metal) { out.push('<circle cx="' + t.f2(X(one[1])) + '" cy="' + t.f2(Y(root(one[2]))) + '" r="3" style="fill:var(--ink-3, #8a8a8a)"/>'); }
      });
      if (!fits) {
        out.push('<line x1="' + t.f2(x) + '" y1="' + t.f2(Y(line(v.place))) + '" x2="' + t.f2(x) + '" y2="' + t.f2(Y(m.exact)) + '" stroke-width="2" stroke-dasharray="5 4" style="' + ink("stroke", colour) + '"/>');
      }
      out.push('<circle cx="' + t.f2(x) + '" cy="' + t.f2(Y(m.exact)) + '" r="6" style="' + ink("fill", colour) + '"/>');
      out.push(text("lab", x + (up ? -10 : 10), Y(m.exact) + (up ? -8 : 4), m.metal[0], up ? "end" : "start"));
      out.push(text("lab", X0 + 10, Y1 + 6, vi ? "căn của tần số" : "root of the frequency", "start"));
      out.push(text("lab", X1, Y0 + 34, vi ? "vị trí" : "place", "end"));
      return out.join("");
    },
  };
})());
