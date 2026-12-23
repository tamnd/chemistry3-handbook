/* I1, chapter 13: the innermost circle of an atom with and without relativity. See figure.yaml. */
chbFigure("raise-the-charge", (function () {
  var W = 440, H = 260, PULL = "#1D4ED8", ONE = 137.035999, LIGHT = 299.792458, CX = 122, CY = 128, R = 98;
  var KNOWN = { 1: "H", 6: "C", 20: "Ca", 30: "Zn", 47: "Ag", 48: "Cd", 50: "Sn", 79: "Au", 80: "Hg", 81: "Tl", 82: "Pb", 83: "Bi", 92: "U" };
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, at, cls) { return '<text class="' + (cls || "lab") + '" text-anchor="' + (at || "middle") + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '">' + s + "</text>"; }
  function shrink(z) { return 100 * (1 - Math.sqrt(1 - z * z / ONE / ONE)); }
  function X(z) { return 270 + 1.55 * z; }
  function Y(s) { return 214 - 5.2 * s; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = shrink(v.z);
      return { share: 100 * v.z / ONE, speed: LIGHT * v.z / ONE, shrink: s, say: s < 1 ? "small" : s < 10 ? "some" : "large" };
    },
    draw: function (v, m, t) {
      var r = R * (1 - m.shrink / 100), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], line = "", z, k;
      out.push('<circle class="ref" cx="' + CX + '" cy="' + CY + '" r="' + R + '" style="fill:none"/>');
      out.push('<circle cx="' + CX + '" cy="' + CY + '" r="' + t.f2(r) + '" style="stroke-width:3;fill-opacity:0.12;' + ink("stroke", PULL) + ";" + ink("fill", PULL) + '"/>');
      out.push('<circle cx="' + CX + '" cy="' + CY + '" r="5" style="fill:var(--ink, #1a1a1a)"/>', word(CX, CY - 14, v.z + "+" + (KNOWN[v.z] ? " (" + KNOWN[v.z] + ")" : "")));
      for (k = 0; k <= 30; k += 10) {
        out.push('<line class="grid" x1="' + X(0) + '" y1="' + Y(k) + '" x2="' + X(100) + '" y2="' + Y(k) + '"/>', word(X(0) - 6, Y(k) + 4, k + " %", "end", "num"));
      }
      for (k = 0; k <= 100; k += 50) out.push(word(X(k), Y(0) + 18, "" + k, "middle", "num"));
      out.push(word(X(75), Y(0) + 18, "Z", "middle", "num"));
      for (z = 0; z <= 100; z += 2) line += (z ? " L " : "M ") + t.f2(X(z)) + " " + t.f2(Y(shrink(z)));
      out.push('<path d="' + line + '" style="fill:none;stroke-width:2.4;' + ink("stroke", PULL) + '"/>');
      out.push('<circle cx="' + t.f2(X(v.z)) + '" cy="' + t.f2(Y(m.shrink)) + '" r="6" style="stroke-width:1;stroke:var(--ink, #1a1a1a);' + ink("fill", PULL) + '"/>');
      out.push(word(X(v.z) + (v.z > 60 ? -11 : 0), Y(m.shrink) + (v.z > 60 ? -4 : -14), t.num(m.shrink, 1), v.z > 60 ? "end" : "middle", "num"));
      return out.join("");
    }
  };
})());
