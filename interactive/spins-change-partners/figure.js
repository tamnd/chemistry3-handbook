/* P9, chapter 4: a triplet meets oxygen, and two electrons change places. See figure.yaml. */
chbFigure("spins-change-partners", (function () {
  var W = 480, H = 300, NEED = 94.3, DARK = "#1F2328", SPIN = "#B45309", PAIR = "#1D4ED8", GREY = "#6B7280";
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, side, hex) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + side + '" style="' + (hex ? ink("fill", hex) : "") + '">' + s + "</text>"; }
  function box(x, y) { return '<rect x="' + (x - 27) + '" y="' + (y - 27) + '" width="54" height="54" style="fill:none;stroke-width:2;' + ink("stroke", DARK) + '"/>'; }
  function spin(x, y, up) {
    var s = up ? -1 : 1, e = y + 19 * s;
    return '<line x1="' + x + '" y1="' + (y - 19 * s) + '" x2="' + x + '" y2="' + (e - 7 * s) + '" style="stroke-width:3;' + ink("stroke", DARK) + '"/><polygon points="' + x + "," + e + " " + (x - 6) + "," + (e - 11 * s) + " " + (x + 6) + "," + (e - 11 * s) + '" style="' + ink("fill", DARK) + '"/>';
  }
  function shell(x, wide, hex) { return '<rect x="' + (x - wide / 2) + '" y="62" width="' + wide + '" height="172" rx="16" style="fill-opacity:0.08;stroke-width:2.5;' + ink("fill", hex) + ";" + ink("stroke", hex) + '"/>'; }
  function way(x0, y0, x1, y1, hex) {
    var d = Math.sqrt((x1 - x0) * (x1 - x0) + (y1 - y0) * (y1 - y0)), a = (x1 - x0) / d, b = (y1 - y0) / d, p = [[x1, y1], [x1 - 12 * a - 6 * b, y1 - 12 * b + 6 * a], [x1 - 12 * a + 6 * b, y1 - 12 * b - 6 * a]];
    return '<line x1="' + x0 + '" y1="' + y0 + '" x2="' + (x1 - 9 * a).toFixed(1) + '" y2="' + (y1 - 9 * b).toFixed(1) + '" style="stroke-width:3;' + ink("stroke", hex) + '"/><polygon points="' +
      p.map(function (q) { return q[0].toFixed(1) + "," + q[1].toFixed(1); }).join(" ") + '" style="' + ink("fill", hex) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.round(v.step), can = v.energy >= NEED;
      return { up: 2, down: 2, heat: n === 3 && can ? v.energy - NEED : 0, say: n === 1 ? "meet" : !can ? "poor" : n === 2 ? "cross" : "done" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", say = m.say, near = say === "meet" ? 0 : 26, a = 120 + near, b = 340 - near, hex = say === "done" ? PAIR : say === "cross" ? GREY : SPIN, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += shell(a, 86, hex) + shell(b, 138, hex) + box(a, 106) + box(a, 190) + box(b - 27, 148) + box(b + 27, 148);
      if (say === "done") {
        out += spin(a - 10, 190, true) + spin(a + 10, 190, false) + spin(b + 17, 148, true) + spin(b + 37, 148, false);
      } else {
        out += spin(a, 106, true) + spin(a, 190, true) + spin(b - 27, 148, false) + spin(b + 27, 148, false);
      }
      if (say === "cross") out += way(a + 10, 92, b + 22, 118, SPIN) + way(b - 34, 178, a + 30, 200, PAIR);
      out += word(a, 48, say === "done" ? "\u00b9M" : "\u00b3M*", "middle", hex) + word(b, 48, say === "done" ? "\u00b9O\u2082" : "\u00b3O\u2082", "middle", hex);
      var foot = say === "poor" ? (vi ? "kh\u00f4ng \u0111\u1ee7 n\u0103ng l\u01b0\u1ee3ng" : "not enough energy") : say === "done" ? (vi ? "hai singlet" : "two singlets") : say === "cross" ? (vi ? "kh\u00f4ng m\u0169i t\u00ean n\u00e0o l\u1eadt l\u1ea1i" : "no arrow turns over") : (vi ? "hai triplet" : "two triplets");
      return out + word(230, 272, foot, "middle", hex);
    },
  };
})());
