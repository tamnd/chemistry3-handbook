/* P9, chapter 4: two orbitals, two electrons, and the states that they make. The heights of the levels are drawn and not to scale. See figure.yaml. */
chbFigure("same-orbitals-other-spin", (function () {
  var W = 480, H = 300, DARK = "#1F2328", BAD = "#B91C1C", LEVEL = { ground: 250, singlet: 60, triplet: 110 }, HUE = { ground: DARK, singlet: "#1D4ED8", triplet: "#B45309", never: BAD };
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, side, hex) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + side + '" style="' + (hex ? ink("fill", hex) : "") + '">' + s + "</text>"; }
  function box(x, y) { return '<rect x="' + (x - 36) + '" y="' + (y - 36) + '" width="72" height="72" style="fill:none;stroke-width:2.5;' + ink("stroke", DARK) + '"/>'; }
  function spin(x, y, up, hex) {
    var s = up ? -1 : 1, e = y + 25 * s;
    return '<line x1="' + x + '" y1="' + (y - 25 * s) + '" x2="' + x + '" y2="' + (e - 8 * s) + '" style="stroke-width:4;' + ink("stroke", hex) + '"/><polygon points="' + x + "," + e + " " + (x - 7) + "," + (e - 13 * s) + " " + (x + 7) + "," + (e - 13 * s) + '" style="' + ink("fill", hex) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var above = Math.round(v.place) === 2, same = Math.round(v.spin) === 2;
      return { up: same ? 2 : 1, down: same ? 0 : 1, say: above ? (same ? "triplet" : "singlet") : same ? "never" : "ground" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", above = Math.round(v.place) === 2, same = Math.round(v.spin) === 2, hex = HUE[m.say], out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += box(110, 90) + box(110, 210) + word(64, 95, vi ? "tr\u00ean" : "upper", "end") + word(64, 215, vi ? "d\u01b0\u1edbi" : "lower", "end");
      out += spin(above ? 110 : 95, 210, true, hex) + spin(above ? 110 : 125, above ? 90 : 210, same, hex);
      if (m.say === "never") {
        out += '<line x1="66" y1="166" x2="154" y2="254" style="stroke-width:5;' + ink("stroke", BAD) + '"/><line x1="154" y1="166" x2="66" y2="254" style="stroke-width:5;' + ink("stroke", BAD) + '"/>';
      }
      ["ground", "singlet", "triplet"].forEach(function (k, i) {
        var y = LEVEL[k], on = m.say === k, x0 = i === 2 ? 370 : 240, x1 = i === 0 ? 450 : i === 1 ? 330 : 450, name = ["S\u2080", "S\u2081", "T\u2081"][i];
        out += '<line x1="' + x0 + '" y1="' + y + '" x2="' + x1 + '" y2="' + y + '" style="stroke-width:' + (on ? 7 : 2.5) + ";stroke-opacity:" + (on ? 1 : 0.55) + ";" + ink("stroke", HUE[k]) + '"/>';
        out += i === 2 ? word(x1 + 8, y + 5, name, "start", HUE[k]) : word(x0 - 8, y + 5, name, "end", HUE[k]);
      });
      return out + word(345, 28, m.say === "never" ? (vi ? "kh\u00f4ng c\u00f3 m\u1ee9c n\u00e0o" : "no level for this") : (vi ? "n\u0103ng l\u01b0\u1ee3ng, h\u00ecnh ph\u00e1c" : "energy, a sketch"), "middle", m.say === "never" ? BAD : "");
    },
  };
})());
